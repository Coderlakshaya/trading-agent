"""Daily market journal: India + US (New York) + global, written every morning before the research batch.

    python backtest/market_journal.py            # writes journal/market/<date>.md, appends research/market_log.csv
    python backtest/market_journal.py --no-ai    # skip the Claude explanation

What it records each day:
  - index, sector, volatility, currency, bond-yield and commodity moves (1 day, 5 days, and how unusual vs the last 20 days)
  - biggest movers among today's Nifty 100 members and US mega caps, with their latest headlines
  - market and IPO headlines (title, source, link only)
  - trend status (above or below the 50- and 200-day averages): this is what our trend strategies react to
  - historical context: what usually followed a move like today's (descriptive statistics, not a forecast)
  - optional: a short explanation by Claude that may only cite the headlines given to it (needs ANTHROPIC_API_KEY)

Descriptive only. Nothing here changes a strategy, a rule or a research verdict.
"""
import argparse
import csv
import os
import sys
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta, timezone
from email.utils import parsedate_to_datetime
from pathlib import Path
from urllib.parse import quote_plus

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT / "agent"))
import backtest as bt  # noqa: E402

IST = timezone(timedelta(hours=5, minutes=30))
OUTDIR = ROOT / "journal" / "market"
LOG = ROOT / "research" / "market_log.csv"
PIT = HERE / "pit" / "broad_intervals_NIFTY100.csv"
MODEL = os.environ.get("JOURNAL_MODEL", "claude-opus-5-5")

