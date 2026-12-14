"""Paper-trading engine for the strategies that passed testing (rules in docs/rounds/). No real orders.

U1  multi-asset trend: SPY/EFA/IEF/VNQ/DBC 20% each, held only above its 10-month SMA, else T-bills.
    Signal at month-end close, fill at the next open.
U4  RSI(2) dip-buying on SPY: buy next open if close > SMA200 and RSI(2) < 10; sell next open after close > SMA5.
C1  Bitcoin trend: hold BTC while its daily close > 50-day SMA, else T-bills. Runs on BTC's 7-day calendar,
    switches at the signal day's close (as in the backtest), cost 0.15%/side. Indian crypto tax is NOT modelled.
G2  Indian investor mix: 80% Nifty 50 + 20% gold in INR (GLD x USD/INR), rebalanced back to 80/20 on the first
    Indian trading day of each year, 0.10% on the amount traded. Rs 1,00,000 notional, on the Nifty calendar.
    Uses the Nifty price index (dividends of about 1.3%/yr are not added; the backtest added them).
D2  Permanent Portfolio (Round 7): 25% each in SPY, TLT, GLD and T-bills, rebalanced back to 25x4 at the close of the
    first US trading day of each year (the backtest used the December close), 0.05% on the amount traded. $100,000.
P1  India Permanent Portfolio (Round 8, WATCH LIST, not a pass): 25% each in Nifty 50 (price index), LTGILTBEES
    (Nippon long-term gilt ETF), GOLDBEES (Nippon gold ETF) and cash at 5.5%/yr, rebalanced to 25x4 on the first
    Indian trading day of each year, 0.10% on the amount traded. Rs 1,00,000. Benchmark: 60% Nifty / 40% LTGILTBEES.
    Paper-traded to collect the new data that the watch list needs; judged again after 2027.

Every position is a "lot": when it closes, its profit or loss is BOOKED with the entry and exit reasons, the worst
and best move while held (MAE/MFE), and an automatic review against the backtest (review.py).
Bars are processed one by one from the last processed date, so missed days are caught up correctly.
Costs 0.05%/side for US ETFs; idle cash earns the 13-week T-bill (^IRX).
"""
import json
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
LEDGER = ROOT / "journal" / "paper_ledger.json"
ASSETS5 = ["SPY", "EFA", "IEF", "VNQ", "DBC"]
COST = 0.0005
COST_C1 = 0.0015
CAPITAL = 100_000.0       # notional paper capital per strategy (USD)
NAMES = {"U1": "multi-asset trend", "U4": "RSI(2) SPY dips", "C1": "Bitcoin trend", "G2": "Nifty 80 + gold 20 (INR)",
         "D2": "Permanent Portfolio 25x4", "P1": "India Permanent Portfolio (watch)"}
COST_IN = 0.0010
CAPITAL_INR = 100_000.0   # G2 notional capital (rupees)
REVIEW = True             # switched off while building the backtest reference


def download(start="2004-01-01") -> dict:
    import yfinance as yf
    out = {}
    led = load() or {}
    extra = set()
    for a in led.get("AUTO", {}).values():
        if a.get("kind") == "portfolio":
            import portfolios
            extra |= set(portfolios.universe(a["template"]))
            if portfolios.PORTFOLIOS[a["template"]]["universe"] == "PIT_NIFTY100":
                al = portfolios.pit_members()[1]
                extra = {f"{al.get(x, x)}.NS" if x in al else x for x in extra}
        else:
            extra |= {a["symbol"]} | ({a["alt"]} if a.get("alt") else set())
    extra = sorted(extra)
    for s in dict.fromkeys(ASSETS5 + ["^IRX", "BTC-USD", "INR=X", "^NSEI", "GLD", "TLT", "GOLDBEES.NS", "LTGILTBEES.NS"] + extra):
        df = yf.download(s, start=start, auto_adjust=True, progress=False, multi_level_index=False)
        out[s] = df[["Open", "High", "Low", "Close"]].dropna()
    return out


def rsi2(close: pd.Series) -> pd.Series:
    d = close.diff()
    up = d.clip(lower=0).ewm(alpha=0.5, adjust=False).mean()
    dn = (-d.clip(upper=0)).ewm(alpha=0.5, adjust=False).mean()
    return 100 - 100 / (1 + up / dn)


# ---------- signals (computed at a bar's close) -------------------------------------------
def u1_target(data, t):
    """Weights and reasons from closes up to and including bar t (t = month-end bar)."""
    w, why = {}, {}
    for a in ASSETS5:
        s = data[a].Close.loc[:t]
        m = s.groupby(s.index.to_period("M")).last()
        sma = m.iloc[-10:].mean() if len(m) >= 10 else float("nan")
        on = len(m) >= 10 and m.iloc[-1] > sma
        w[a] = 0.2 if on else 0.0
        why[a] = f"{a} month-end {m.iloc[-1]:.2f} {'above' if on else 'below'} its 10-month avg {sma:.2f}"
    return w, why


