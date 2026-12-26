"""The orchestrator of Market Monitor: wakes each market's bots in market hours, logs what they see, looks up
the news behind big moves, scores every bot and writes a daily report. Paper only: there is no order code here.

    python agent/live_floor.py              # run it (dashboard at http://localhost:8765); stop with Ctrl+C
    python agent/live_floor.py --once       # one round, no dashboard
    python agent/live_floor.py --cloud      # the same, as GitHub Actions runs it (.github/workflows/live-floor.yml)
    python agent/live_floor.py --status     # what the orchestrator would answer now
Telegram: /floor, /floor report, /floor btc, /floor india (or us, europe, asia, crypto), /floor news, /floor ipo, /floor sectors, /floor pause btc, /floor resume btc
Normally GitHub runs it and keeps its files on the live-floor branch. A copy run by hand on a computer writes to
journal/live/ (git-ignored) and is separate. How it works: docs/LIVE_FLOOR.md
"""
import argparse
import json
import os
import subprocess
import sys
import threading
import time
from datetime import datetime, timedelta
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / "agent"), str(ROOT / "backtest")]
import live_bots as lb  # noqa: E402
import live_candles as lc  # noqa: E402
import live_finance as fin  # noqa: E402
import live_fno as fno  # noqa: E402
import live_research as res  # noqa: E402
import live_swing as sw  # noqa: E402
import live_universe as uni  # noqa: E402

DIR = ROOT / "journal" / "live"
STATE, EVENTS, DATA = DIR / "state.json", DIR / "events.jsonl", DIR / "data.json"
CONTROLS = ROOT / "journal" / "live_controls.json"      # which markets are paused; committed, so the cloud run sees it
PAGE = ROOT / "dashboard" / "live.html"
CLOUD = os.environ.get("DAILY_IN_CLOUD", "0") == "1"
LATE = 180 if CLOUD else 15                             # minutes without a round before we say it is not running
IST, UTC = ZoneInfo("Asia/Kolkata"), lb.UTC
PORT = int(os.environ.get("FLOOR_PORT", "8765"))
EVERY = 300                 # seconds between rounds
FRESH = timedelta(hours=3)  # news is only looked up for moves this recent: later headlines would not explain them
ARROW = {1: "up", -1: "down"}
ROLES = lb.TRADERS + sw.ROLES                           # everything that trades the 16 markets themselves
ACTIVE = [r for r in lb.TRADERS if r not in lb.RETIRED]
# 3 watchers, 5 intraday and 3 swing traders and a research agent per market; futures and options; and 10 others:
# finance (live_finance.py), IPO (live_ipo.py), 6 breadth agents and links (live_universe.py), charts (live_candles.py)
N_BOTS = len(lb.MARKETS) * (3 + len(ACTIVE) + len(sw.ROLES) + 1) + len(fno.BOTS) + 10


def _read(path, default):
    try:
        return json.loads(path.read_text())
    except (FileNotFoundError, json.JSONDecodeError):
        return default


def _write(path, obj):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(obj, default=str))
    tmp.replace(path)


def load_events():
    seen, out = set(), []
    if EVENTS.exists():
        for line in EVENTS.read_text().splitlines():
            try:
                e = json.loads(line)
            except json.JSONDecodeError:                   # a line cut short by a crash
                continue
            if e["id"] not in seen:
                seen.add(e["id"])
                out.append(e)
    return out


def use_cloud_copy():
    """Point this module at the files of the last cloud round, for answering /floor."""
    global STATE, EVENTS, DATA
    out = ROOT / "journal" / "live_cloud"
    out.mkdir(parents=True, exist_ok=True)
    git = lambda *a: subprocess.run(["git", *a], cwd=ROOT, capture_output=True, timeout=60, check=True).stdout      # noqa: E731
    git("fetch", "-q", "origin", "+live-floor:refs/remotes/origin/live-floor")
    for f in ("state.json", "events.jsonl", "data.json"):
        (out / f).write_bytes(git("show", f"origin/live-floor:{f}"))
    STATE, EVENTS, DATA = out / "state.json", out / "events.jsonl", out / "data.json"


def ist(t):
    return datetime.fromisoformat(t).astimezone(IST)


def find_market(text):
    q = text.strip().lower()
    alias = {"btc": "BTC-USD", "eth": "ETH-USD", "oil": "CL=F", "banknifty": "^NSEBANK", "sensex": "^NSEI", "nasdaq": "QQQ"}
    if q in alias:
        return alias[q]
    hits = [s for s, m in lb.MARKETS.items() if q and (q in s.lower() or q in m[0].lower())]
    return hits[0] if hits else None


# ---------- the orchestrator ----------