WATCH = [  # symbol, name, group, kind ("pct" price, "pts" level change)
    # India
    ("^NSEI", "Nifty 50", "India", "pct"), ("^BSESN", "Sensex", "India", "pct"), ("^NSEBANK", "Nifty Bank", "India", "pct"),
    ("^NSMIDCP", "Nifty Next 50", "India", "pct"), ("^CRSLDX", "Nifty 500", "India", "pct"),
    ("^NSEMDCP50", "Nifty Midcap 50", "India", "pct"), ("^INDIAVIX", "India VIX", "India", "pts"),
    ("^CNXIT", "IT", "India sectors", "pct"), ("^CNXPHARMA", "Pharma", "India sectors", "pct"),
    ("^CNXAUTO", "Auto", "India sectors", "pct"), ("^CNXFMCG", "FMCG", "India sectors", "pct"),
    ("^CNXMETAL", "Metal", "India sectors", "pct"), ("^CNXENERGY", "Energy", "India sectors", "pct"),
    ("^CNXREALTY", "Realty", "India sectors", "pct"), ("^CNXPSUBANK", "PSU Bank", "India sectors", "pct"),
    ("NIFTY_FIN_SERVICE.NS", "Financial services", "India sectors", "pct"), ("^CNXINFRA", "Infrastructure", "India sectors", "pct"),
    ("^CNXMEDIA", "Media", "India sectors", "pct"), ("^CNXPSE", "PSU companies", "India sectors", "pct"),
    ("^CNXCONSUM", "Consumption", "India sectors", "pct"), ("^CNXMNC", "MNC", "India sectors", "pct"),
    # United States
    ("^GSPC", "S&P 500", "US", "pct"), ("^IXIC", "Nasdaq", "US", "pct"), ("^DJI", "Dow Jones", "US", "pct"),
    ("^RUT", "Russell 2000 (small caps)", "US", "pct"), ("RSP", "S&P 500 equal weight", "US", "pct"), ("^VIX", "VIX", "US", "pts"),
    ("XLK", "Tech", "US sectors", "pct"), ("XLF", "Financials", "US sectors", "pct"), ("XLE", "Energy", "US sectors", "pct"),
    ("XLV", "Health care", "US sectors", "pct"), ("XLY", "Consumer discretionary", "US sectors", "pct"),
    ("XLP", "Consumer staples", "US sectors", "pct"), ("XLI", "Industrials", "US sectors", "pct"),
    ("XLB", "Materials", "US sectors", "pct"), ("XLU", "Utilities", "US sectors", "pct"),
    ("XLRE", "Real estate", "US sectors", "pct"), ("XLC", "Communication", "US sectors", "pct"),
    # Rest of the world
    ("^STOXX50E", "Euro Stoxx 50", "Europe", "pct"), ("^GDAXI", "Germany DAX", "Europe", "pct"),
    ("^FCHI", "France CAC 40", "Europe", "pct"), ("^FTSE", "UK FTSE 100", "Europe", "pct"), ("^SSMI", "Switzerland SMI", "Europe", "pct"),
    ("^N225", "Japan Nikkei 225", "Asia-Pacific", "pct"), ("000001.SS", "China Shanghai", "Asia-Pacific", "pct"),
    ("^HSI", "Hong Kong Hang Seng", "Asia-Pacific", "pct"), ("^KS11", "South Korea Kospi", "Asia-Pacific", "pct"),
    ("^TWII", "Taiwan", "Asia-Pacific", "pct"), ("^AXJO", "Australia ASX 200", "Asia-Pacific", "pct"),
    ("^STI", "Singapore", "Asia-Pacific", "pct"), ("^JKSE", "Indonesia", "Asia-Pacific", "pct"),
    ("^GSPTSE", "Canada TSX", "Americas", "pct"), ("^BVSP", "Brazil Bovespa", "Americas", "pct"), ("^MXX", "Mexico IPC", "Americas", "pct"),
    ("^TA125.TA", "Israel TA-125", "Middle East", "pct"), ("EEM", "Emerging markets (EEM)", "Global funds", "pct"),
    ("EFA", "Developed ex-US (EFA)", "Global funds", "pct"),
    # Bonds and rates (yields in percentage points)
    ("^IRX", "US 3-month yield", "Bonds", "pts"), ("^FVX", "US 5-year yield", "Bonds", "pts"), ("^TNX", "US 10-year yield", "Bonds", "pts"),
    ("^TYX", "US 30-year yield", "Bonds", "pts"), ("TLT", "Long Treasuries (TLT)", "Bonds", "pct"),
    ("HYG", "High-yield bonds (HYG)", "Bonds", "pct"), ("^MOVE", "Bond volatility (MOVE)", "Bonds", "pts"),
    # Currencies
    ("DX-Y.NYB", "US dollar index", "Currencies", "pct"), ("INR=X", "USD/INR", "Currencies", "pct"),
    ("EURUSD=X", "EUR/USD", "Currencies", "pct"), ("JPY=X", "USD/JPY", "Currencies", "pct"),
    ("CNY=X", "USD/CNY", "Currencies", "pct"), ("GBPUSD=X", "GBP/USD", "Currencies", "pct"),
    # Commodities
    ("GC=F", "Gold", "Commodities", "pct"), ("SI=F", "Silver", "Commodities", "pct"), ("HG=F", "Copper", "Commodities", "pct"),
    ("CL=F", "Crude oil WTI", "Commodities", "pct"), ("BZ=F", "Crude oil Brent", "Commodities", "pct"),
    ("NG=F", "Natural gas", "Commodities", "pct"), ("ZW=F", "Wheat", "Commodities", "pct"), ("ZC=F", "Corn", "Commodities", "pct"),
    # Crypto
    ("BTC-USD", "Bitcoin", "Crypto", "pct"), ("ETH-USD", "Ethereum", "Crypto", "pct"), ("SOL-USD", "Solana", "Crypto", "pct"),
]
GROUPS = ["India", "India sectors", "US", "US sectors", "Europe", "Asia-Pacific", "Americas", "Middle East", "Global funds",
          "Bonds", "Currencies", "Commodities", "Crypto"]
REGION_INDEX = {"India": ["^NSEI", "^CRSLDX"], "US": ["^GSPC", "^IXIC", "^RUT"], "Europe": ["^STOXX50E", "^FTSE"],
                "Asia": ["^N225", "000001.SS", "^HSI", "^KS11", "^TWII", "^AXJO"], "Americas": ["^GSPTSE", "^BVSP", "^MXX"]}