def u4_target(ind, t, holding: bool):
    c, s200, s5, r = ind.loc[t, ["Close", "sma200", "sma5", "rsi"]]
    if not holding and c > s200 and r < 10:
        return {"SPY": 1.0}, {"SPY": f"RSI(2) {r:.1f} < 10 while SPY {c:.2f} is above its 200-day avg {s200:.2f}"}
    if holding and c > s5:
        return {}, {"SPY": f"SPY {c:.2f} closed above its 5-day avg {s5:.2f}"}
    return None, {}


# ---------- ledger -----------------------------------------------------------------------
def new_book():
    return {"cash": CAPITAL, "units": {}, "pending": None, "pending_why": {}, "trades": [], "equity": [],
            "lots": {}, "closed": [], "paused": False, "interest": 0.0}


def _ensure(b):
    for k, v in new_book().items():
        if k not in b:
            b[k] = type(v)() if isinstance(v, (dict, list)) else v


def load():
    if LEDGER.exists():
        return json.loads(LEDGER.read_text())
    return None


def save(led):
    LEDGER.parent.mkdir(exist_ok=True)
    LEDGER.write_text(json.dumps(led, indent=1, default=str))


def _book_close(book, name, lot, t, exit_px, pnl, base, exit_reason) -> str:
    rec = {"strategy": name, "asset": lot["asset"], "entry_date": lot["entry_date"], "exit_date": str(t.date()),
           "days": (t - pd.Timestamp(lot["entry_date"])).days,
           "entry_px": round(lot["entry_px"], 4), "exit_px": round(float(exit_px), 4),
           "pnl": round(pnl, 2), "ret": round(pnl / base, 5),
           "mae": round(lot["mae"], 5), "mfe": round(lot["mfe"], 5),
           "slippage": round(lot["entry_px"] / lot["signal_px"] - 1, 5) if lot.get("signal_px") else 0.0,
           "entry_reason": lot.get("entry_reason", ""), "exit_reason": exit_reason}
    msg = ""
    if REVIEW:
        import review
        rec["review"] = review.review_trade(rec)
        msg = review.format_booking(rec)
    book["closed"].append(rec)
    return msg


def _fill(book, target, why, opens, sig, t, events, name):
    total = book["cash"] + sum(u * opens[a] for a, u in book["units"].items())
    if book["paused"]:      # paused: exits and reductions still happen, no NEW positions
        target = {a: w for a, w in target.items() if a in book["units"] or w == 0}
    new_units = {a: total * w / opens[a] for a, w in target.items() if w > 0}
    total_cost = 0.0
    for a in sorted(set(new_units) | set(book["units"])):
        old, new, px = book["units"].get(a, 0.0), new_units.get(a, 0.0), opens[a]
        val = abs(new - old) * px
        cost = val * COST
        total_cost += cost
        if old == 0:
            book["lots"][a] = {"asset": a, "entry_date": str(t.date()), "entry_px": px, "signal_px": sig[a],
                               "cash_out": new * px + cost, "cash_in": 0.0, "mae": 0.0, "mfe": 0.0,
                               "entry_reason": why.get(a, "")}
            events.append(f"[PAPER {name}] BUY {a} at {px:.2f} ({t.date()} open). Why: {why.get(a, '')}")
        elif new == 0:
            lot = book["lots"].pop(a)
            lot["cash_in"] += old * px - cost
            msg = _book_close(book, name, lot, t, px, lot["cash_in"] - lot["cash_out"], lot["cash_out"],
                              why.get(a, ""))
            if msg:
                events.append(msg)
        else:               # rebalance of an open position
            lot = book["lots"][a]
            if new > old:
                lot["cash_out"] += val + cost
            else:
                lot["cash_in"] += val - cost
    book["cash"] = total - sum(u * opens[a] for a, u in new_units.items()) - total_cost
    book["units"] = new_units
    if total_cost > 0:
        book["trades"].append({"date": str(t.date()), "target": target, "cost": round(total_cost, 2)})


