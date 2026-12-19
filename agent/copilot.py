"""Trade Co-pilot: a pre-trade checklist, position sizing, a private trade journal and a review of your habits.

It never places orders and gives no advice: it shows the facts a careful trader checks before a trade, sizes the
position so that a stop-loss costs at most the risk you choose, and later shows how you actually trade.

Telegram (local assistant):
  /trade TATAMOTORS buy [capital] [risk%]   pre-trade check (default capital Rs 1,00,000, risk 1%)
  /bought TATAMOTORS 50 712.5 [stop]        log an entry in your private journal
  /sold TATAMOTORS 50 760                   log an exit (closes the oldest open entry first)
  /review                                   your record: win rate, payoff, plan discipline, mistakes

The journal is journal/my_trades.csv on this computer only. It is git-ignored and never published.
"""
import csv
import math
import sys
from datetime import date, datetime, timedelta
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "backtest"))
JOURNAL = ROOT / "journal" / "my_trades.csv"
COLS = ["id", "symbol", "side", "qty", "entry_date", "entry_px", "stop", "exit_date", "exit_px", "note"]


# ---------- data ---------------------------------------------------------------------------------------
def resolve(sym: str):
    """User text -> (yahoo symbol, is_india). Plain names are tried on NSE first."""
    import yfinance as yf
    s = sym.strip().upper()
    tries = [s] if any(ch in s for ch in ".^-=") else [f"{s}.NS", s]
    for t in tries:
        df = yf.download(t, period="max", auto_adjust=True, progress=False, multi_level_index=False)
        if len(df.dropna()) > 300:
            return t, t.endswith((".NS", ".BO")) or t.startswith("^NSE") or t.startswith("^CNX"), df.dropna()
    return None, None, None


def atr(df, n=14):
    pc = df.Close.shift(1)
    tr = pd.concat([df.High - df.Low, (df.High - pc).abs(), (df.Low - pc).abs()], axis=1).max(axis=1)
    return tr.rolling(n).mean()


def rsi2(c):
    d = c.diff()
    up = d.clip(lower=0).ewm(alpha=0.5, adjust=False).mean()
    dn = (-d.clip(upper=0)).ewm(alpha=0.5, adjust=False).mean()
    return 100 - 100 / (1 + up / dn)


def setup_history(c):
    """Forward returns after past days that looked like today (trend side, RSI(2) zone, 20-day direction)."""
    s200 = c.rolling(200).mean()
    r = rsi2(c)
    zone = pd.cut(r, [-1, 10, 90, 101], labels=["oversold", "middle", "overbought"])
    key = pd.DataFrame({"up": c > s200, "zone": zone, "r20": c / c.shift(20) > 1}).where(s200.notna())
    today = key.iloc[-1]
    same = (key.up == today.up) & (key.zone == today.zone) & (key.r20 == today.r20)
    out = {}
    for h in (5, 20, 60):
        fwd = c.shift(-h) / c - 1
        a, base = fwd[same].dropna(), fwd[s200.notna()].dropna()
        out[h] = (len(a), a.median() if len(a) else np.nan, (a > 0).mean() if len(a) else np.nan,
                  base.median(), (base > 0).mean())
    desc = (f"{'above' if today.up else 'below'} the 200-day, RSI(2) {today.zone}, "
            f"{'up' if today.r20 else 'down'} over 20 days")
    return desc, out


def earnings_date(yahoo):
    try:
        import yfinance as yf
        cal = yf.Ticker(yahoo).calendar
        d = cal.get("Earnings Date") if isinstance(cal, dict) else None
        d = d[0] if isinstance(d, (list, tuple)) and d else d
        return pd.Timestamp(d).date() if d is not None else None
    except Exception:
        return None


def news(name, india, n=3):
    try:
        import market_journal as mj
        words = mj.key_words(name)
        items = mj.rss(f'"{" ".join(words)}" shares', "IN" if india else "US", 10, when="7d")
        return [i for i in items if words and words[0] in i["title"].lower()][:n]
    except Exception:
        return []


