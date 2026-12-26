"""The futures and options traders of Market Monitor, on paper, with prices really quoted at that moment.

Underlyings: Nifty 50, Bank Nifty, Reliance, HDFC Bank (NSE) and S&P 500, Nasdaq 100, Apple, Nvidia (US options, Yahoo).
  futures     India only: one lot with the daily trend, long or short; out when the trend ends, 4% against it, or before expiry
  optbuy      buys one call or put near the price, with the 15-minute direction; out at +50%, -30% or before the close
  optspread   buys an option and sells a further one, with the daily trend; the most it can lose is what it paid
  optcondor   sells a call and a put away from the price and buys further ones for protection; earns if the price stays between

One lot each. An option is bought at the seller's price and sold at the buyer's price, so the gap between them is paid.
Only looked at once per round (about 15 minutes), so a stop can be passed. No history: old option prices are not free.
"""
import csv
import io
from datetime import date, datetime, timedelta

import live_bots as lb

ROLES = ("futures", "optbuy", "optspread", "optcondor")
UNDER = {"^NSEI": ("NIFTY", "Indices"), "^NSEBANK": ("BANKNIFTY", "Indices"), "RELIANCE.NS": ("RELIANCE", "Equity"), "HDFCBANK.NS": ("HDFCBANK", "Equity"),
         "SPY": None, "QQQ": None, "AAPL": None, "NVDA": None}
CAP = {"INR": 2_000_000, "USD": 100_000}                   # practice capital that results are measured against
BOTS = [(s, r) for s in UNDER for r in ROLES if UNDER[s] or r != "futures"]
DAYS = {"optbuy": (2, 40), "optspread": (10, 45), "optcondor": (5, 40)}      # days to expiry when opening


def money(sym):
    return "INR" if UNDER[sym] else "USD"


def leg_cost(cur, premium, lot, selling):
    """Assumed: India 24 rupees an order plus 0.05% of the premium when buying, 0.20% when selling; US 0.70 dollars a contract."""
    return 24 + premium * lot * (0.0020 if selling else 0.0005) if cur == "INR" else 0.70


def fut_cost(notional):
    return 48 + 0.0008 * notional                          # assumed for the way in and out together


# ---------- prices ----------

class Quotes:
    """Real quotes, each asked for at most once per round."""

    def __init__(self, now, store, nse=None, yahoo=None):
        self.now, self.store, self._nse, self._yahoo, self.seen, self.spot = now, store, nse, yahoo, {}, {}

    def nse(self, path):
        if self._nse is None:
            import live_ipo
            self._nse = live_ipo.session()
        return self._nse(path)

    def yahoo(self, sym):
        if self._yahoo is None:
            import yfinance as yf
            self._yahoo = yf.Ticker
        return self._yahoo(sym)

    def once(self, key, f):
        if key not in self.seen:
            try:
                self.seen[key] = f()
            except Exception as e:
                print("F&O prices failed:", *key, type(e).__name__)
                self.seen[key] = None
        return self.seen[key]

    def fresh(self, text):
        t = datetime.strptime(text, "%d-%b-%Y %H:%M:%S") - timedelta(hours=5, minutes=30)
        return abs(self.now.replace(tzinfo=None) - t) < timedelta(minutes=20)

    def expiries(self, sym):
        def f():
            if UNDER[sym]:
                return [datetime.strptime(x, "%d-%b-%Y").date().isoformat() for x in self.nse(f"option-chain-contract-info?symbol={UNDER[sym][0]}")["expiryDates"]]
            return list(self.yahoo(sym).options)
        return self.once(("expiries", sym), f) or []

    def chain(self, sym, expiry):
        """{(strike, "C" or "P"): (price to sell at, price to buy at)}, or None if the quotes are missing or old."""
        def f():
            out = {}
            if UNDER[sym]:
                name, kind = UNDER[sym]
                r = self.nse(f"option-chain-v3?type={kind}&symbol={name}&expiry={date.fromisoformat(expiry):%d-%b-%Y}")["records"]
                if not self.fresh(r["timestamp"]):
                    return None
                self.spot[sym] = float(r["underlyingValue"])
                for x in r["data"]:
                    for k, cp in (("CE", "C"), ("PE", "P")):
                        q = x.get(k) or {}
                        if q.get("strikePrice") and q.get("sellPrice1"):
                            out[float(q["strikePrice"]), cp] = (float(q.get("buyPrice1") or 0), float(q["sellPrice1"]))
            else:
                c = self.yahoo(sym).option_chain(expiry)
                for t, cp in ((c.calls, "C"), (c.puts, "P")):
                    for k, b, a in zip(t["strike"], t["bid"], t["ask"]):
                        if a > 0:
                            out[float(k), cp] = (float(b) if b == b else 0.0, float(a))
            return out or None
        return self.once(("chain", sym, expiry), f)

    def futures(self, sym):
        """{expiry: last price} of the index or share future."""
        def f():
            r = self.nse(f"NextApi/apiClient/GetQuoteApi?functionName=getSymbolDerivativesData&symbol={UNDER[sym][0]}")
            if not self.fresh(r["timestamp"]):
                return None
            return {datetime.strptime(x["expiryDate"], "%d-%b-%Y").date().isoformat(): float(x["lastPrice"])
                    for x in r["data"] if x["instrumentType"].startswith("FUT") and x["lastPrice"]}
        return self.once(("future", sym), f) or {}

    def lot(self, sym, expiry):
        """Shares in one contract, from NSE's own list (it changes from month to month)."""
        if not UNDER[sym]:
            return 100
        if self.store.get("lots_at") != self.now.date().isoformat():
            def f():
                import requests
                r = requests.get("https://nsearchives.nseindia.com/content/fo/fo_mktlots.csv", headers={"User-Agent": "Mozilla/5.0"}, timeout=20)
                r.raise_for_status()
                return lots(r.text)
            got = self.once(("lots", ""), f)
            if got:
                self.store.update(lots=got, lots_at=self.now.date().isoformat())
        return self.store.get("lots", {}).get(f"{UNDER[sym][0]} {date.fromisoformat(expiry):%b-%y}".upper())