def update(data=None, start: str | None = None) -> list:
    """Process all new bars. start: begin a fresh ledger at this date (default: last bar)."""
    data = data or download()
    spy = data["SPY"]
    cal = spy.index
    rf = (data["^IRX"].Close / 100 / 252).clip(lower=0)
    ind = spy.assign(sma200=spy.Close.rolling(200).mean(), sma5=spy.Close.rolling(5).mean(), rsi=rsi2(spy.Close))
    led = load()
    events = []
    if led is None:
        t0 = pd.Timestamp(start) if start else cal[-1]
        t0 = cal[cal >= t0][0]
        led = {"start": str(t0.date()), "last": str(t0.date()), "U1": new_book(), "U4": new_book(),
               "bench_spy_units": CAPITAL / spy.Close[t0]}
        led["U1"]["pending"], led["U1"]["pending_why"] = u1_target(data, t0)
        events.append(f"Paper trading started {t0.date()} with ${CAPITAL:,.0f} per strategy.")
    for name in ("U1", "U4"):
        _ensure(led[name])
    if led["U1"]["pending"] is not None and not led["U1"]["pending_why"]:   # migrate an old pending order
        led["U1"]["pending"], led["U1"]["pending_why"] = u1_target(data, pd.Timestamp(led["last"]))
    last = pd.Timestamp(led["last"])
    for t in cal[cal > last]:
        prev = cal[cal.get_loc(t) - 1]
        opens = {a: data[a].Open.asof(t) for a in ASSETS5}
        closes = {a: data[a].Close.asof(t) for a in ASSETS5}
        sig = {a: data[a].Close.asof(prev) for a in ASSETS5}
        u1 = led["U1"]
        if prev.to_period("M") != t.to_period("M") and u1["pending"] is None:
            w, why = u1_target(data, prev)
            u1["pending"], u1["pending_why"] = w, why          # also rebalances held assets back to 20%
            held = sorted(a for a, x in w.items() if x > 0)
            if set(held) != set(u1["units"]):
                events.append(f"[PAPER U1] month-end {prev.date()}: switch to {', '.join(held) or 'T-bills only'}"
                              f"{' (PAUSED: no new buys)' if u1['paused'] else ''}.")
        for name in ("U1", "U4"):
            b = led[name]
            interest = b["cash"] * float(rf.asof(prev))
            b["cash"] += interest
            b["interest"] += interest
            if b["pending"] is not None:
                _fill(b, b["pending"], b.get("pending_why", {}), opens, sig, t, events, name)
                b["pending"], b["pending_why"] = None, {}
            for a, lot in b["lots"].items():
                r = closes[a] / lot["entry_px"] - 1
                lot["mae"], lot["mfe"] = min(lot["mae"], r), max(lot["mfe"], r)
            eq = b["cash"] + sum(u * closes[a] for a, u in b["units"].items())
            b["equity"].append([str(t.date()), round(eq, 2)])
        if t == cal[-1] and (t + pd.offsets.BDay(1)).to_period("M") != t.to_period("M"):
            w, _ = u1_target(data, t)
            events.append(f"[PAPER U1] heads-up: {t.date()} looks like month-end; next open will hold "
                          f"{', '.join(a for a, x in w.items() if x > 0) or 'T-bills only'}.")
        b4 = led["U4"]
        tgt4, why4 = u4_target(ind, t, bool(b4["units"]))
        if tgt4 is not None:
            b4["pending"], b4["pending_why"] = tgt4, why4
            if tgt4 and b4["paused"]:
                events.append(f"[PAPER U4] {t.date()}: buy signal skipped (U4 is PAUSED).")
            else:
                events.append(f"[PAPER U4] {t.date()} close: {'BUY' if tgt4 else 'SELL'} SPY at next open. "
                              f"Why: {why4['SPY']}")
        led["last"] = str(t.date())
    update_c1(led, data, events, start)
    update_g2(led, data, events, start)
    update_d2(led, data, events, start)
    update_p1(led, data, events, start)
    update_auto(led, data, events)
    save(led)
    return events


# ---------- C1 bitcoin (own 7-day calendar) ----------------------------------------------
def new_c1(btc_close, t0):
    return {"start": str(t0.date()), "last": str(t0.date()), "value": CAPITAL, "in_btc": False, "lot": None,
            "trades": [], "closed": [], "equity": [], "paused": False, "interest": 0.0,
            "bench_btc_units": CAPITAL / btc_close[t0]}


def _c1_buy(b, btc, sma, t, events):
    entry_value = b["value"]
    b["value"] *= 1 - COST_C1
    b["in_btc"] = True
    why = f"BTC {btc[t]:,.0f} closed above its 50-day avg {sma[t]:,.0f}"
    b["lot"] = {"asset": "BTC", "entry_date": str(t.date()), "entry_px": float(btc[t]), "signal_px": float(btc[t]),
                "entry_value": entry_value, "mae": 0.0, "mfe": 0.0, "entry_reason": why}
    b["trades"].append({"date": str(t.date()), "action": "BUY", "price": round(float(btc[t]), 2)})
    events.append(f"[PAPER C1] BUY BTC at {btc[t]:,.0f} ({t.date()} close). Why: {why}")