TREND_WATCH = ["^NSEI", "^NSEBANK", "^CRSLDX", "^GSPC", "^IXIC", "^STOXX50E", "^N225", "000001.SS", "^BVSP", "GC=F",
               "CL=F", "DX-Y.NYB", "BTC-USD"]
US_NAMES = {"AAPL": "Apple", "MSFT": "Microsoft", "NVDA": "Nvidia", "AMZN": "Amazon", "GOOGL": "Alphabet Google",
            "META": "Meta", "TSLA": "Tesla", "AVGO": "Broadcom", "BRK-B": "Berkshire", "JPM": "JPMorgan", "LLY": "Eli Lilly",
            "V": "Visa", "UNH": "UnitedHealth", "XOM": "Exxon", "WMT": "Walmart", "MA": "Mastercard",
            "JNJ": "Johnson & Johnson", "PG": "Procter & Gamble", "HD": "Home Depot", "COST": "Costco", "NFLX": "Netflix",
            "AMD": "AMD", "ORCL": "Oracle", "CRM": "Salesforce"}
US_MEGA = list(US_NAMES)
STOP = {"the", "of", "and", "ltd", "ltd.", "limited", "india", "(india)", "company", "corporation", "industries", "&"}
NEWS_QUERIES = [("India market", "Sensex Nifty", "IN"), ("India economy and RBI", "RBI rupee FII inflation India economy", "IN"),
                ("India IPOs", "IPO listing NSE BSE", "IN"), ("US market", "Wall Street stocks S&P 500", "US"),
                ("Fed and US economy", "Federal Reserve inflation jobs report Treasury yields", "US"),
                ("US IPOs", "IPO debut Nasdaq NYSE", "US"), ("Europe and Asia", "European stocks Asian markets Nikkei", "US"),
                ("Commodities", "oil prices gold prices OPEC", "US"), ("Crypto", "bitcoin crypto market", "US")]


def india_members():
    iv = pd.read_csv(PIT, parse_dates=["start", "end"])
    cur = iv[iv["end"].isna()]
    return {f"{r.current_symbol}.NS": r.company for r in cur.itertuples()}


def download(symbols):
    import yfinance as yf
    d = yf.download(symbols, period="3y", auto_adjust=True, progress=False, group_by="ticker", threads=True)
    out = {}
    for s in symbols:
        try:
            c = d[s]["Close"].dropna()
            if len(c) > 25:
                out[s] = c
        except KeyError:
            pass
    return out


def us_open():
    now = datetime.now(timezone.utc)
    return now.weekday() < 5 and (13, 30) <= (now.hour, now.minute) < (20, 0)


def move(c, kind):
    r = c.pct_change() if kind == "pct" else c.diff()
    last = float(r.iloc[-1])
    sd = float(r.iloc[-21:-1].std())
    five = float(c.iloc[-1] / c.iloc[-6] - 1) if kind == "pct" else float(c.iloc[-1] - c.iloc[-6])
    return {"date": c.index[-1].date(), "close": float(c.iloc[-1]), "r1": last, "r5": five,
            "z": last / sd if sd > 0 else 0.0, "kind": kind}


def fmt(m):
    if m["kind"] == "pts":
        return f"{m['close']:.2f} ({m['r1']:+.2f} pts, 5d {m['r5']:+.2f})"
    return f"{m['r1']:+.2%} (5d {m['r5']:+.1%})"


def flag(m):
    return " ⚠ unusual" if abs(m["z"]) >= 2.5 else ""


