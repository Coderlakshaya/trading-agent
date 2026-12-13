# 09 — Indian Market Reality, Regulation, Broker

Researched 2026-12-12 [search].

## Retail F&O outcomes (SEBI study, PR No. 37/2024, 23 Sep 2024)
- **93%** of individual equity F&O traders lost money between FY22 and FY24; aggregate net losses exceeded **₹1.8 lakh crore** (inclusive of transaction costs). Average loss was about ₹2 lakh, though press reports differ on whether that's per trader or per trade.
- About ₹75,000 crore of individual net losses in FY24 alone. Over 75% of loss-makers kept trading.
- An earlier SEBI study found 89% lost money in FY22.
- **Agent rule:** default to the cash/delivery segment. Treat F&O suggestions as high-risk and require explicit user opt-in.

## Retail algo framework
- SEBI circular SEBI/HO/MIRSD/MIRSD-PoD/P/CIR/2025/0000013 (4 Feb 2025), "Safer participation of retail investors in Algorithmic trading"; NSE implementation standards NSE/INVG/67858 (5 May 2025). SEBI later extended the deadlines (milestones 31 Oct and 30 Nov 2025). Secondary reports say it was mandatory for brokers from 1 Apr 2026.
- Reported (blog, **unverified**): strategies below 10 orders per second per exchange per client don't need separate registration.
- **Agent rule:** confirm current requirements with your broker before automating order placement. Human-approved, low-frequency orders are the conservative path.

## Groww Trade API
- Python SDK `growwapi`; needs an active Trading API subscription (third-party review: ₹499/month + tax).
- `place_order` for orders. Smart Orders (SDK ≥ 1.4.0, Dec 2025): **GTT** (trigger-armed single order) and **OCO** (target + stop; one fills, the other cancels; SL or SL_M legs). Smart Orders don't support COMMODITY. The docs conflict on whether CASH OCO is unsupported or MIS-only, so check before use.
- Docs: groww.in/trade-api/docs/python-sdk (orders, smart-orders, changelog).