def update_c1(led, data, events, start=None):
    btc = data["BTC-USD"].Close
    sma = btc.rolling(50).mean()
    rf = (data["^IRX"].Close / 100 / 365).clip(lower=0).reindex(btc.index).ffill().bfill()
    if "C1" not in led:
        t0 = btc.index[btc.index >= pd.Timestamp(start)][0] if start else btc.index[-1]
        led["C1"] = new_c1(btc, t0)
        events.append(f"[PAPER C1] Bitcoin trend started {t0.date()} (BTC {btc[t0]:,.0f}, 50d avg {sma[t0]:,.0f}).")
        if btc[t0] > sma[t0]:
            _c1_buy(led["C1"], btc, sma, t0, events)
    b = led["C1"]
    for k, v in (("lot", None), ("closed", []), ("paused", False), ("interest", 0.0)):
        b.setdefault(k, v)
    if b["in_btc"] and b["lot"] is None:        # migrate an old ledger
        b["lot"] = {"asset": "BTC", "entry_date": b["last"], "entry_px": float(btc[pd.Timestamp(b["last"])]),
                    "signal_px": None, "entry_value": b["value"], "mae": 0.0, "mfe": 0.0, "entry_reason": "migrated"}
    prev_t = pd.Timestamp(b["last"])
    for t in btc.index[btc.index > prev_t]:
        if b["in_btc"]:
            b["value"] *= btc[t] / btc[prev_t]
            r = btc[t] / b["lot"]["entry_px"] - 1
            b["lot"]["mae"], b["lot"]["mfe"] = min(b["lot"]["mae"], r), max(b["lot"]["mfe"], r)
        else:
            i = b["value"] * float(rf[t])
            b["value"] += i
            b["interest"] += i
        want = bool(btc[t] > sma[t])
        if want and not b["in_btc"]:
            if b["paused"]:
                if not b.get("_skip_noted"):
                    events.append(f"[PAPER C1] {t.date()}: buy signal skipped (C1 is PAUSED).")
                    b["_skip_noted"] = True
            else:
                _c1_buy(b, btc, sma, t, events)
        elif not want and b["in_btc"]:
            b["value"] *= 1 - COST_C1
            b["in_btc"] = False
            lot, b["lot"] = b["lot"], None
            b["trades"].append({"date": str(t.date()), "action": "SELL", "price": round(float(btc[t]), 2)})
            msg = _book_close(b, "C1", lot, t, btc[t], b["value"] - lot["entry_value"], lot["entry_value"],
                              f"BTC {btc[t]:,.0f} closed below its 50-day avg {sma[t]:,.0f}")
            if msg:
                events.append(msg)
        if not want:
            b.pop("_skip_noted", None)
        b["equity"].append([str(t.date()), round(b["value"], 2)])
        b["last"] = str(t.date())
        prev_t = t


# ---------- reporting --------------------------------------------------------------------
# ---------- G2 Nifty 80 / gold 20 in INR (Indian calendar, annual rebalance) ---------------
def g2_prices(data):
    nifty = data["^NSEI"].Close
    gold = (data["GLD"].Close * data["INR=X"].Close.reindex(data["GLD"].index).ffill()).reindex(nifty.index).ffill()
    return nifty, gold


def update_g2(led, data, events, start=None):
    if "^NSEI" not in data or "GLD" not in data:
        return
    nifty, gold = g2_prices(data)
    if "G2" not in led:
        t0 = nifty.index[nifty.index >= pd.Timestamp(start)][0] if start else nifty.index[-1]
        cash = CAPITAL_INR * (1 - COST_IN)
        led["G2"] = {"start": str(t0.date()), "last": str(t0.date()), "paused": False,
                     "units": {"NIFTY": 0.8 * cash / nifty[t0], "GOLD": 0.2 * cash / gold[t0]},
                     "equity": [[str(t0.date()), round(cash, 2)]], "rebalances": [], "closed": [],
                     "bench_nifty_units": CAPITAL_INR / nifty[t0]}
        events.append(f"[PAPER G2] Started {t0.date()}: Rs 80,000 in Nifty 50 ({nifty[t0]:,.0f}) and Rs 20,000 in gold "
                      f"(GLD in INR {gold[t0]:,.0f}). Rebalances back to 80/20 each January.")
    b = led["G2"]
    prev = pd.Timestamp(b["last"])
    for t in nifty.index[nifty.index > prev]:
        u = b["units"]
        vn, vg = u["NIFTY"] * nifty[t], u["GOLD"] * gold[t]
        tot = vn + vg
        if t.year != prev.year and not b.get("paused"):      # first Indian trading day of a new year
            traded = abs(vn - 0.8 * tot) + abs(vg - 0.2 * tot)
            tot -= traded * COST_IN
            u["NIFTY"], u["GOLD"] = 0.8 * tot / nifty[t], 0.2 * tot / gold[t]
            b["rebalances"].append({"date": str(t.date()), "nifty_w_before": round(vn / (vn + vg), 4),
                                    "traded_inr": round(traded, 2)})
            events.append(f"[PAPER G2] {t.date()}: yearly rebalance. Nifty had drifted to {vn / (vn + vg):.0%}; "
                          f"moved Rs {traded / 2:,.0f} to get back to 80/20.")
        b["equity"].append([str(t.date()), round(tot, 2)])
        b["last"] = str(t.date())
        prev = t


# ---------- D2 Permanent Portfolio (US calendar, annual rebalance) ------------------------
D2_ASSETS = ("SPY", "TLT", "GLD")