class Floor:
    def __init__(self):
        self.st = _read(STATE, {"started": None, "markets": {}, "reports": []})
        self.events = load_events()
        self.ids = {e["id"] for e in self.events}
        self.new = []
        self.bars = {}
        self.news_at = {}
        self.last_round = None

    # --- data and news ---

    def download(self, symbols, **kw):
        import yfinance as yf
        out = {}
        for threads in (True, False):                      # a second, slower try for any symbol that failed
            left = [s for s in symbols if s not in out]
            if not left:
                break
            d = yf.download(left, group_by="ticker", progress=False, threads=threads, auto_adjust=True, **kw)
            for s in left:
                try:
                    x = d[s].dropna(subset=["Close"])
                except KeyError:
                    continue
                if len(x):
                    out[s] = x
        return out

    def headlines(self, sym, now):
        """Up to 3 headlines, at most one lookup per market per hour."""
        if sym in self.news_at and now - self.news_at[sym] < timedelta(hours=1):
            return self.st["markets"][sym].get("news", [])
        import market_journal
        self.news_at[sym] = now
        _, _, q, region = lb.MARKETS[sym]
        n = self.st["markets"][sym]["news"] = market_journal.rss(q, region, 3)
        return n

    def world_news(self, now):
        w = self.st.get("world", {})
        if w and now - datetime.fromisoformat(w["at"]) < timedelta(hours=1) and STATE.with_name("ipo.json").exists():
            return
        import market_journal
        items = fin.topics(market_journal.rss)
        if items:
            self.st["world"] = {"at": now.isoformat(), "items": items}
        try:
            import live_ipo
            d = live_ipo.refresh(_read(STATE.with_name("ipo.json"), {}), now)
            _write(STATE.with_name("ipo.json"), d)
            self.st["ipos"] = {"at": now.isoformat(), "items": [{**{k: x[k] for k in ("name", "opens", "closes", "price", "status")}, "kind": "small company (SME)" if x["sme"] else "main board"}
                                                                for x in d["now"] if x["status"] != "waiting to list"]}
        except Exception as e:                             # the old list stays, with its date
            print("IPO list failed:", type(e).__name__)

    # --- logging ---

    def log(self, sym, e):
        e = {"sym": sym, **e}
        e["id"] = "|".join(str(e.get(k, "")) for k in ("sym", "type", "bot", "t", "name"))
        if e["id"] not in self.ids:
            self.ids.add(e["id"])
            self.events.append(e)
            self.new.append(e)

    def flush(self):
        DIR.mkdir(parents=True, exist_ok=True)
        with EVENTS.open("a") as f:
            for e in sorted(self.new, key=lambda e: e["t"]):
                f.write(json.dumps(e) + "\n")
        self.new = []
        _write(STATE, self.st)

    # --- one market, one candle at a time ---

    def market(self, sym, b, now, paused):
        ms = self.st["markets"]
        if sym not in ms:                                  # first time: start from now, history is not counted as live
            i = j = len(b) - 1
            while j and lb.direction(b, j - 1) == lb.direction(b, i):
                j -= 1
            ms[sym] = {"last": b.t[i].isoformat(), "dir": lb.direction(b, i), "dir_since": b.t[j].isoformat(), "waiting": [],
                       "traders": {r: lb.new_trader() for r in lb.TRADERS}, "diary": b.sess[i], "news": []}
        m = ms[sym]
        for r in lb.TRADERS:
            m["traders"].setdefault(r, lb.new_trader())
        last = datetime.fromisoformat(m["last"])
        for i in range(len(b)):
            if b.t[i] <= last:
                continue
            t = b.t[i].isoformat()
            late = now - b.t[i] > FRESH
            d = lb.direction(b, i)
            if d != m["dir"]:
                self.log(sym, {"type": "direction", "bot": "direction", "t": t, "from": m["dir"], "to": d, "price": b.c[i]})
                m.update(dir=d, dir_since=t)
            for p in lb.patterns(b, i):
                self.log(sym, {"type": "pattern", "bot": "candles", "t": t, "name": p, "dir": lb.PATTERNS[p][0], "price": b.c[i]})
                m["waiting"].append({"t": t, "name": p})
            z = lb.big_move(b, i)
            if z:
                also = [lb.MARKETS[s][0] for s, x in self.bars.items() if s != sym and self._same_way(x, b.t[i], z)]
                self.log(sym, {"type": "move", "bot": "moves", "t": t, "ret": b.c[i] / b.o[i] - 1, "z": z, "price": b.c[i], "also": also,
                               "late": late, "news": [] if late else self.headlines(sym, now)})
            for r in lb.TRADERS:
                for e in lb.step(m["traders"][r], r, b, i):
                    self.booked(sym, r, m["traders"][r], e, late)
                if sym in paused or r in lb.RETIRED:
                    m["traders"][r]["pending"] = None
            m["last"] = t
        self.outcomes(sym, b)
        self.diary(sym, b, now)
        n = len(b)
        m.update(price=b.c[-1], prev=next((b.c[j] for j in range(n - 1, -1, -1) if b.sess[j] != b.sess[-1]), b.o[0]),
                 spark=[round(float(x), 6) for x in b.c[-60:]], spark_t=[t.isoformat() for t in b.t[-60:]], sess=b.sess[-1])

    def size(self, role, sym):
        """The orchestrator's order for this bot here: 1 full size, 0.5 half, 0 rests (practises without counting)."""
        return (self.st.get("research") or {}).get("orders", {}).get(f"{role}|{sym}", {}).get("size", 1)

    def booked(self, sym, role, trader, e, late=False):
        """Log a trade event. The order in force when the trade was opened decides how much it counts."""
        if e["type"] == "open":
            trader["order"], trader["day"] = self.size(role, sym), self.st["markets"][sym].get("day_dir")
        elif e["type"] == "trade":
            w = trader.get("order", 1)
            e = {**e, "size": e["size"] * (w or 1), "account": e["account"] * (w or 1), "counted": w > 0, "day": trader.get("day")}
        self.log(sym, {**e, "late": late})

    @staticmethod
    def _same_way(x, t, z):
        try:
            j = x.t.index(t)
        except ValueError:
            return False
        return abs(x.z[j]) >= 2 and x.z[j] * z > 0

    def outcomes(self, sym, b):
        """Go back to each pattern an hour later and write down whether it did what the textbook says."""
        m, keep = self.st["markets"][sym], []
        at = {t: i for i, t in enumerate(b.t)}
        for w in m["waiting"]:
            i = at.get(datetime.fromisoformat(w["t"]))
            if i is None:
                continue
            r = lb.outcome(b, i)
            if r is not None:
                self.log(sym, {"type": "outcome", "bot": "candles", "t": w["t"], "name": w["name"], "ret": r,
                               "right": bool(r * lb.PATTERNS[w["name"]][0] > 0)})
            elif len(b) <= i + lb.HOLD and b.sess[-1] == b.sess[i]:
                keep.append(w)                             # the hour is not over yet
        m["waiting"] = keep

    def diary(self, sym, b, now):
        """One entry per finished session: where it went, when, the biggest candle, and the headlines of that day."""
        m, desk = self.st["markets"][sym], b.desk
        done = sorted(set(b.sess))
        over = desk != "Crypto" and not lb.is_open(desk, now) and now - b.t[-1] > timedelta(hours=1)
        if not over:
            done = done[:-1]
        for s in done:
            if s <= m["diary"]:
                continue
            ix = [i for i in range(len(b)) if b.sess[i] == s]
            i0, i1 = ix[0], ix[-1]
            prev = b.c[i0 - 1] if i0 else b.o[i0]
            hi, lo = max(ix, key=lambda i: b.h[i]), min(ix, key=lambda i: b.l[i])
            big = max(ix, key=lambda i: abs(b.c[i] / b.o[i] - 1))
            end = b.t[i1] + lb.BAR
            self.log(sym, {"type": "diary", "bot": "orchestrator", "t": end.isoformat(), "name": s, "ret": b.c[i1] / prev - 1,
                           "gap": b.o[i0] / prev - 1, "high_t": b.t[hi].isoformat(), "low_t": b.t[lo].isoformat(),
                           "big_t": b.t[big].isoformat(), "big": b.c[big] / b.o[big] - 1,
                           "news": self.headlines(sym, now) if now - end < timedelta(hours=8) else []})
            m["diary"] = s

    def leftovers(self, now):
        """A half day can end with a trade open: close it at the last price seen once the market is shut."""
        for sym, m in self.st["markets"].items():
            desk, end = lb.MARKETS[sym][1], datetime.fromisoformat(m["last"]) + lb.BAR
            if lb.is_open(desk, now) or now - end < timedelta(hours=2):
                continue
            for r, t in m["traders"].items():
                t["pending"] = None
                if t["pos"] and "price" in m:
                    e = lb._close(t, sym, r, m["price"], end, "session ended")
                    self.booked(sym, r, t, e, now - end > FRESH)

    # --- scoring: how the orchestrator learns which bots to trust ---

    def trades(self, role=None, sym=None):
        return [e for e in self.events if e["type"] == "trade" and role in (None, e["bot"]) and sym in (None, e["sym"])]

    def fno_trades(self):
        return [e for e in self.events if e["type"] == "ftrade"]

    def derivatives(self, now, paused):
        """One look at futures and options, only while their market is open and has new prices."""
        store = self.st.setdefault("fno", {"under": {}})
        quotes = fno.Quotes(now, store)
        for sym in fno.UNDER:
            m = self.st["markets"].get(sym)
            if not m or "price" not in m:
                continue
            fresh = lb.is_open(lb.MARKETS[sym][1], now) and now - datetime.fromisoformat(m["last"]) < timedelta(minutes=75)
            st = store["under"].setdefault(sym, {})
            for e in fno.visit(st, sym, m, now, quotes, lambda r: sym not in paused and self.size(r, sym) > 0, fresh):
                if e["type"] == "fopen":
                    st[e["bot"]]["trend"] = None if e["bot"] == "optcondor" else m.get("day_dir")
                self.log(sym, {**e, "day": st[e["bot"]].get("trend")} if e["type"] == "ftrade" else e)

    def worth_testing(self):
        """Only what held up on the 60-day history AND in at least 30 live cases. Usually empty, and that is the point."""
        out, hist = [], self.st.get("study") or {}
        for kind, key in (("traders", "bot"), ("patterns", "name")):
            for name, v in hist.get(kind, {}).items():
                for sym, s in v["by"].items():
                    if s["verdict"] != "worth a real test":
                        continue
                    live = ([e["net"] for e in self.trades(name, sym)] if key == "bot" else
                            [e["ret"] * lb.PATTERNS[name][0] - lb.DESKS[lb.MARKETS[sym][1]]["cost"] for e in self.events
                             if e["type"] == "outcome" and e["sym"] == sym and e["name"] == name])
                    ls = lb.stats(live)
                    out.append({"what": name, "sym": sym, "history": s, "live": ls, "ready": ls["n"] >= 30 and ls["avg"] > 0})
        return out

    # --- the round ---

    def round(self, now=None):
        now = now or datetime.now(UTC)
        first = self.last_round is None or now - self.last_round > timedelta(minutes=30)      # just started, or the laptop slept
        awake = [d for d in lb.DESKS if first or lb.is_open(d, now) or lb.is_open(d, now - timedelta(minutes=60))]
        syms = [s for s, m in lb.MARKETS.items() if m[1] in awake]
        raw = self.download(syms, period="60d", interval="15m")
        if not raw:
            raise RuntimeError("no prices came back (internet or Yahoo problem)")
        self.st["started"] = self.st["started"] or now.isoformat()
        today = now.date().isoformat()
        if (self.st.get("research") or {}).get("at", "")[:10] != today:      # before any candle, so the day's orders use only earlier trades
            self.st["research"] = res.build(self.trades() + self.fno_trades(), now)
        for s, x in raw.items():
            df = lb.closed_bars(x, lb.MARKETS[s][1], now)
            if len(df) > 250:
                self.bars[s] = lb.Bars(df, s)
        paused = _read(CONTROLS, {}).get("paused", [])
        for s in raw:
            if s in self.bars:
                self.market(s, self.bars[s], now, paused)
        self.leftovers(now)
        if self.st.get("history_at") != today:
            try:
                got = self.download(list(lb.MARKETS), period="max", interval="1d")
                if len(got) == len(lb.MARKETS):
                    _write(STATE.with_name("history.json"), {s: uni.history(x["Close"].dropna()) for s, x in got.items()})
                    self.st["history_at"] = today
            except Exception as e:
                print("price history failed, will retry:", type(e).__name__, e)
        if self.st.get("daily_at") != today or not self.st.get("links"):
            try:
                self.daily(now)
                self.st["daily_at"] = today
            except Exception as e:
                print("daily part failed, will retry:", e)
        try:
            self.derivatives(now, paused)
        except Exception as e:
            print("futures and options failed:", type(e).__name__, e)
        try:
            self.world_news(now)
        except Exception as e:
            print("news failed:", e)
        try:
            old = _read(STATE.with_name("stocks.json"), {})
            hist = _read(STATE.with_name("company_history.json"), {})
            before = {r: h["at"] for r, h in hist.items()}
            new = uni.refresh(old, self.download, lb.is_open, now, hist)
            if {r: h["at"] for r, h in hist.items()} != before:
                _write(STATE.with_name("company_history.json"), hist)
            if new:
                _write(STATE.with_name("stocks.json"), new)
                self.st["breadth"] = {r: {"at": v["at"], "all": v["all"], "sectors": v["sectors"]} for r, v in new.items()}
            got = self.download(list(lb.MARKETS), period="10d", interval="1d")
            for s in got:
                c = got[s]["Close"].dropna()
                if len(c) > 1:
                    self.st.setdefault("official", {})[s] = {"date": c.index[-1].date().isoformat(), "price": float(c.iloc[-1]), "prev": float(c.iloc[-2])}
        except Exception as e:
            print("breadth failed, keeping the last figures:", type(e).__name__, e)
        try:
            _write(STATE.with_name("candles.json"), lc.build(self.bars, _read(STATE.with_name("candles.json"), {})))
            import market_journal
            _write(STATE.with_name("news.json"), lc.news(_read(STATE.with_name("news.json"), {}), self.bars, market_journal.rss, now))
        except Exception as e:
            print("charts failed, keeping the last ones:", type(e).__name__, e)
        self.last_round = now
        n = len(self.new)
        self.flush()
        self.reports(now)
        _write(DATA, self.snapshot(now))
        return n, awake

    def daily(self, now):
        """Once a day: the long-term direction from daily candles, and a fresh 60-day study of every pattern and trader."""
        closes = {}
        for s, x in self.download(list(lb.MARKETS), period="15y", interval="1d").items():
            local = lb.session_time(now, lb.MARKETS[s][1]).date()
            c = x["Close"][[d.date() < local for d in x.index]]
            closes[s] = c
            if len(c) > 260 and s in self.st["markets"]:
                m = self.st["markets"][s]
                paused = _read(CONTROLS, {}).get("paused", [])
                sw.advance(m, sw.Days(x[[d.date() < local for d in x.index]].iloc[-520:]), s,
                           lambda r, e, s=s, m=m: self.booked(s, r, m["swing"]["bots"][r], e), lambda r, s=s: s not in paused)
            if len(c) >= 200 and s in self.st["markets"]:
                self.st["markets"][s].update(fin.long_view(c, lb.MARKETS[s][1] == "Crypto"))
        if len(closes) == len(lb.MARKETS):
            self.st["links"] = uni.links(closes)
        import market_journal
        rows = fin.sectors(self.download, market_journal.WATCH)
        if rows:
            self.st["sectors"] = {"at": now.isoformat(), "items": rows}
        if len(self.bars) == len(lb.MARKETS) or "study" not in self.st:
            self.st["study"] = {**lb.study(self.bars), "at": now.isoformat(), "markets": len(self.bars)}

    # --- what people see ---

    def reports(self, now):
        """A report for each day that ended at 3:00 AM India time, after the US close."""
        end = now.astimezone(IST).replace(hour=3, minute=0, second=0, microsecond=0)
        if now.astimezone(IST) < end + timedelta(minutes=20):
            end -= timedelta(days=1)
        name = (end - timedelta(days=1)).date().isoformat()
        if name in self.st["reports"] or ist(self.st["started"]) >= end:
            return
        (DIR / "reports").mkdir(parents=True, exist_ok=True)
        (DIR / "reports" / f"{name}.md").write_text(self.report(end - timedelta(days=1), end))
        self.st["reports"].append(name)
        _write(STATE, self.st)

    def report(self, start, end):
        ev = [e for e in self.events if start <= datetime.fromisoformat(e["t"]) < end]
        by = lambda k: [e for e in ev if e["type"] == k]                                      # noqa: E731
        tr, oc = by("trade"), by("outcome")
        s = lb.stats([e["net"] for e in tr])
        gross = sum(e["gross"] for e in tr) / len(tr) if tr else 0
        L = [f"# Market Monitor report, {start.astimezone(IST):%d %b %Y}", "",
             f"{len(by('pattern'))} candle patterns, {len(by('move'))} unusual moves, {len(tr)} simulated trades.", ""]
        if tr:
            L += [f"Trades: {s['hit']:.0%} won after costs. Average {gross:+.3%} before costs, {s['avg']:+.3%} after.",
                  f"Simulated result: {sum(e['account'] for e in tr if e.get('counted', True)):+.2%}.", ""]
            for r in ROLES:
                x = lb.stats([e["net"] for e in tr if e["bot"] == r])
                if x["n"]:
                    L.append(f"- {r}: {x['n']} trades, {x['hit']:.0%} won, average {x['avg']:+.3%} after costs")
            L.append("")
        f = by("ftrade")
        if f:
            L += [f"Futures and options: {len(f)} simulated trades, {sum(e['net'] > 0 for e in f)} won after costs, {sum(e['account'] for e in f):+.2%} of their own account.", ""]
        o = (self.st.get("research") or {}).get("orders", {})
        if o:
            L.append("## Orders to the bots")
            L += [f"- {k.split('|')[0]} on {lb.MARKETS[k.split('|')[1]][0]}: {'half size' if v['size'] else 'rests'}, {v['why']}" for k, v in o.items()] + [""]
        if oc:
            L += [f"Candle patterns were right {sum(e['right'] for e in oc)} of {len(oc)} times an hour later "
                  "(a coin toss gives about half).", ""]
        if by("diary"):
            L.append("## How each market went")
            for e in by("diary"):
                L.append(f"- **{lb.MARKETS[e['sym']][0]}** {e['ret']:+.2%} (opened {e['gap']:+.2%}); high at {ist(e['high_t']):%H:%M}, low at "
                         f"{ist(e['low_t']):%H:%M}, biggest candle {e['big']:+.2%} at {ist(e['big_t']):%H:%M} IST")
                L += [f"  - {h['title']} ({h['source']})" for h in e["news"][:2]]
            L.append("")
        if by("move"):
            L.append("## Unusual moves and what the news said")
            for e in by("move")[-15:]:
                L.append(f"- {ist(e['t']):%H:%M} {lb.MARKETS[e['sym']][0]} {e['ret']:+.2%} in 15 minutes"
                         + (f", together with {', '.join(e['also'])}" if e["also"] else ""))
                L += [f"  - {h['title']} ({h['source']})" for h in e["news"][:2]]
            L.append("")
        L.append("Headlines are from the same time. They are possible reasons, not proven ones.")
        return "\n".join(L)

    def account(self):
        return sum(e["account"] for e in self.trades() if e.get("counted", True))

    def reading(self, sym):
        """How far the market's own bots agree. A description, not a forecast."""
        m = self.st["markets"][sym]
        a, d = m["dir"], m.get("day_dir", "sideways")
        if a == d != "sideways":
            return f"{'Up' if a == 'bull' else 'Down'} on both 15-minute and daily charts"
        if "sideways" in (a, d):
            return "No clear direction" if a == d else f"Only the {'15-minute' if d == 'sideways' else 'daily'} chart is {'up' if 'bull' in (a, d) else 'down'}"
        return "15-minute and daily charts disagree"

    def derivatives_view(self):
        """Futures and options for the page. Results are shares of their own practice account, one lot each."""
        t = sorted(self.fno_trades(), key=lambda e: e["t"])
        return {"bots": len(fno.BOTS), "account": sum(e["account"] for e in t),
                "open": [{"sym": s, "bot": r, "what": b["pos"]["what"], "time": b["pos"]["time"], "now": b["pos"]["now"], "share": b["pos"]["risk"] / fno.CAP[fno.money(s)]}
                         for s, x in self.st.get("fno", {}).get("under", {}).items() for r, b in x.items() if b["pos"]],
                "closed": [{k: e[k] for k in ("sym", "bot", "what", "entry_time", "t", "exit_why", "gross", "net", "account")} for e in t[-100:]],
                "by": {r: {**lb.stats([e["net"] for e in t if e["bot"] == r]), "account": sum(e["account"] for e in t if e["bot"] == r)} for r in fno.ROLES}}

    def snapshot(self, now):
        paused, live, mk = _read(CONTROLS, {}).get("paused", []), {}, []
        for r in ROLES:
            t = self.trades(r)
            live[r] = {**lb.stats([e["net"] for e in t]), "gross": sum(e["gross"] for e in t) / len(t) if t else 0,
                       "gross_hit": sum(e["gross"] > 0 for e in t) / len(t) if t else 0}
        pat = {p: {"n": 0, "right": 0} for p in lb.PATTERNS}
        for e in self.events:
            if e["type"] == "outcome":
                pat[e["name"]]["n"] += 1
                pat[e["name"]]["right"] += e["right"]
        for s, (name, desk, _, _) in lb.MARKETS.items():
            m = self.st["markets"].get(s)
            if not m:
                mk.append({"sym": s, "name": name, "desk": desk, "status": "no data"})
                continue
            age = now - datetime.fromisoformat(m["last"])
            opened = lb.is_open(desk, now)
            status = "closed" if not opened else "live" if age < timedelta(minutes=75) else "no new prices"
            price, change = lb.today(m["price"], m["prev"], lb.session_time(datetime.fromisoformat(m["last"]), desk).date().isoformat(),
                                     status == "live", self.st.get("official", {}).get(s))
            mk.append({"sym": s, "name": name, "desk": desk, "status": status, "price": price, "change": change,
                       "dir": m["dir"], "since": m["dir_since"], **{k: m.get(k) for k in ("day_dir", "day_since", "strip", "chg", "odds")}, "reading": self.reading(s), "spark": m["spark"], "spark_t": m.get("spark_t"),
                       "last": m["last"], "paused": s in paused, "benched": [r for r in ROLES if self.size(r, s) == 0],
                       "open": [{"bot": r, **t["pos"], "now": t["pos"]["dir"] * (m["price"] / t["pos"]["entry"] - 1)}
                                for r, t in (m["traders"] | m.get("swing", {}).get("bots", {})).items() if t["pos"]],
                       "waiting": {**({r: lb.waiting(r, self.bars[s], len(self.bars[s]) - 1, m["traders"][r]) for r in ACTIVE} if s in self.bars else {}),
                                   **m.get("swing", {}).get("waiting", {})}})
        feed = sorted((e for e in self.events), key=lambda e: e["t"])[-150:][::-1]
        return {"at": now.isoformat(), "started": self.st["started"], "bots": N_BOTS, "every": EVERY, "markets": mk, "feed": feed,
                "names": {s: m[0] for s, m in lb.MARKETS.items()}, "account": self.account(), "trades": len(self.trades()),
                "closed": [[e["sym"], e["bot"], e["dir"], e["entry_time"], e["t"], round(e["gross"], 6), round(e["net"], 6), round(e["size"], 4),
                            int(e.get("counted", True))] for e in sorted(self.trades(), key=lambda e: e["t"])],
                "research": self.st.get("research"), "fno": self.derivatives_view(), "live": live, "patterns_live": pat, "pattern_info": lb.PATTERNS, "study": self.st.get("study"),
                "worth": self.worth_testing(), "world": self.st.get("world"), "ipos": self.st.get("ipos"), "sectors": self.st.get("sectors"),
                "breadth": self.st.get("breadth"), "links": self.st.get("links"), "names_watched": uni.N_NAMES, "reports": self.st["reports"][-14:]}

    def text(self, arg=""):
        """The orchestrator's answer to /floor."""
        p = arg.split()
        if p and p[0].lower() in ("pause", "resume"):
            sym = find_market(" ".join(p[1:]))
            if not sym:
                return f"Which market? e.g. /floor {p[0]} btc"
            c = _read(CONTROLS, {})
            c["paused"] = sorted((set(c.get("paused", [])) | {sym}) if p[0].lower() == "pause" else set(c.get("paused", [])) - {sym})
            _write(CONTROLS, c)
            if CLOUD:
                import publish
                done = publish.publish(["journal/live_controls.json"])
                if "pushed" not in done and "nothing new" not in done:
                    return f"{lb.MARKETS[sym][0]}: saved here, but GitHub did not get it. {done}"
            return (f"{lb.MARKETS[sym][0]}: " + ("no new trades from the next round. Open ones still finish." if p[0].lower() == "pause"
                                                else "its traders are back at work."))
        if not self.st["started"]:
            return "Market Monitor has not run yet."
        now = datetime.now(UTC)
        if p and p[0].lower() == "report":
            return self.report(now - timedelta(hours=24), now)[:3800]
        d = _read(DATA, None) or self.snapshot(now)
        if p and p[0].lower() in [r.lower().split()[0] for r in uni.UNIVERSE] and len(p) == 1 and d.get("breadth"):
            return breadth_text(next(r for r in uni.UNIVERSE if r.lower().split()[0] == p[0].lower()), d)
        if p and p[0].lower() in ("news", "ipo", "ipos", "sectors"):
            return desk_text(p[0].lower(), d)
        age = (now - datetime.fromisoformat(d["at"])).total_seconds() / 60
        if arg.strip():
            sym = find_market(arg)
            if not sym:
                return "I don't watch that market. I watch: " + ", ".join(m[0] for m in lb.MARKETS.values())
            m = next(x for x in d["markets"] if x["sym"] == sym)
            if "price" not in m:
                return f"{m['name']}: no data yet."
            L = [f"{m['name']} ({m['status']}): {m['price']:,.2f}, {m['change']:+.2%} on the day", m["reading"]]
            if m.get("odds"):
                L.append(odds_text(m))
            L += [f"Simulated trade open: {o['bot']} {ARROW[o['dir']]} from {o['entry']:,.2f}, now {o['now']:+.2%}, stop {o['stop']:,.2f}" for o in m["open"]]
            L += [f"Research agent: {x}" for x in (((d.get("research") or {}).get("markets") or {}).get(sym) or {}).get("say", [])]
            L += [describe(e) for e in reversed(self.events) if e["sym"] == sym][:6]
            return "\n".join(L)
        live = [m for m in d["markets"] if m["status"] == "live"]
        L = [f"Market Monitor: {N_BOTS} agents, {len(live)} of {len(lb.MARKETS)} markets live"
             + (f". NOT RUNNING: last round was {age:.0f} minutes ago." if age > LATE else "")]
        L += [f"- {m['name']} {m['change']:+.2%}: {m['reading']}" for m in live]
        L.append(f"Simulated trades so far: {d['trades']}, result {d['account']:+.2%}, open now: {sum(len(m.get('open', [])) for m in d['markets'])}")
        if d.get("fno"):
            L.append(f"Futures and options, simulated: {sum(x['n'] for x in d['fno']['by'].values())} closed, {d['fno']['account']:+.2%} of their own account, open now: {len(d['fno']['open'])}")
        ready = [w for w in d["worth"] if w["ready"]]
        L.append("Worth a real test: " + ", ".join(f"{w['what']} on {d['names'][w['sym']]}" for w in ready) if ready else
                 "Strategies that have passed so far: none. All trades are simulated.")
        return "\n".join(L)