def lots(text):
    rows = [[c.strip() for c in r] for r in csv.reader(io.StringIO(text))]
    head, want = rows[0], {v[0] for v in UNDER.values() if v}
    return {f"{r[1]} {m}".upper(): int(r[i]) for r in rows[1:] if len(r) > 2 and r[1] in want for i, m in enumerate(head) if i > 1 and i < len(r) and r[i].isdigit()}


# ---------- the rules ----------

def near(strikes, x):
    return min(strikes, key=lambda k: abs(k - x))


def quoted(chain, k, cp):
    """A quote good enough to open with: both sides there and not too far apart."""
    b, a = chain.get((k, cp), (0, 0))
    return b > 0 and a - b <= max(0.15 * (a + b) / 2, 0.1)


def pick(role, chain, spot, way):
    """Legs [strike, C or P, +1 bought / -1 sold] for a new trade, or None."""
    strikes = sorted({k for k, _ in chain})
    if len(strikes) < 5:
        return None
    mid = near(strikes, spot)
    if role == "optbuy":
        legs = [[mid, "C" if way > 0 else "P", 1]]
    elif role == "optspread":
        cp = "C" if way > 0 else "P"
        legs = [[mid, cp, 1], [near(strikes, spot * (1 + 0.025 * way)), cp, -1]]
    else:
        if not (quoted(chain, mid, "C") and quoted(chain, mid, "P")):
            return None
        move = sum(sum(chain[mid, cp]) / 2 for cp in "CP")     # what the options say the price may move by expiry
        legs = [[near(strikes, spot + move), "C", -1], [near(strikes, spot + 1.5 * move), "C", 1],
                [near(strikes, spot - move), "P", -1], [near(strikes, spot - 1.5 * move), "P", 1]]
    if len({(k, cp) for k, cp, _ in legs}) < len(legs) or not all(quoted(chain, k, cp) for k, cp, _ in legs):
        return None
    return legs


def fill(chain, legs, opening):
    """Total price of the legs: bought at the asked price, sold at the bid. None if a leg has no quote."""
    total = 0.0
    for k, cp, q in legs:
        if (k, cp) not in chain:
            return None
        bid, ask = chain[k, cp]
        total += q * (ask if (q > 0) == opening else bid)
    return total


def words(role, legs, expiry, price=None, way=1):
    end = f"{date.fromisoformat(expiry):%d %b}"
    if role == "futures":
        return f"{'Bought' if way > 0 else 'Sold'} one lot of the {end} future at {price:,.2f}"
    say = lambda k, cp, q: f"{'bought' if q > 0 else 'sold'} {k:g} {'call' if cp == 'C' else 'put'}"      # noqa: E731
    t = ", ".join(say(*x) for x in legs)
    return f"{t[0].upper()}{t[1:]}, expiry {end}"


def close_pos(p, sym, value, now, why):
    """`value`: what the position is worth when closed, per share."""
    cur, lot = money(sym), p["lot"]
    gross = (value - p["value"]) * lot * (p["dir"] if p["role"] == "futures" else 1)
    cost = p["cost"] if p["role"] == "futures" else p["cost"] + sum(leg_cost(cur, p.get("each", {}).get(f"{k:g}{cp}", 0), lot, q > 0) for k, cp, q in p["legs"])
    return {"type": "ftrade", "bot": p["role"], "dir": p["dir"], "what": p["what"], "entry": p["value"], "entry_time": p["time"], "exit": value, "exit_why": why,
            "gross": gross / p["risk"], "net": (gross - cost) / p["risk"], "account": (gross - cost) / CAP[cur], "account_gross": gross / CAP[cur], "t": now.isoformat()}