def update_d2(led, data, events, start=None):
    if any(a not in data for a in D2_ASSETS):
        return
    px = pd.DataFrame({a: data[a].Close for a in D2_ASSETS}).dropna()
    rf = (data["^IRX"].Close / 100 / 252).clip(lower=0).reindex(px.index).ffill().bfill()
    if "D2" not in led:
        t0 = px.index[px.index >= pd.Timestamp(start)][0] if start else px.index[-1]
        inv = CAPITAL * 0.75 * (1 - COST)
        led["D2"] = {"start": str(t0.date()), "last": str(t0.date()), "paused": False,
                     "units": {a: inv / 3 / px.loc[t0, a] for a in D2_ASSETS}, "cash": CAPITAL * 0.25,
                     "equity": [[str(t0.date()), round(inv + CAPITAL * 0.25, 2)]], "rebalances": [], "closed": [],
                     "bench_6040": {"SPY": 0.6 * CAPITAL / px.loc[t0, "SPY"], "TLT": 0.4 * CAPITAL / px.loc[t0, "TLT"]}}
        events.append(f"[PAPER D2] Started {t0.date()}: $25,000 each in SPY ({px.loc[t0, 'SPY']:.2f}), TLT ({px.loc[t0, 'TLT']:.2f}), "
                      f"GLD ({px.loc[t0, 'GLD']:.2f}) and T-bills. Rebalances back to 25% each every January.")
    b = led["D2"]
    prev = pd.Timestamp(b["last"])
    for t in px.index[px.index > prev]:
        b["cash"] *= 1 + float(rf[t])
        vals = {a: b["units"][a] * px.loc[t, a] for a in D2_ASSETS}
        tot = sum(vals.values()) + b["cash"]
        if t.year != prev.year and not b.get("paused"):        # first US trading day of a new year
            traded = sum(abs(v - tot / 4) for v in vals.values())
            tot -= traded * COST
            b["units"] = {a: tot / 4 / px.loc[t, a] for a in D2_ASSETS}
            b["cash"] = tot / 4
            b["rebalances"].append({"date": str(t.date()), "weights_before": {a: round(v / (tot + traded * COST), 4) for a, v in vals.items()},
                                    "traded_usd": round(traded, 2)})
            events.append(f"[PAPER D2] {t.date()}: yearly rebalance back to 25% each; traded ${traded / 2:,.0f}.")
        b["equity"].append([str(t.date()), round(tot, 2)])
        b["last"] = str(t.date())
        prev = t


# ---------- P1 India Permanent Portfolio (watch list; Nifty calendar, annual rebalance) ----
P1_ASSETS = ("NIFTY", "GSEC", "GOLD")
CASH_IN = 0.055


BAD_PRINT = {"GSEC": 0.05, "GOLD": 0.25}   # a daily move beyond this vs the last good price is a bad print


def clean_prints(c: pd.Series, limit: float) -> pd.Series:
    """Yahoo's Indian ETF prices contain bad prints (a GOLDBEES split shown as -99% for two days, LTGILTBEES
    +19% then -16%). A price more than `limit` away from the 5-day centred median is an isolated spike: it is
    replaced by the previous price. Level shifts that persist (a stale price catching up) are kept."""
    c = c.dropna()
    med = c.rolling(5, center=True, min_periods=1).median()
    return c.where((c / med - 1).abs() <= limit).ffill().bfill()


def p1_prices(data):
    px = pd.DataFrame({"NIFTY": data["^NSEI"].Close,
                       "GSEC": clean_prints(data["LTGILTBEES.NS"].Close, BAD_PRINT["GSEC"]),
                       "GOLD": clean_prints(data["GOLDBEES.NS"].Close, BAD_PRINT["GOLD"])})
    return px[px.index >= px.dropna().index[0]].ffill().dropna()


def update_p1(led, data, events, start=None):
    if any(s not in data for s in ("^NSEI", "LTGILTBEES.NS", "GOLDBEES.NS")):
        return
    px = p1_prices(data)
    if "P1" not in led:
        t0 = px.index[px.index >= pd.Timestamp(start)][0] if start else px.index[-1]
        inv = CAPITAL_INR * 0.75 * (1 - COST_IN)
        led["P1"] = {"start": str(t0.date()), "last": str(t0.date()), "paused": False,
                     "units": {a: inv / 3 / px.loc[t0, a] for a in P1_ASSETS}, "cash": CAPITAL_INR * 0.25,
                     "equity": [[str(t0.date()), round(inv + CAPITAL_INR * 0.25, 2)]], "rebalances": [], "closed": [],
                     "bench_6040": {"NIFTY": 0.6 * CAPITAL_INR / px.loc[t0, "NIFTY"], "GSEC": 0.4 * CAPITAL_INR / px.loc[t0, "GSEC"]}}
        events.append(f"[PAPER P1] Started {t0.date()} (watch list): Rs 25,000 each in Nifty 50 ({px.loc[t0, 'NIFTY']:,.0f}), "
                      f"LTGILTBEES ({px.loc[t0, 'GSEC']:.2f}), GOLDBEES ({px.loc[t0, 'GOLD']:.2f}) and cash at 5.5%. "
                      f"Rebalances back to 25% each every January.")
    b = led["P1"]
    prev = pd.Timestamp(b["last"])
    for t in px.index[px.index > prev]:
        b["cash"] *= (1 + CASH_IN) ** ((t - prev).days / 365)
        vals = {a: b["units"][a] * px.loc[t, a] for a in P1_ASSETS}
        tot = sum(vals.values()) + b["cash"]
        if t.year != prev.year and not b.get("paused"):        # first Indian trading day of a new year
            traded = sum(abs(v - tot / 4) for v in vals.values())
            before = {a: round(v / tot, 4) for a, v in vals.items()}
            tot -= traded * COST_IN
            b["units"] = {a: tot / 4 / px.loc[t, a] for a in P1_ASSETS}
            b["cash"] = tot / 4
            b["rebalances"].append({"date": str(t.date()), "weights_before": before, "traded_inr": round(traded, 2)})
            events.append(f"[PAPER P1] {t.date()}: yearly rebalance back to 25% each; moved Rs {traded / 2:,.0f}.")
        b["equity"].append([str(t.date()), round(tot, 2)])
        b["last"] = str(t.date())
        prev = t