def odds_text(m):
    o = m["odds"]
    word = {"bull": "bullish", "bear": "bearish", "sideways": "sideways"}[m["day_dir"]]
    return (f"Measured odds: when the daily trend was {word} like now, it was higher a month later {o['up']:.0%} of the time "
            f"(any day: {o['normal']:.0%}); worst month {o['worst']:+.0%}. Past only, not a promise.")


def breadth_text(region, d):
    b = d["breadth"].get(region)
    if not b:
        return f"{region}: no data yet."
    a = b["all"]
    L = [f"{region}: {a['bull']} of {a['n']} bullish, {a['bear']} bearish on the daily chart. Last day: {a['day_up']} up, {a['day_down']} down, average {a['day']:+.2%}."]
    L += [f"- {g}: {s['day']:+.2%} on the day, {s['month']:+.1%} in a month, {s['bull']} of {s['n']} bullish"
          for g, s in sorted(b["sectors"].items(), key=lambda x: -(x[1]["day"] or 0)) if s["day"] is not None and s["month"] is not None]
    return "\n".join(L)


def desk_text(what, d):
    if what == "news":
        w = d.get("world")
        return "\n".join(f"{x['topic']}: {x['items'][0]['title']} ({x['items'][0]['source']})" for x in w["items"]) if w else "No news yet."
    if what == "sectors":
        w = d.get("sectors")
        return "Industries by last month (last year):\n" + "\n".join(
            f"{x['where']} {x['name']}: {x['month']:+.1%}" + (f" ({x['year']:+.0%})" if x["year"] is not None else "")
            for x in w["items"]) if w else "No sector data yet."
    w = d.get("ipos")
    if not w:
        return "No IPO list yet."
    return "IPOs on NSE (a list, not a recommendation):\n" + ("\n".join(
        f"{x['name']}: {x['opens']} to {x['closes']}, {x['price']}, {x['kind']}" for x in w["items"]) or "none announced right now")