def rss(query, region, n=5, when="1d"):
    """Headlines from the Google News RSS search (title, source, link, time). Last 24 hours; when=None leaves the dates to the query."""
    import requests
    gl, ceid = ("IN", "IN:en") if region == "IN" else ("US", "US:en")
    url = f"https://news.google.com/rss/search?q={quote_plus(query + (f' when:{when}' if when else ''))}&hl=en-{gl}&gl={gl}&ceid={ceid}"
    try:
        x = requests.get(url, timeout=20, headers={"User-Agent": "Mozilla/5.0 (research journal)"}).text
        items = ET.fromstring(x).findall("./channel/item")
    except Exception:
        return []
    out = []
    for it in items[:n]:
        title = (it.findtext("title") or "").strip()
        src = (it.findtext("source") or "").strip()
        if src and title.endswith(" - " + src):
            title = title[: -len(src) - 3]
        try:
            at = parsedate_to_datetime(it.findtext("pubDate")).isoformat()
        except (TypeError, ValueError):
            at = None
        out.append({"title": title, "source": src, "link": it.findtext("link") or "", "at": at})
    return out


def key_words(name):
    return [w.lower().strip("().,") for w in name.split() if w.lower().strip("().,") not in STOP][:2]


def mover_headlines(name, region, n=2):
    """Headlines that actually mention the company (Google News search, filtered by its name)."""
    words = key_words(name)
    items = rss(f'"{" ".join(words)}" shares', region, 8)
    return [i for i in items if words and words[0] in i["title"].lower()][:n]


def ticker_news(sym, n=2):
    import yfinance as yf
    out = []
    try:
        for item in (yf.Ticker(sym).news or [])[:6]:
            c = item.get("content", item)
            when = c.get("pubDate") or ""
            if when and datetime.fromisoformat(when.replace("Z", "+00:00")) < datetime.now(timezone.utc) - timedelta(days=3):
                continue
            link = (c.get("canonicalUrl") or {}).get("url") or (c.get("clickThroughUrl") or {}).get("url") or ""
            out.append({"title": c.get("title", ""), "source": (c.get("provider") or {}).get("displayName", ""), "link": link})
            if len(out) >= n:
                break
    except Exception:
        pass
    return out


def history_context(name, c, today_r):
    """What followed similar days in the past (same direction, at least as big). Descriptive only."""
    r = c.pct_change().dropna()
    if abs(today_r) < 0.005 or len(r) < 500:
        return None
    hist = r.iloc[:-1]
    sel = hist[hist <= today_r] if today_r < 0 else hist[hist >= today_r]
    nxt = r.shift(-1).reindex(sel.index).dropna()
    nxt5 = (c.shift(-5) / c - 1).reindex(sel.index).dropna()
    if len(nxt) < 10:
        return None
    return (f"{name}: on the {len(nxt)} past days with a move like today's ({'≤' if today_r < 0 else '≥'}{today_r:+.1%}), "
            f"the next day averaged {nxt.mean():+.2%} (up {(nxt > 0).mean():.0%} of the time) and the next 5 days "
            f"{nxt5.mean():+.2%}.")


def us_to_india(nifty, spx):
    """How the last US session (closed before each Nifty session) relates to that Nifty session."""
    n, sp = nifty.pct_change().dropna(), spx.pct_change().dropna()
    pos = sp.index.searchsorted(n.index, side="left") - 1          # last US date strictly before the Nifty date
    ok = pos >= 0
    us_before = pd.Series(np.where(ok, sp.values[np.clip(pos, 0, None)], np.nan), index=n.index)
    k = us_before.notna()
    corr = float(np.corrcoef(us_before[k], n[k])[0, 1])
    last_us = float(sp.iloc[-1])
    band = n[k][(us_before[k] - last_us).abs() <= 0.005]
    return corr, last_us, band


def breadth(px, members):
    """India market breadth from today's Nifty 100: how many rose, how many are above their 200-day average."""
    rows = [(px[s].pct_change().iloc[-1], px[s].iloc[-1] > px[s].rolling(200).mean().iloc[-1],
             px[s].iloc[-1] >= px[s].iloc[-252:].max(), px[s].iloc[-1] <= px[s].iloc[-252:].min())
            for s in members if s in px and len(px[s]) > 252]
    if not rows:
        return None
    n = len(rows)
    return {"n": n, "up": sum(r[0] > 0 for r in rows) / n, "a200": sum(r[1] for r in rows) / n,
            "hi": sum(r[2] for r in rows), "lo": sum(r[3] for r in rows)}