# ---------- AUTO: strategies promoted by the automated research (docs/rounds/auto-research.md) ----
AUTO_COST = {"india": 0.0010, "crypto": 0.0015}


def add_auto(sid, template, symbol, label, asset_class, bt_dd, alt=None, kind="single"):
    """Called by backtest/auto_research.py for a PASS. It starts trading at the next daily update."""
    led = load()
    if not led:
        return
    auto = led.setdefault("AUTO", {})
    if sid not in auto:
        auto[sid] = {"template": template, "symbol": symbol, "label": label, "cls": asset_class, "bt_dd": bt_dd,
                     "alt": alt, "kind": kind, "weights": {}, "bench_weights": {}, "bench_value": None,
                     "start": None, "last": None, "paused": False, "pos": 0.0, "value": None, "equity": [],
                     "closed": [], "lot": None, "bench_units": None}
        save(led)


def update_auto(led, data, events):
    import signals
    for sid, b in led.get("AUTO", {}).items():
        if b.get("kind") == "portfolio":
            update_auto_portfolio(sid, b, data, events)
            continue
        sym = b["symbol"]
        if sym not in data or data[sym].empty:
            continue
        c = data[sym].Close.dropna()
        cap = CAPITAL_INR if b["cls"] == "india" else CAPITAL
        cost = AUTO_COST.get(b["cls"], COST)
        per = 365 if b["cls"] == "crypto" else 252
        if b["cls"] == "india":
            rf = pd.Series(0.055 / per, index=c.index)
        else:
            rf = (data["^IRX"].Close / 100 / per).clip(lower=0).reindex(c.index).ffill().bfill()
        sig = signals.TEMPLATES[b["template"]][0](c)
        if b["start"] is None:                       # start at the latest close; first position from the next day
            t0 = c.index[-1]
            b.update(start=str(t0.date()), last=str(t0.date()), value=cap, bench_units=cap / float(c.iloc[-1]),
                     equity=[[str(t0.date()), cap]])
            want = float(sig.iloc[-1]) if sig.iloc[-1] == sig.iloc[-1] else 0.0
            if want and not b["paused"]:
                b["pos"], b["value"] = 1.0, cap * (1 - cost)
                b["lot"] = {"entry_date": str(t0.date()), "entry_value": cap}
            events.append(f"[PAPER {sid}] Started (automated research pass): {b['template']} on {b['label']}, "
                          f"{'holding' if b['pos'] else 'in ' + (b.get('alt') or 'cash')} from {t0.date()}.")
            continue
        prev = pd.Timestamp(b["last"])
        for t in c.index[c.index > prev]:
            r = float(c[t] / c[c.index < t].iloc[-1] - 1)
            if b["pos"]:
                out_r = r
            elif b.get("alt") and b["alt"] in data:
                a_ = data[b["alt"]].Close
                out_r = float(a_[a_.index <= t].iloc[-1] / a_[a_.index < t].iloc[-1] - 1)
            else:
                out_r = float(rf[t])
            b["value"] *= 1 + out_r
            want = float(sig[t]) if sig[t] == sig[t] else b["pos"]
            if b["paused"] and not b["pos"]:
                want = 0.0                            # paused: exits only
            if want != b["pos"]:
                b["value"] *= 1 - cost * (2 if b.get("alt") else 1)
                if want:
                    b["lot"] = {"entry_date": str(t.date()), "entry_value": b["value"]}
                    events.append(f"[PAPER {sid}] {t.date()}: BUY {b['label']} at the close ({b['template']} signal).")
                else:
                    lot = b["lot"] or {"entry_date": b["start"], "entry_value": cap}
                    ret = b["value"] / lot["entry_value"] - 1
                    b["closed"].append({"strategy": sid, "asset": sym, "entry_date": lot["entry_date"],
                                        "exit_date": str(t.date()), "ret": round(ret, 5),
                                        "pnl": round(b["value"] - lot["entry_value"], 2), "review": ""})
                    b["lot"] = None
                    events.append(f"[PAPER {sid}] {t.date()}: SELL {b['label']} at the close, trade {ret:+.2%}.")
                b["pos"] = want
            b["equity"].append([str(t.date()), round(b["value"], 2)])
            b["last"] = str(t.date())