def why_out(p, value, m, left, days):
    """The reason to close now, or None."""
    if p["role"] == "futures":
        r = p["dir"] * (value / p["value"] - 1)
        return "4% against it" if r <= -0.04 else "close to expiry" if days <= 2 else "the daily trend ended" if m.get("day_dir") != ("bull" if p["dir"] > 0 else "bear") else None
    won = value - p["value"]
    if p["role"] == "optbuy":
        return "loss limit" if won <= -0.3 * p["value"] else "target" if won >= 0.5 * p["value"] else "end of day" if left <= 30 else None
    if p["role"] == "optspread":
        if won <= -0.5 * p["value"]:
            return "loss limit"
        if won >= 0.5 * (p["width"] - p["value"]):
            return "target"
        return "close to expiry" if days <= 3 else "the daily trend ended" if m.get("day_dir") != ("bull" if p["dir"] > 0 else "bear") else None
    credit = -p["value"]
    return "loss limit" if won <= -credit else "target" if won >= 0.5 * credit else "close to expiry" if days <= 1 else None


def intrinsic(legs, spot):
    return sum(q * max(0.0, (spot - k) if cp == "C" else (k - spot)) for k, cp, q in legs)


def visit(st, sym, m, now, quotes, may_open, live):
    """One look at one underlying. `st` is its saved state, `m` the market's (dir, day_dir, price). Returns the events."""
    ev, desk = [], lb.MARKETS[sym][1]
    t = lb.session_time(now, desk)
    today, minute = t.date(), t.hour * 60 + t.minute
    left, gone = lb.DESKS[desk]["close"] - minute, minute - lb.DESKS[desk]["open"]
    for s, role in BOTS:
        if s != sym:
            continue
        b = st.setdefault(role, {"pos": None, "day": None})
        p = b["pos"]
        if p:
            end = date.fromisoformat(p["expiry"])
            if today > end:                                # no look was possible before expiry: settle on the last price of the underlying
                v = m["price"] if role == "futures" else intrinsic(p["legs"], m["price"])
                ev.append(close_pos(p, sym, v, now, "expired"))
                b.update(pos=None, day=today.isoformat())
                continue
            if not live:
                continue
            if role == "futures":
                v = quotes.futures(sym).get(p["expiry"])
            else:
                c = quotes.chain(sym, p["expiry"])
                v = fill(c, p["legs"], False) if c else None
                if v is not None:
                    p["each"] = {f"{k:g}{cp}": c[k, cp][0 if q > 0 else 1] for k, cp, q in p["legs"]}
            if v is None:
                continue
            p["now"] = (v - p["value"]) * p["lot"] * (p["dir"] if role == "futures" else 1) / p["risk"]
            why = why_out(p, v, m, left, (end - today).days)
            if why:
                ev.append(close_pos(p, sym, v, now, why))
                b.update(pos=None, day=today.isoformat())
            continue
        if not live or b["day"] == today.isoformat() or gone < 60 or left < 90 or not may_open(role):
            continue                                       # one new trade a day, none in the first hour or the last hour and a half
        way = {"bull": 1, "bear": -1}.get(m["dir"] if role == "optbuy" else m.get("day_dir"), 0)
        if not way and role != "optcondor":
            continue
        cur = money(sym)
        if role == "futures":
            f = {e: x for e, x in quotes.futures(sym).items() if (date.fromisoformat(e) - today).days >= 4}
            if not f:
                continue
            e = min(f)
            lot = quotes.lot(sym, e)
            if not lot:
                continue
            p = {"legs": [], "value": f[e], "risk": f[e] * lot, "cost": fut_cost(f[e] * lot)}
        else:
            lo, hi = DAYS[role]
            e = next((x for x in sorted(quotes.expiries(sym)) if lo <= (date.fromisoformat(x) - today).days <= hi), None)
            c = quotes.chain(sym, e) if e else None
            lot = quotes.lot(sym, e) if e else None
            legs = pick(role, c, quotes.spot.get(sym, m["price"]), way) if c and lot else None
            if not legs:
                continue
            v = fill(c, legs, True)
            width = abs(legs[0][0] - legs[1][0]) if len(legs) > 1 else 0
            if role == "optcondor":
                width = max(width, abs(legs[2][0] - legs[3][0]))
            risk = width + v if role == "optcondor" else v         # a condor is paid for: v is below zero
            if v == 0 or (role == "optcondor" and -v < 0.15 * width) or (role == "optspread" and not 0 < v < 0.8 * width) or risk <= 0:
                continue                                   # a poor deal: hardly anything to earn for the risk
            p = {"legs": legs, "value": v, "width": width, "risk": risk * lot,
                 "cost": sum(leg_cost(cur, c[k, cp][1 if q > 0 else 0], lot, q < 0) for k, cp, q in legs)}
        b["pos"] = {**p, "role": role, "dir": way or 1, "lot": lot, "expiry": e, "time": now.isoformat(), "what": words(role, p["legs"], e, p["value"], way), "now": 0.0}
        b["day"] = today.isoformat()
        ev.append({"type": "fopen", "bot": role, "t": now.isoformat(), "dir": way or 1, "what": b["pos"]["what"], "lot": lot, "value": p["value"], "share": p["risk"] / CAP[cur]})
    return ev