def trend_status(c):
    s50, s200 = c.rolling(50).mean().iloc[-1], c.rolling(200).mean().iloc[-1]
    hi = c.iloc[-252:].max()
    return (f"{'above' if c.iloc[-1] > s200 else 'BELOW'} 200-day, {'above' if c.iloc[-1] > s50 else 'below'} 50-day; "
            f"{c.iloc[-1] / hi - 1:+.1%} from its 1-year high")


def explain(md_facts):
    """Optional short explanation by Claude, allowed to cite only the headlines in md_facts."""
    if not (os.environ.get("ANTHROPIC_API_KEY") or os.environ.get("ANTHROPIC_AUTH_TOKEN")):
        return None
    import anthropic
    system = ("You write the 'why' section of a daily market journal for a beginner learning about markets. "
              "Use ONLY the numbers and headlines provided. Never invent news, numbers or causes. Where no headline "
              "explains a move, say the cause is unclear. Mark causes as likely, not certain. No investment advice.")
    prompt = ("Write 4-7 short bullet points in simple English: what moved in India, what moved in the US, any IPO "
              "activity, and the single most important link between them. Cite the headline source in brackets "
              "after each claim that uses a headline.\n\n" + md_facts)
    try:
        resp = anthropic.Anthropic().beta.messages.create(
            model=MODEL, max_tokens=4000, output_config={"effort": "low"},
            betas=["server-side-fallback-2026-07-01"], fallbacks="default",
            system=system, messages=[{"role": "user", "content": prompt}])
    except anthropic.APIConnectionError as e:
        return f"(explanation unavailable: connection error {e})"
    except anthropic.APIStatusError as e:
        return f"(explanation unavailable: API error {e.status_code})"
    if resp.stop_reason == "refusal":
        return "(explanation unavailable: the model declined)"
    return "\n".join(b.text for b in resp.content if b.type == "text").strip() or None