def update_auto_portfolio(sid, b, data, events):
    """Monthly-rebalanced portfolio promoted from queue 2 (agent/portfolios.py); benchmark = equal weight of all eligible."""
    import portfolios
    name = b["template"]
    p = portfolios.PORTFOLIOS[name]
    if p["universe"] == "PIT_NIFTY100":
        members, alias = portfolios.pit_members()
        cols = {s: data[f"{alias.get(s, s)}.NS"].Close for s in members if f"{alias.get(s, s)}.NS" in data}
    else:
        cols = {s: data[s].Close for s in p["universe"] if s in data}
    closes = pd.DataFrame(cols).sort_index()
    if closes.empty:
        return
    cap = CAPITAL_INR if b["cls"] == "india" else CAPITAL
    cost = AUTO_COST.get(b["cls"], COST)
    ends = portfolios.month_ends(closes.index)
    if b["start"] is None:
        t0 = closes.index[-1]
        b.update(start=str(t0.date()), last=str(t0.date()), value=cap, bench_value=cap, equity=[[str(t0.date()), cap, cap]])
        ws, wb = portfolios.pick(name, closes, t0)
        b["weights"], b["bench_weights"] = ws or {}, wb or {}
        b["value"] *= 1 - cost
        events.append(f"[PAPER {sid}] Started (automated research pass): {p['label']}, holding {', '.join(sorted(ws or {}))}.")
        return
    rets = closes.pct_change()
    for t in closes.index[closes.index > pd.Timestamp(b["last"])]:
        r = rets.loc[t].fillna(0.0)
        for key, vkey in (("weights", "value"), ("bench_weights", "bench_value")):
            w = b[key]
            g = sum(wt * float(r.get(s, 0.0)) for s, wt in w.items())
            b[vkey] *= 1 + g
            b[key] = {s: wt * (1 + float(r.get(s, 0.0))) / (1 + g) for s, wt in w.items()} if w else {}
        if t in ends and not b.get("paused"):
            ws, wb = portfolios.pick(name, closes, t)
            if ws:
                turn = sum(abs(ws.get(s, 0) - b["weights"].get(s, 0)) for s in set(ws) | set(b["weights"]))
                b["value"] *= 1 - turn * cost
                if set(ws) != set(b["weights"]):
                    events.append(f"[PAPER {sid}] {t.date()}: monthly rebalance -> {', '.join(sorted(ws))}.")
                b["weights"], b["bench_weights"] = ws, wb
        b["equity"].append([str(t.date()), round(b["value"], 2), round(b["bench_value"], 2)])
        b["last"] = str(t.date())


def set_paused(name: str, paused: bool) -> str:
    led = load()
    name = name.upper()
    book = (led or {}).get(name) or (led or {}).get("AUTO", {}).get(name)
    if not led or not isinstance(book, dict):
        return f"Unknown strategy '{name}'. Use U1, U4, C1, G2, D2, P1 or an automated id like A012."
    book["paused"] = paused
    save(led)
    return (f"{name} PAUSED: it will still exit open positions but take no new trades. /resume {name} to undo."
            if paused else f"{name} resumed: it will take new signals again.")


def open_positions(led, data):
    """name -> list of (asset, unrealized P&L $, cost basis $)."""
    out = {}
    for name in ("U1", "U4"):
        b = led[name]
        out[name] = [(a, b["units"][a] * float(data[a].Close.iloc[-1]) - lot["cash_out"] + lot["cash_in"],
                      lot["cash_out"]) for a, lot in b.get("lots", {}).items()]
    c = led.get("C1")
    out["C1"] = [("BTC", c["value"] - c["lot"]["entry_value"], c["lot"]["entry_value"])] if c and c.get("lot") else []
    return out


def equity(led, name):
    b = led[name]
    return b["equity"][-1][1] if b["equity"] else CAPITAL