def describe(e):
    t = f"{ist(e['t']):%d %b %H:%M}"
    k = e["type"]
    if k == "direction":
        return f"{t} direction changed: {e['from']} to {e['to']}"
    if k == "pattern":
        return f"{t} {e['name']} (textbook says {ARROW[e['dir']]})"
    if k == "outcome":
        return f"{t} {e['name']} was {'right' if e['right'] else 'wrong'}: {e['ret']:+.2%} an hour later"
    if k == "move":
        return f"{t} unusual {e['ret']:+.2%} candle" + (f". News then: {e['news'][0]['title']}" if e["news"] else "")
    if k == "open":
        return f"{t} {e['bot']} agent {'buy' if e['dir'] > 0 else 'short'} at {e['entry']:,.2f}"
    if k == "fopen":
        return f"{t} {e['bot']} agent: {e['what']}"
    if k in ("trade", "ftrade"):
        return f"{t} {e['bot']} closed ({e['exit_why']}): {e['net']:+.2%} after costs"
    return f"{t} day ended {e['ret']:+.2%}"


# ---------- running ----------

class Web(BaseHTTPRequestHandler):
    """Read-only, this computer only, and only these addresses."""

    def do_GET(self):
        path, kind = {"/": (PAGE, "text/html"), **{f"/{n}.json": (STATE.with_name(f"{n}.json"), "application/json")
                                                                  for n in ("data", "stocks", "candles", "news", "history", "company_history", "ipo")}}.get(self.path.split("?")[0], (None, None))
        if not path or not path.exists():
            self.send_error(404)
            return
        body = path.read_bytes()
        self.send_response(200)
        self.send_header("Content-Type", f"{kind}; charset=utf-8")
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *a):
        pass


