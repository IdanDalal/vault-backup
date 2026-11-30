---
type: reference
created: 2026-11-12
author: jep
project: Cash
status: todo
---

# Order sheet: Mom's full exit, 2026-11-12

Rulings (Idi, 11-12): +ONE track if the terms hold; keep LLY; keep ASML. Quantities cut at the 11-11 close with the app's $165.24. They hold if prices move together; jep re-checks before the open on request.

## Step 0, before 16:30: track

1. App: Settings > change track > +ONE. Read the inclusion lines before confirming.
2. Go only if the screen shows: foreign securities trades free (10 a month reported), conversion 0%.
3. If either line is missing: stop, tell jep. Fallback is a shorter list on ZERO ($24 per order).
4. Cost: ₪89 × 19/30 ≈ ₪56, collected 12-01 (TERMS.pdf §3.1, §8). Assumption: it comes out of Mom's payout, since it replaces her $120 of sell fees. Idi overrules.

## Step 1, from 16:30: ten sells, this order (lines below cost first)

| # | Sell | Shares | Left | 11-11 close | About $ | Against cost |
|---|---|---|---|---|---|---|
| 1 | NVDA | 5 | 7 | 173.73 | 869 | -20% |
| 2 | GOOGL | 3 | 5 | 293.45 | 880 | -12% |
| 3 | SPCX | 5 | 6 | 139.75 | 699 | -7% |
| 4 | AVGO | 3 | 2 | 345.22 | 1,036 | -5% |
| 5 | TSM | 2 | 2 | 413.35 | 827 | -4% |
| 6 | AMZN | 6 | 3 | 266.17 | 1,597 | +6% |
| 7 | MSFT | 2 | 3 | 521.13 | 1,042 | +6% |
| 8 | AAPL | 4 | 1 | 355.63 | 1,423 | +11% |
| 9 | TSLA | 2 | 1 | 390.84 | 782 | +6% |
| 10 | AMD | 1 | 1 | 552.90 | 553 | +9% |
| | **Sum** | | | | **9,706** | realized -$114 |

- Flow per order (from October): order type > credit account USD > price + quantity > duration end of day > confirm.
- Check each confirmation: bank fee $0, third-party cost up to $1 (tariff part 11). A fee of $8 or $24 on order 1 = the track did not apply: stop, tell jep.
- Regular session only (16:30 to 23:00). Pre-market trades are excluded from the 10 free ones (tariff appendix 6, +ONE, part 4).
- Exactly 10 trades are free per calendar month. Trade 11 costs 0.1%, minimum $8. Do not split or re-place an order without telling jep.
- Terms confirmed 2026-11-12 from `RATES.pdf` (tariff in force 26.7.2026) and `ONE+.png` (app screen).
- Untouched: LLY, ASML, META, SKHY, MU, CEG, GEV, PLTR, VRT.

## Step 2, after the fills

1. Send jep the ten fills (price, quantity, fee) and the dollar balance.
2. jep computes unit value at the fills and Mom's payout in dollars: 10,285.65 units × unit value. Estimate at the 11-11 close: $9,807.
3. One conversion of that amount, dollars to shekels, once the sales settle (next business day). Fee should read 0 on +ONE.
4. Transfer the shekels to Mom. Estimate: ₪30,870 to ₪31,030 before the ₪56.
5. Settings > change track > ZERO, any day after the conversion and before 11-30. Takes effect 12-01 (TERMS.pdf §6).
6. jep writes the transaction files, sets Mom's units to zero, updates the hub card.

## Estimates and their confidence

- Tax: about ₪0 (netted over 2026, medium confidence); worst-case withholding before a refund ₪296.
- Leftover drift against the locked targets: 38 points (14 today; 34 with ASML sold).
- NVDA traded at $158.78 after hours on 11-11 (-8.6%, board report). If it opens there: list value about $75 lower, Mom's stake about $65 lower. Quantities still hold.
- Bank conversion rate: 0.5 to 1.0% under market in October. Unverified for today.