def status(data) -> str:
    led = load()
    if not led:
        return "Paper trading not started. Run: ./run.sh paper"
    opens = open_positions(led, data)
    usdinr = float(data["INR=X"].Close.iloc[-1])
    lines = [f"Paper trading since {led['start']}, ${CAPITAL:,.0f} per strategy (USD/INR {usdinr:.2f}):"]
    for name in ("U1", "U4", "C1"):
        if name not in led:
            continue
        b, eq = led[name], equity(led, name)
        cl = b.get("closed", [])
        realized = sum(c["pnl"] for c in cl)
        wins = sum(c["pnl"] > 0 for c in cl)
        pos = ", ".join(f"{a} ${u:+,.0f}" for a, u, _ in opens.get(name, [])) or "T-bills"
        lines.append(f"{name} {NAMES[name]}{' [PAUSED]' if b.get('paused') else ''}: ${eq:,.0f} "
                     f"({eq / CAPITAL - 1:+.1%}, ₹{(eq - CAPITAL) * usdinr:+,.0f}) | booked {len(cl)} trades, "
                     f"P&L ${realized:+,.0f}, wins {wins}/{len(cl)} | open: {pos}"
                     + (" | order pending" if b.get("pending") is not None else ""))
    bench = led["bench_spy_units"] * float(data["SPY"].Close.iloc[-1])
    lines.append(f"SPY buy&hold: ${bench:,.0f} ({bench / CAPITAL - 1:+.1%})")
    if "G2" in led:
        g = led["G2"]
        eq = g["equity"][-1][1]
        nifty, gold = g2_prices(data)
        w = g["units"]["NIFTY"] * float(nifty.iloc[-1]) / eq
        bn = g["bench_nifty_units"] * float(nifty.iloc[-1])
        lines.append(f"G2 {NAMES['G2']} (since {g['start']}): Rs {eq:,.0f} ({eq / CAPITAL_INR - 1:+.1%}) | "
                     f"now {w:.0%} Nifty / {1 - w:.0%} gold | rebalances {len(g['rebalances'])} | "
                     f"Nifty buy&hold Rs {bn:,.0f} ({bn / CAPITAL_INR - 1:+.1%})")
    if "D2" in led:
        d = led["D2"]
        eq = d["equity"][-1][1]
        b64 = d["bench_6040"]["SPY"] * float(data["SPY"].Close.iloc[-1]) + d["bench_6040"]["TLT"] * float(data["TLT"].Close.iloc[-1])
        lines.append(f"D2 {NAMES['D2']}{' [PAUSED]' if d.get('paused') else ''} (since {d['start']}): ${eq:,.0f} ({eq / CAPITAL - 1:+.1%}) | "
                     f"rebalances {len(d['rebalances'])} | 60/40 benchmark ${b64:,.0f} ({b64 / CAPITAL - 1:+.1%})")
    for sid, b in led.get("AUTO", {}).items():
        if b.get("value") is None:
            lines.append(f"{sid} {b['template']} {b['label']} (automated pass): starts at the next update")
            continue
        cur, cap = ("Rs ", CAPITAL_INR) if b["cls"] == "india" else ("$", CAPITAL)
        lines.append(f"{sid} {b['template']} on {b['label']} (auto{', PAUSED' if b.get('paused') else ''}, since {b['start']}): "
                     f"{cur}{b['value']:,.0f} ({b['value'] / cap - 1:+.1%}) | "
                     f"{('holds ' + ', '.join(sorted(b['weights']))) if b.get('kind') == 'portfolio' else ('holding' if b['pos'] else (b.get('alt') or 'cash'))} | "
                     f"booked {len(b['closed'])} trades")
    if "P1" in led:
        d = led["P1"]
        eq = d["equity"][-1][1]
        px = p1_prices(data)
        b64 = d["bench_6040"]["NIFTY"] * float(px.NIFTY.iloc[-1]) + d["bench_6040"]["GSEC"] * float(px.GSEC.iloc[-1])
        lines.append(f"P1 {NAMES['P1']}{' [PAUSED]' if d.get('paused') else ''} (since {d['start']}): Rs {eq:,.0f} ({eq / CAPITAL_INR - 1:+.1%}) | "
                     f"rebalances {len(d['rebalances'])} | India 60/40 Rs {b64:,.0f} ({b64 / CAPITAL_INR - 1:+.1%})")
    if "C1" in led:
        bb = led["C1"]["bench_btc_units"] * float(data["BTC-USD"].Close.iloc[-1])
        lines.append(f"BTC buy&hold (since {led['C1']['start']}): ${bb:,.0f} ({bb / CAPITAL - 1:+.1%})")
    lines.append("/trades = trade book with reviews, /report = health check vs backtest.")
    return "\n".join(lines)


def trades_text(n: int = 10) -> str:
    led = load()
    if not led:
        return "Paper trading not started."
    allc = sorted((c for k in ("U1", "U4", "C1") if k in led for c in led[k].get("closed", [])),
                  key=lambda c: c["exit_date"])[-n:]
    if not allc:
        return ("No closed trades yet. Each trade is booked when it exits, with its profit or loss, "
                "why it entered and exited, and a review against the backtest.")
    out = [f"Last {len(allc)} booked trades (newest first):"]
    for c in reversed(allc):
        out.append(f"{c['exit_date']} {c['strategy']} {c['asset']}: {'PROFIT' if c['pnl'] > 0 else 'LOSS'} "
                   f"{c['ret']:+.2%} (${c['pnl']:+,.0f}), held {c['days']}d. Review: {c.get('review', '-')}")
    return "\n".join(out)