def cloud():
    """One round on GitHub Actions. Missed or late runs change no trade: the next one works through every candle since."""
    f = Floor()
    before = list(f.st["reports"])
    n, _ = f.round()
    print(f"round done: {n} new log entries")
    for name in f.st["reports"]:
        if name not in before and os.environ.get("TELEGRAM_BOT_TOKEN"):
            import telegram_bot as tg
            try:                                           # silent: it arrives in the night
                tg._call("sendMessage", {"chat_id": tg.CHAT_ID, "text": (DIR / "reports" / f"{name}.md").read_text()[:3800],
                                         "disable_notification": True, "disable_web_page_preview": True})
            except Exception as e:
                print("Telegram failed:", type(e).__name__)


def run():
    try:
        web = ThreadingHTTPServer(("127.0.0.1", PORT), Web)      # also stops a second copy from running
    except OSError:
        sys.exit(f"Port {PORT} is busy: Market Monitor is probably running already. See http://localhost:{PORT}")
    threading.Thread(target=web.serve_forever, daemon=True).start()
    print(f"Practice floor: {N_BOTS} bots on {len(lb.MARKETS)} markets. Paper only. Dashboard: http://localhost:{PORT}  (Ctrl+C stops it)")
    floor = Floor()
    while True:
        try:
            n, awake = floor.round()
            print(f"{datetime.now(IST):%d %b %H:%M} round done: {n} new log entries; awake: {', '.join(awake)}", flush=True)
        except Exception as e:                             # start again from the last saved state, so nothing is half done
            print(f"{datetime.now(IST):%d %b %H:%M} round failed, trying again: {type(e).__name__}: {e}", flush=True)
            floor = Floor()
        time.sleep(EVERY - time.time() % EVERY + 5)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--once", action="store_true")
    ap.add_argument("--status", action="store_true")
    ap.add_argument("--cloud", action="store_true")
    a = ap.parse_args()
    if a.status:
        print(Floor().text())
    elif a.cloud:
        cloud()
    elif a.once:
        f = Floor()
        print(f.round())
        print(f.text())
    else:
        try:
            run()
        except KeyboardInterrupt:
            print("stopped")