def append_log(rows):
    LOG.parent.mkdir(parents=True, exist_ok=True)
    cols = ["date", "symbol", "name", "group", "close", "r1", "r5", "z"]
    old = list(csv.DictReader(open(LOG))) if LOG.exists() else []
    seen = {(r["date"], r["symbol"]) for r in old}
    new = [r for r in rows if (r["date"], r["symbol"]) not in seen]
    with open(LOG, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        w.writerows(old + new)
    return len(new)


def build(use_ai=True):
    today = datetime.now(IST).date()
    members = india_members()
    syms = [w[0] for w in WATCH] + US_MEGA + list(members)
    px = download(syms)
    m = {s: move(px[s], k) for s, _, _, k in WATCH if s in px}
    names = {s: n for s, n, _, _ in WATCH}

    def movers(universe, label_of):
        mv = {s: move(px[s], "pct") for s in universe if s in px}
        latest = max(v["date"] for v in mv.values())
        mv = {s: v for s, v in mv.items() if v["date"] == latest}
        ranked = sorted(mv.items(), key=lambda kv: kv[1]["r1"])
        return latest, [(label_of(s), s, v) for s, v in ranked[-5:][::-1]], [(label_of(s), s, v) for s, v in ranked[:5]]

    in_date, in_up, in_dn = movers(members, lambda s: members[s][:32])
    us_date, us_up, us_dn = movers(US_MEGA, lambda s: f"{US_NAMES[s]} ({s})")

    news = {lbl: rss(q, reg) for lbl, q, reg in NEWS_QUERIES}
    mover_news = {}
    for lbl, s, v in in_up[:2] + in_dn[:2] + us_up[:2] + us_dn[:2]:
        if abs(v["r1"]) >= 0.02:
            nm = US_NAMES.get(s) or members.get(s, lbl)
            mover_news[(lbl, s, v["r1"])] = mover_headlines(nm, "US" if s in US_NAMES else "IN")

    ctx = [x for x in (history_context("Nifty 50", bt.load_full("^NSEI").Close.dropna(), m["^NSEI"]["r1"]) if "^NSEI" in m else None,
                       history_context("S&P 500", bt.load_full("^GSPC").Close.dropna(), m["^GSPC"]["r1"]) if "^GSPC" in m else None) if x]
    link = None
    if "^NSEI" in px and "^GSPC" in px:
        corr, last_us, band = us_to_india(bt.load_full("^NSEI").Close.dropna(), bt.load_full("^GSPC").Close.dropna())
        link = (f"US → India: since 2007 the correlation between the last US session and the next Nifty session is "
                f"{corr:.2f}. After a US day like the latest ({last_us:+.1%}, ±0.5%), Nifty's next session averaged "
                f"{band.mean():+.2%} (up {(band > 0).mean():.0%} of {len(band)} times).")

    br = breadth(px, members)
    unusual = [f"{names[s]} {fmt(v)}" for s, v in m.items() if abs(v["z"]) >= 2.5]
    unusual += [f"{lbl} {v['r1']:+.1%}" for lbl, s, v in in_up + in_dn + us_up + us_dn if abs(v["z"]) >= 3]

    md = [f"# Market journal {today}", "",
          f"India data to {in_date}; US data to {us_date}"
          + (" (US market still open: US numbers are intraday)" if us_open() else " (New York close)")
          + ". Descriptive only: no forecasts, no advice.", ""]
    if unusual:
        md += ["**Unusual moves (beyond 2.5× their normal daily range):** " + "; ".join(unusual), ""]
    world = []
    for reg, ss in REGION_INDEX.items():
        vals = [m[x]["r1"] for x in ss if x in m]
        if vals:
            world.append(f"{reg} {np.mean(vals):+.1%}")
    below = [names[x] for x in TREND_WATCH if x in px and len(px[x]) > 200 and px[x].iloc[-1] < px[x].rolling(200).mean().iloc[-1]]
    big = (f"**Big picture:** {len(below)} of {sum(1 for x in TREND_WATCH if x in px)} major markets are below their "
           f"200-day average ({', '.join(below) if below else 'none'}).")
    md[3:3] = ["", "**World today (average of main indices):** " + " | ".join(world), "", big]
    for group in GROUPS:
        rows = [(names[s], v) for s, n, g, k in WATCH if g == group and s in m for v in [m[s]]]
        md += [f"## {group}", "", "| Market | Close date | Move | |", "|---|---|---|---|",
               *[f"| {n} | {v['date']} | {fmt(v)} |{flag(v)} |" for n, v in rows], ""]
    md += ["## Biggest movers", "", f"**India (Nifty 100, {in_date})** up: " + ", ".join(f"{l} {v['r1']:+.1%}" for l, _, v in in_up),
           "", "down: " + ", ".join(f"{l} {v['r1']:+.1%}" for l, _, v in in_dn), "",
           f"**US mega caps ({us_date})** up: " + ", ".join(f"{l} {v['r1']:+.1%}" for l, _, v in us_up), "",
           "down: " + ", ".join(f"{l} {v['r1']:+.1%}" for l, _, v in us_dn), ""]
    md += ["## Market breadth", ""]
    if br:
        md.append(f"- India (Nifty 100): {br['up']:.0%} of stocks rose today; {br['a200']:.0%} are above their 200-day "
                  f"average; {br['hi']} at a 1-year high, {br['lo']} at a 1-year low.")
    if "RSP" in m and "^GSPC" in m:
        gap = m["RSP"]["r5"] - m["^GSPC"]["r5"]
        md.append(f"- US: over 5 days the equal-weight S&P 500 did {m['RSP']['r5']:+.1%} vs the normal (size-weighted) "
                  f"{m['^GSPC']['r5']:+.1%}: " + ("they moved together." if abs(gap) < 0.003 else
                   "the average stock beat the giants." if gap > 0 else "the giants led the average stock."))
    md += ["", "## Trend status (what our trend strategies see)", ""]
    for s in TREND_WATCH:
        if s in px and len(px[s]) > 252:
            md.append(f"- {names[s]}: {trend_status(px[s])}")
    md += ["", "## Historical context (descriptive, not a forecast)", "", *[f"- {c}" for c in ctx]]
    if link:
        md.append(f"- {link}")
    md += ["", "## Headlines (title and source only; follow the link for the story)", ""]
    for lbl, items in news.items():
        md.append(f"**{lbl}**")
        md += [f"- [{i['title']}]({i['link']}) ({i['source']})" for i in items] or ["- no headlines found"]
        md.append("")
    if mover_news:
        md.append("**Big movers in the news**")
        for (lbl, s, r1), items in mover_news.items():
            md += [f"- {lbl} ({r1:+.1%}): [{i['title']}]({i['link']}) ({i['source']})" for i in items] or [f"- {lbl} ({r1:+.1%}): no recent headline"]
        md.append("")

    facts = "\n".join(md)
    why = explain(facts) if use_ai else None
    if why:
        i = md.index("## Biggest movers")
        md[i:i] = ["## Why it likely moved (written by Claude from the headlines below; causes are likely, not proven)", "", why, ""]

    OUTDIR.mkdir(parents=True, exist_ok=True)
    out = OUTDIR / f"{today}.md"
    out.write_text("\n".join(md) + "\n")
    log_rows = [{"date": str(v["date"]), "symbol": s, "name": names[s], "group": g, "close": round(v["close"], 4),
                 "r1": round(v["r1"], 5), "r5": round(v["r5"], 5), "z": round(v["z"], 2)}
                for s, n, g, k in WATCH if s in m for v in [m[s]]]
    log_rows += [{"date": str(v["date"]), "symbol": s, "name": l, "group": "mover", "close": round(v["close"], 4),
                  "r1": round(v["r1"], 5), "r5": round(v["r5"], 5), "z": round(v["z"], 2)} for l, s, v in in_up + in_dn + us_up + us_dn]
    added = append_log(log_rows)

    def g(s):
        return f"{names[s]} {fmt(m[s])}" if s in m else ""
    tg = [f"Market journal {today}",
          "India: " + ", ".join(x for x in (g("^NSEI"), g("^NSEBANK"), g("^INDIAVIX")) if x),
          "US: " + ", ".join(x for x in (g("^GSPC"), g("^IXIC"), g("^VIX")) if x),
          "World: " + " | ".join(world), big.replace("**", ""),
          "Rates & FX: " + ", ".join(x for x in (g("^TNX"), g("DX-Y.NYB"), g("INR=X")) if x),
          "Commodities & crypto: " + ", ".join(x for x in (g("GC=F"), g("BZ=F"), g("HG=F"), g("BTC-USD")) if x),
          (f"India breadth: {br['up']:.0%} of Nifty 100 rose, {br['a200']:.0%} above 200-day" if br else ""),
          "India top: " + ", ".join(f"{l} {v['r1']:+.1%}" for l, _, v in in_up[:3]) + " | bottom: " + ", ".join(f"{l} {v['r1']:+.1%}" for l, _, v in in_dn[:3]),
          "US top: " + ", ".join(f"{l} {v['r1']:+.1%}" for l, _, v in us_up[:3]) + " | bottom: " + ", ".join(f"{l} {v['r1']:+.1%}" for l, _, v in us_dn[:3])]
    if unusual:
        tg.append("Unusual: " + "; ".join(unusual[:4]))
    if why:
        tg += ["", why]
    elif news.get("India IPOs"):
        tg.append("IPO headlines: " + " | ".join(i["title"] for i in news["India IPOs"][:2]))
    tg = [t for t in tg if t]
    tg.append(f"Full journal: https://github.com/Coderlakshaya/trading-agent/blob/main/journal/market/{today}.md")
    print(f"journal: {out.relative_to(ROOT)}; {added} rows added to {LOG.relative_to(ROOT)}")
    return "\n".join(tg)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--no-ai", action="store_true")
    print(build(use_ai=not ap.parse_args().no_ai))