# ---------- pre-trade check ----------------------------------------------------------------------------
def check(sym: str, side: str = "buy", capital: float = 100_000, risk: float = 0.01) -> str:
    yahoo, india, df = resolve(sym)
    if yahoo is None:
        return f"Could not find prices for '{sym}'. Use the NSE symbol (e.g. TATAMOTORS) or a Yahoo symbol."
    side = side.lower()
    c = df.Close
    px, s50, s200 = c.iloc[-1], c.rolling(50).mean().iloc[-1], c.rolling(200).mean().iloc[-1]
    a = atr(df).iloc[-1]
    r2 = rsi2(c).iloc[-1]
    vol = c.pct_change().iloc[-20:].std() * math.sqrt(252)
    vol_hist = c.pct_change().rolling(20).std().iloc[-756:].median() * math.sqrt(252)
    hi, lo = c.iloc[-252:].max(), c.iloc[-252:].min()
    idx_sym = "^NSEI" if india else "^GSPC"
    import yfinance as yf
    ix = yf.download(idx_sym, period="2y", auto_adjust=True, progress=False, multi_level_index=False).Close.dropna()
    ix_up = ix.iloc[-1] > ix.rolling(200).mean().iloc[-1]
    cur = "Rs " if india else "$"
    name = sym.upper()

    lines = [f"TRADE CHECK: {side.upper()} {name} ({yahoo}), close {cur}{px:,.2f} on {c.index[-1].date()}",
             "A checklist, not advice. You decide and you place the order.", "",
             "1. Trend",
             f"   Stock: {pct(px, s200)} vs 200-day avg, {pct(px, s50)} vs 50-day avg -> "
             f"{'UPTREND' if px > s200 and px > s50 else 'DOWNTREND' if px < s200 and px < s50 else 'MIXED'}",
             f"   Market ({'Nifty 50' if india else 'S&P 500'}): {'above' if ix_up else 'BELOW'} its 200-day avg",
             f"   1-year range: {pct(px, hi)} from the high, {pct(px, lo)} from the low",
             "2. Short-term",
             f"   RSI(2) {r2:.0f} ({'sharply oversold' if r2 < 10 else 'sharply overbought' if r2 > 90 else 'neutral'}); "
             f"5-day move {c.iloc[-1] / c.iloc[-6] - 1:+.1%}",
             f"   Volatility {vol:.0%} a year (its usual: {vol_hist:.0%}); average daily range {cur}{a:,.2f} ({a / px:.1%})"]

    crypto = yahoo.endswith("-USD")
    ed = None if crypto else earnings_date(yahoo)
    lines.append("3. Events")
    if crypto:
        lines.append("   Crypto: no results dates; it trades 24x7, and weekend moves are often thin and jumpy")
    elif ed and 0 <= (ed - date.today()).days <= 14:
        lines.append(f"   RESULTS on {ed} ({(ed - date.today()).days} days): the price can gap past any stop-loss")
    else:
        lines.append(f"   Next results date: {ed or 'not found (check the NSE corporate calendar)'}")
    for h in news(name.replace(".NS", ""), india):
        lines.append(f"   News: {h['title'][:110]} ({h['source']})")

    # sizing
    lines.append("4. Risk and size")
    if side == "buy":
        stop = px - 2 * a
        per = px - stop
        if crypto:                                       # coins can be bought in fractions
            qty = round(min(capital * risk / per, capital / px), 6) if per > 0 else 0
        else:
            qty = int(capital * risk // per) if per > 0 else 0
            qty = min(qty, int(capital // px))
        lines += [f"   A stop 2x the daily range below: {cur}{stop:,.2f} ({-per / px:.1%})",
                  f"   Size so that hitting the stop loses at most {risk:.0%} of {cur}{capital:,.0f}: "
                  f"{qty:g} {'coins' if crypto else 'shares'} = {cur}{qty * px:,.0f} ({qty * px / capital:.0%} of capital); "
                  f"loss at the stop {cur}{qty * per:,.0f}",
                  f"   Log it after buying: /bought {name} {qty:g} {px:.2f} {stop:.2f}"]
    else:
        lines.append(f"   Exit check: a close below {cur}{px - 2 * a:,.2f} (2x the daily range) or below the "
                     f"200-day avg {cur}{s200:,.2f} is where trend rules would already be out")

    desc, hist = setup_history(c)
    lines.append(f"5. History of days like today ({desc})")
    for h, (n, med, win, bmed, bwin) in hist.items():
        if n >= 20:
            lines.append(f"   next {h:>2} days: median {med:+.1%}, up {win:.0%} of {n} times "
                         f"(all days: median {bmed:+.1%}, up {bwin:.0%})")
        else:
            lines.append(f"   next {h:>2} days: only {n} similar days, too few to say anything")
    lines.append("   (Overlapping, descriptive history: not a forecast.)")

    warn = []
    if side == "buy":
        if px < s200:
            warn.append("Buying below the 200-day average: every trend rule we tested stays out here, because the "
                        "deepest falls happened below it. Compare with this stock's own history in step 5.")
        if not ix_up:
            warn.append("The whole market is in a downtrend: most stocks fall with it.")
        if r2 > 90:
            warn.append("Buying right after a sharp run-up (RSI(2) above 90): you are chasing.")
        if vol > 1.5 * vol_hist:
            warn.append("Volatility is far above normal: the size above is already smaller for it; expect big swings.")
        if ed and 0 <= (ed - date.today()).days <= 14:
            warn.append("Results are due soon: decide whether you want to hold through them.")
        if per / px > 0.10:
            warn.append("The sensible stop is more than 10% away: this stock moves a lot for a short-term trade.")
    lines.append("6. Warnings")
    lines += [f"   ! {w}" for w in warn] or ["   none from this checklist"]
    lines.append("Before you place it: write down the stop and the reason. A trade without a stop is a hope.")
    return "\n".join(lines)


def pct(a, b):
    return f"{a / b - 1:+.1%}"


# ---------- private journal ----------------------------------------------------------------------------
def _rows():
    return list(csv.DictReader(open(JOURNAL))) if JOURNAL.exists() else []


def _write(rows):
    JOURNAL.parent.mkdir(exist_ok=True)
    with open(JOURNAL, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=COLS)
        w.writeheader()
        w.writerows(rows)


def bought(arg: str) -> str:
    p = arg.split()
    if len(p) < 3:
        return "Usage: /bought SYMBOL QTY PRICE [STOP]"
    rows = _rows()
    rows.append({"id": len(rows) + 1, "symbol": p[0].upper(), "side": "long", "qty": float(p[1]),
                 "entry_date": str(date.today()), "entry_px": float(p[2]), "stop": float(p[3]) if len(p) > 3 else "",
                 "exit_date": "", "exit_px": "", "note": ""})
    _write(rows)
    risk = (f"; planned loss at the stop {float(p[1]) * (float(p[2]) - float(p[3])):,.0f}" if len(p) > 3 else
            ". No stop given: add one next time (/bought SYMBOL QTY PRICE STOP)")
    return f"Logged #{len(rows)}: long {p[1]} {p[0].upper()} at {p[2]}{risk}."


def sold(arg: str) -> str:
    p = arg.split()
    if len(p) < 3:
        return "Usage: /sold SYMBOL QTY PRICE"
    sym, qty, px = p[0].upper(), float(p[1]), float(p[2])
    rows = _rows()
    open_ = [r for r in rows if r["symbol"] == sym and not r["exit_date"]]
    if not open_:
        return f"No open entry for {sym} in your journal."
    out = []
    for r in open_:
        if qty <= 0:
            break
        q = min(qty, float(r["qty"]))
        if q < float(r["qty"]):                         # partial exit: split the entry
            rest = dict(r, id=len(rows) + 1, qty=float(r["qty"]) - q)
            rows.append(rest)
            r["qty"] = q
        r["exit_date"], r["exit_px"] = str(date.today()), px
        pnl = q * (px - float(r["entry_px"]))
        out.append(f"#{r['id']}: {q:g} at {r['entry_px']} -> {px} = {pnl:+,.0f} ({px / float(r['entry_px']) - 1:+.1%})")
        qty -= q
    _write(rows)
    return "Closed " + "; ".join(out)


def review() -> str:
    rows = [r for r in _rows() if r["exit_date"]]
    if not rows:
        return "No closed trades in your journal yet. Log them with /bought and /sold."
    t = pd.DataFrame(rows)
    for k in ("qty", "entry_px", "exit_px"):
        t[k] = t[k].astype(float)
    t["stop"] = pd.to_numeric(t["stop"], errors="coerce")
    t["pnl"] = t.qty * (t.exit_px - t.entry_px)
    t["ret"] = t.exit_px / t.entry_px - 1
    t["days"] = (pd.to_datetime(t.exit_date) - pd.to_datetime(t.entry_date)).dt.days
    t["R"] = (t.exit_px - t.entry_px) / (t.entry_px - t.stop)
    win, loss = t[t.pnl > 0], t[t.pnl <= 0]
    pf = win.pnl.sum() / -loss.pnl.sum() if len(loss) and loss.pnl.sum() < 0 else float("inf")
    lines = [f"YOUR TRADING RECORD: {len(t)} closed trades, total {t.pnl.sum():+,.0f}",
             f"Win rate {len(win) / len(t):.0%}; average win {win.ret.mean() if len(win) else 0:+.1%}, "
             f"average loss {loss.ret.mean() if len(loss) else 0:+.1%}; profit factor {pf:.2f} (above 1 = making money)",
             f"Average holding: winners {win.days.mean() if len(win) else 0:.0f} days, losers "
             f"{loss.days.mean() if len(loss) else 0:.0f} days"]
    habits = []
    nostop = t.stop.isna().sum()
    if nostop:
        habits.append(f"{nostop} of {len(t)} trades had no stop-loss written down.")
    broke = t[(t.R < -1.2)]
    if len(broke):
        habits.append(f"{len(broke)} trades lost more than the planned stop (worst {broke.R.min():.1f}x the planned "
                      f"risk): the stop was moved or ignored. These cost {broke.pnl.sum():+,.0f}.")
    if len(win) and len(loss) and loss.days.mean() > 1.5 * win.days.mean():
        habits.append("You hold losers much longer than winners: the classic 'hope' pattern. Cut losers at the stop.")
    if len(win) and len(loss) and win.ret.mean() < -loss.ret.mean() and len(win) / len(t) < 0.6:
        habits.append("Average win is smaller than average loss with a win rate under 60%: this loses over time.")
    lines.append("Habits:")
    lines += [f"  - {h}" for h in habits] or ["  - nothing alarming yet; keep logging every trade"]
    best, worst = t.loc[t.pnl.idxmax()], t.loc[t.pnl.idxmin()]
    lines.append(f"Best: {best.symbol} {best.pnl:+,.0f}; worst: {worst.symbol} {worst.pnl:+,.0f}")
    return "\n".join(lines)


if __name__ == "__main__":
    a = sys.argv[1:]
    if a and a[0] == "review":
        print(review())
    elif a:
        print(check(a[0], *(a[1:2] or ["buy"]), *[float(x) for x in a[2:3]], *[float(x) / 100 for x in a[3:4]]))
    else:
        print(__doc__)
