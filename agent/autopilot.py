"""Investor autopilot: goal-based SIP planning and tax-loss/gain harvesting for Indian mutual funds.

Arithmetic and rule checks only: no fund picks, no forecasts, no orders. Tax rules change; check the current
rules (or a tax adviser) before acting. Rules used here (from the Finance Act 2024, equity-oriented funds):
long-term after 12 months, LTCG above Rs 1,25,000 a financial year taxed at 12.5%, STCG at 20%.

Telegram (local assistant):
  /goal 5000000 15 [already_saved]   monthly SIP needed for a goal, at several return assumptions
  /harvest                           LTCG you can book tax-free this year, from the lots in portfolio.json

For /harvest, give each equity fund in portfolio.json its purchase lots, for example:
  "lots": [{"date": "2023-04-05", "units": 120.5, "cost": 10000}]
and optionally "ltcg_booked_this_fy": 0 at the top level.
"""
from datetime import date

LTCG_FREE = 125_000
LTCG_RATE = 0.125
RATES = (0.08, 0.10, 0.12)        # assumptions, not forecasts
INFLATION = 0.06


def sip_needed(target, years, have=0.0, rate=0.10, step_up=0.0):
    """Monthly SIP (first year's amount) that reaches `target` after `years`, growing `have` too."""
    n = int(round(years * 12))
    m = (1 + rate) ** (1 / 12) - 1
    fv_have = have * (1 + m) ** n
    # future value of 1 rupee a month, stepped up once a year
    fv_unit = sum((1 + step_up) ** (k // 12) * (1 + m) ** (n - k) for k in range(n))
    return max(0.0, (target - fv_have) / fv_unit)


def goal_text(arg: str) -> str:
    p = arg.replace(",", "").split()
    try:
        target, years = float(p[0]), float(p[1])
        have = float(p[2]) if len(p) > 2 else 0.0
    except (IndexError, ValueError):
        return "Usage: /goal TARGET YEARS [ALREADY_SAVED]   e.g. /goal 5000000 15 200000"
    real = target / (1 + INFLATION) ** years
    lines = [f"GOAL: Rs {target:,.0f} in {years:g} years" + (f", starting from Rs {have:,.0f}" if have else ""),
             f"(At {INFLATION:.0%} inflation that is worth about Rs {real:,.0f} in today's money.)",
             "Monthly SIP needed, by assumed yearly return (assumptions, not forecasts):",
             f"{'return':>8} {'flat SIP':>12} {'with 10%/yr step-up':>22}"]
    for r in RATES:
        lines.append(f"{r:>8.0%} {sip_needed(target, years, have, r):>12,.0f} "
                     f"{sip_needed(target, years, have, r, 0.10):>22,.0f}")
    lines += ["Plan with the lowest return you could live with. Equity can lose 30-50% in a crash: money needed "
              "within ~5 years belongs mostly in debt/liquid funds, not equity.",
              "Arithmetic only, not advice."]
    return "\n".join(lines)


def harvest_text(cfg: dict, navs: dict) -> str:
    today = date.today()
    fy_end = date(today.year if today.month < 4 else today.year + 1, 3, 31)
    booked = float(cfg.get("ltcg_booked_this_fy", 0))
    room = max(0.0, LTCG_FREE - booked)
    cands = []
    for f in cfg.get("funds", []):
        if f.get("tax", "equity") != "equity":
            continue
        nav = navs.get(str(f.get("code")), {}).get("nav") if isinstance(navs.get(str(f.get("code"))), dict) \
            else navs.get(str(f.get("code")))
        if not nav:
            continue
        for lot in f.get("lots", []):
            d = date.fromisoformat(lot["date"])
            if (today - d).days <= 365:
                continue
            gain = lot["units"] * float(nav) - lot["cost"]
            if gain > 0:
                cands.append((gain / lot["cost"], f["label"], lot, gain, lot["units"] * float(nav)))
    if not cands:
        return ("No long-term equity lots with a gain found. Add purchase lots to portfolio.json "
                "(see agent/autopilot.py) to use /harvest.")
    cands.sort(key=lambda x: -x[0])          # biggest gain per rupee sold first: least selling for the same harvest
    lines = [f"TAX HARVEST (financial year ends {fy_end}): Rs {room:,.0f} of long-term gains can still be booked tax-free "
             f"this year (Rs {LTCG_FREE:,.0f} limit, Rs {booked:,.0f} already booked).", "Sell and buy back the same fund:"]
    left, saved = room, 0.0
    for _, label, lot, gain, value in cands:
        if left <= 0:
            break
        part = min(1.0, left / gain)
        lines.append(f"  {label}: lot of {lot['date']}, sell {part * lot['units']:.3f} units (~Rs {part * value:,.0f}), "
                     f"gain booked Rs {part * gain:,.0f}")
        left -= part * gain
        saved += part * gain * LTCG_RATE
    lines += [f"This resets the cost of those units higher, saving about Rs {saved:,.0f} of future tax at {LTCG_RATE:.1%}.",
              "Check exit loads first, and keep the buy-back the same day so you are not out of the market. "
              "Tax rules change: confirm the current limits. Arithmetic only, not advice."]
    return "\n".join(lines)


if __name__ == "__main__":
    import sys
    print(goal_text(" ".join(sys.argv[1:]) or "5000000 15"))
