---
type: reference
created: 2026-11-11
author: jep
---

# Cash catch-up, 2026-11-11 (facts file for Mom's full exit)

Computed 2026-11-11 13:50 IST. Prices fetched 13:48 IST. Market opens 16:30 IST. Read-only job: no orders, no project file edited, nothing committed.

## 1. Bottom line

- Pool at the 11-10 close: **$26,526.74** = positions $26,357.28 + USD cash $169.46 (cash is ledger-derived, see section 8).
- Units: 28,311.88 (Mom 10,285.65, Idi 18,026.23). Mom's share 36.33%. Unit value **0.93695** (started 1.00000 on 2026-09-10; 0.99419 on 2026-10-20).
- Mom's stake: **$9,637.11** = ₪30,569.88 at Yahoo mid 3.1721 (2026-11-11 13:48 IST); ₪30,462.91 at the Bank of Israel rate 3.161 (2026-11-10).
- Idi's stake: $16,889.63.
- Premarket (13:48 IST, thin trading, indicative): positions $26,981.28, pool $27,150.74, unit 0.95899, Mom $9,863.81 = ₪31,288.99.
- Mom's lifetime result, before any exit cost (sale fees, conversion spread, tax), stake + withdrawn - contributed:
  - USD: 9,637.11 + 2,602.30 - 13,031.69 = **-792.28** (-6.08%). Premarket: -565.58.
  - NIS at Yahoo mid: 30,569.88 + 8,000 - 40,000 = **₪-1,430.12** (-3.58%). Counting the ₪60.01 entry conversion fee: ₪-1,490.13. Premarket: ₪-711.01.
  - The NIS loss is smaller than the USD loss because the dollar rose from 3.0694 (her conversion) to 3.1721.
- Biggest gainers, unrealized $: LLY +304.92, MSFT +205.80, AMZN +167.85.
- Biggest losers, unrealized $: NVDA -593.52, GOOGL -379.92, SKHY -366.12.
- Largest positive drift, points: ASML +1.68, LLY +1.40, SPCX +0.93. Largest negative: NVDA -1.36, GOOGL -1.33, VRT -1.27. Sum of absolute drift 14.22 points.
- October sells: **no tax line in any record.** Details in section 6.
- Transactions after 2026-10-23: **none in the files** (last git commit touching `transactions/` is `ad7e0e7`, 2026-10-23 14:00). The app was not checked.

## 2. Sources and timestamps

| Number | Source | Timestamp |
|---|---|---|
| Share counts, lots, fees, units, cash | `D:\work\vault\.claude\worktrees\cash-mom-exit-2026-11-11\projects\Cash\transactions\*.md` (31 files), `Mom.md`, `Idi.md`; share counts agree with `companies\*.md` | records through 2026-10-23 |
| Targets | `D:\work\vault\.claude\worktrees\cash-mom-exit-2026-11-11\projects\Cash\allocation.md`; agree with `pct + earmark_pct` in `companies\*.md` | locked 2026-07-24 |
| Last close, 1w, 1m, dividends | Yahoo chart endpoint `query1.finance.yahoo.com/v8/finance/chart/TICKER?range=1y&interval=1d&events=div,split` | regular close Tue 2026-11-10 16:00 ET |
| Premarket | same endpoint, `range=1d&interval=1m&includePrePost=true`, last 1-minute bar | 2026-11-11 13:48 IST (06:48 ET) |
| USD/ILS now | Yahoo `ILS=X` | 3.1721 at 2026-11-11 13:48 IST |
| USD/ILS reference | Frankfurter (ECB) 3.1663 for 2026-11-10; Bank of Israel representative rate 3.161 for 2026-11-10 (public series `RER_USD_ILS`, edge.boi.gov.il) | today's BOI rate not yet published at fetch time |
| Cross-check | positions $26,357.28 equals `Idi.md` 16,781.73 + `Mom.md` 9,575.55 written by the 07:15 scheduled refresh (`D:\work\vault\projects\Cash\dashboard\data\refresh.log`) | 2026-11-11 07:15 |

Method note: the project scripts `update_prices.py` and `fetch_market.py` were read and left unrun, because the first rewrites `companies/*.md`, `Money.md`, `Idi.md`, `Mom.md` and the second rewrites the tracked `data/market.json`. The helper `cash_fetch.py` calls the same Yahoo endpoint with a generic browser User-Agent and saves raw JSON to `fetch\`. The scheduled task already ran both scripts in the live folder at 07:15 today with exit 0.

Definitions: 1w = last close against the close 5 sessions earlier (2026-11-03). 1m = last close against the last close on or before 2026-10-10 (2026-10-09). Weight = position value / pool including cash. Drift = weight minus target, in points. Cost/sh = fill price, buy fee excluded.

## 3. Positions (USD)

| Ticker | Sh | Cost/sh $ | Close 11-10 $ | Value $ | Unrl $ | Unrl % | Wt % | Tgt % | Drift pts | 1w % | 1m % | Premkt $ | Pre vs close % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MSFT | 5 | 492.00 | 533.16 | 2,665.80 | +205.80 | +8.4 | 10.1 | 11 | -0.9 | +2.3 | -0.4 | 534.40 | +0.2 |
| GOOGL | 8 | 334.87 | 287.38 | 2,299.04 | -379.92 | -14.2 | 8.7 | 10 | -1.3 | +2.6 | -18.3 | 290.80 | +1.2 |
| AMZN | 9 | 252.22 | 270.87 | 2,437.83 | +167.85 | +7.4 | 9.2 | 9 | +0.2 | +8.1 | +3.2 | 271.27 | +0.1 |
| NVDA | 12 | 218.35 | 168.89 | 2,026.68 | -593.52 | -22.6 | 7.6 | 9 | -1.4 | -18.3 | -26.3 | 175.69 | +4.0 |
| AAPL | 5 | 320.12 | 348.51 | 1,742.55 | +141.95 | +8.9 | 6.6 | 6 | +0.6 | +5.0 | +3.5 | 346.30 | -0.6 |
| AVGO | 5 | 363.80 | 331.98 | 1,659.90 | -159.10 | -8.8 | 6.3 | 6 | +0.3 | -0.1 | -8.2 | 345.23 | +4.0 |
| META | 2 | 657.59 | 641.39 | 1,282.78 | -32.40 | -2.5 | 4.8 | 6 | -1.2 | +3.3 | -10.8 | 646.30 | +0.8 |
| SPCX | 11 | 149.88 | 143.09 | 1,573.99 | -74.69 | -4.5 | 5.9 | 5 | +0.9 | +1.3 | -12.0 | 147.80 | +3.3 |
| TSLA | 3 | 367.69 | 379.78 | 1,139.34 | +36.27 | +3.3 | 4.3 | 4 | +0.3 | -4.7 | -0.8 | 386.16 | +1.7 |
| TSM | 4 | 430.54 | 396.48 | 1,585.92 | -136.24 | -7.9 | 6.0 | 6 | -0.0 | -2.1 | -12.5 | 413.80 | +4.4 |
| ASML | 1 | 1,701.54 | 1,507.85 | 1,507.85 | -193.69 | -11.4 | 5.7 | 4 | +1.7 | -2.9 | -15.3 | 1,562.88 | +3.6 |
| SKHY | 6 | 190.68 | 129.66 | 777.96 | -366.12 | -32.0 | 2.9 | 4 | -1.1 | -14.0 | -23.3 | 140.00 | +8.0 |
| AMD | 2 | 509.25 | 515.21 | 1,030.42 | +11.92 | +1.2 | 3.9 | 3 | +0.9 | +6.5 | -15.3 | 548.10 | +6.4 |
| MU | 1 | 985.48 | 725.11 | 725.11 | -260.37 | -26.4 | 2.7 | 3 | -0.3 | -15.2 | -29.5 | 771.00 | +6.3 |
| LLY | 1 | 1,127.37 | 1,432.29 | 1,432.29 | +304.92 | +27.1 | 5.4 | 4 | +1.4 | +1.6 | +21.5 | 1,416.00 | -1.1 |
| CEG | 3 | 289.53 | 267.76 | 803.28 | -65.31 | -7.5 | 3.0 | 3 | +0.0 | +1.7 | -10.2 | 274.13 | +2.4 |
| GEV | 1 | 936.01 | 797.04 | 797.04 | -138.97 | -14.8 | 3.0 | 3 | +0.0 | -13.2 | -20.7 | 835.01 | +4.8 |
| PLTR | 4 | 167.88 | 168.82 | 675.28 | +3.76 | +0.6 | 2.5 | 2 | +0.6 | -3.8 | -19.2 | 173.25 | +2.6 |
| VRT | 1 | 250.41 | 194.22 | 194.22 | -56.19 | -22.4 | 0.7 | 2 | -1.3 | -17.7 | -20.0 | 206.97 | +6.6 |
| **Sum** | | | | **26,357.28** | **-1,584.05** | -5.7 | 99.4 | 100 | abs 14.2 | | | value 26,981.28 | +2.4 |

## 4. Positions (NIS terms, lots, fees)

Two purchase-rate columns. "FX rec." = the rate in the records: 3.0694 is the bank rate of Mom's conversion written on every 09-10 buy file; 3.0968 for GOOGL comes from `transition.md` (the 01-29 buy file has no rate). "FX BOI" = Bank of Israel representative rate on the lot date (3.023 on 09-10, 3.086 on 01-29). Value side: Yahoo mid now for the recorded pair, BOI 11-10 for the BOI pair. Which pair the bank's tax computation uses is the tax agent's question.

| Ticker | Lot date | Cost $ | Buy fee on remaining $ | FX rec. | FX BOI | Cost NIS (rec.) | Value NIS (Yahoo now) | Unrl NIS (rec.) | Cost NIS (BOI) | Value NIS (BOI 11-10) | Unrl NIS (BOI) | Sell fee if all sold $ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MSFT | 2026-09-10 | 2,460.00 | 17.14 | 3.0694 | 3.023 | 7,550.72 | 8,456.18 | +905.46 | 7,436.58 | 8,426.59 | +990.01 | 24.00 |
| GOOGL | 2026-01-29 | 2,678.96 | 0.00 | 3.0968 | 3.086 | 8,296.20 | 7,292.78 | -1,003.42 | 8,267.27 | 7,267.27 | -1,000.00 | 24.00 |
| AMZN | 2026-09-10 | 2,269.98 | 19.64 | 3.0694 | 3.023 | 6,967.48 | 7,733.04 | +765.56 | 6,862.15 | 7,705.98 | +843.83 | 24.00 |
| NVDA | 2026-09-10 | 2,620.20 | 22.15 | 3.0694 | 3.023 | 8,042.44 | 6,428.83 | -1,613.61 | 7,920.86 | 6,406.34 | -1,514.53 | 24.00 |
| AAPL | 2026-09-10 | 1,600.60 | 20.00 | 3.0694 | 3.023 | 4,912.88 | 5,527.54 | +614.66 | 4,838.61 | 5,508.20 | +669.59 | 24.00 |
| AVGO | 2026-09-10 | 1,819.00 | 24.00 | 3.0694 | 3.023 | 5,583.24 | 5,265.37 | -317.87 | 5,498.84 | 5,246.94 | -251.89 | 24.00 |
| META | 2026-09-10 | 1,315.18 | 16.00 | 3.0694 | 3.023 | 4,036.81 | 4,069.11 | +32.29 | 3,975.79 | 4,054.87 | +79.08 | 24.00 |
| SPCX | 2026-09-10 | 1,648.68 | 24.00 | 3.0694 | 3.023 | 5,060.46 | 4,992.85 | -67.60 | 4,983.96 | 4,975.38 | -8.58 | 24.00 |
| TSLA | 2026-09-10 | 1,103.07 | 24.00 | 3.0694 | 3.023 | 3,385.76 | 3,614.10 | +228.34 | 3,334.58 | 3,601.45 | +266.87 | 24.00 |
| TSM | 2026-09-10 | 1,722.16 | 24.00 | 3.0694 | 3.023 | 5,286.00 | 5,030.70 | -255.30 | 5,206.09 | 5,013.09 | -193.00 | 24.00 |
| ASML | 2026-09-10 | 1,701.54 | 24.00 | 3.0694 | 3.023 | 5,222.71 | 4,783.05 | -439.66 | 5,143.76 | 4,766.31 | -377.44 | 24.00 |
| SKHY | 2026-09-10 | 1,144.08 | 24.00 | 3.0694 | 3.023 | 3,511.64 | 2,467.77 | -1,043.87 | 3,458.55 | 2,459.13 | -999.42 | 24.00 |
| AMD | 2026-09-10 | 1,018.50 | 24.00 | 3.0694 | 3.023 | 3,126.18 | 3,268.60 | +142.41 | 3,078.93 | 3,257.16 | +178.23 | 24.00 |
| MU | 2026-09-10 | 985.48 | 24.00 | 3.0694 | 3.023 | 3,024.83 | 2,300.12 | -724.71 | 2,979.11 | 2,292.07 | -687.03 | 24.00 |
| LLY | 2026-09-10 | 1,127.37 | 24.00 | 3.0694 | 3.023 | 3,460.35 | 4,543.37 | +1,083.02 | 3,408.04 | 4,527.47 | +1,119.43 | 24.00 |
| CEG | 2026-09-10 | 868.59 | 24.00 | 3.0694 | 3.023 | 2,666.05 | 2,548.08 | -117.97 | 2,625.75 | 2,539.17 | -86.58 | 24.00 |
| GEV | 2026-09-10 | 936.01 | 24.00 | 3.0694 | 3.023 | 2,872.99 | 2,528.29 | -344.70 | 2,829.56 | 2,519.44 | -310.11 | 24.00 |
| PLTR | 2026-09-10 | 671.52 | 24.00 | 3.0694 | 3.023 | 2,061.16 | 2,142.06 | +80.89 | 2,030.00 | 2,134.56 | +104.56 | 24.00 |
| VRT | 2026-09-10 | 250.41 | 24.00 | 3.0694 | 3.023 | 768.61 | 616.09 | -152.52 | 756.99 | 613.93 | -143.06 | 24.00 |
| **Sum** | | **27,941.33** | 406.93 | | | 85,836.51 | 83,607.93 | **-2,228.60** | 84,635.42 | 83,315.35 | **-1,320.04** | 456.00 |

- One lot per ticker. GOOGL: 55 bought 2026-01-29 at $334.87 (buy fee and FX leg unknown, `fee_usd: 0` in the file), 46 sold 2026-09-10 at $329.00, 1 sold 2026-10-20, 8 left. The other 18: bought 2026-09-10, $24 buy fee each (app estimate).
- Sell fee column = larger of $24 or 0.30% of the position at the 11-10 close. No position reaches $8,000, so every sell order costs $24. Selling all 19 = $456.

## 5. Mom: contributions, withdrawals, units

| Item | NIS | USD | Rate | Record |
|---|---|---|---|---|
| In, 2026-09-10 | 40,000.00 (+60.01 fee as a separate NIS line) | 13,031.69 | 3.0694 (effective 3.0741) | `transactions\2026-09-10 fx 13032usd.md` |
| Out, 2026-10-21 | 8,000.00 | 2,602.30 | 3.0742 gross | `transactions\2026-10-21 withdraw mom.md` |
| Units redeemed 10-21 | | (2,602.30 + 127.79 fee share) / 0.99419 = 2,746.04 | | same file |
| Units now | | 10,285.65 | | `Mom.md` `total_usd` |
| Stake now, 11-10 close | 30,569.88 | 9,637.11 | 3.1721 Yahoo mid | computed |

- Idi for comparison: 18,374.63 units at pooling (55 GOOGL at $329 net of the sale fee = 18,049.60, plus $325.03 converted 09-11), 348.40 redeemed 10-21, 18,026.23 now.
- Observed bank spreads: buying dollars 09-10 at 3.0694 against BOI 3.023 (+1.5%). Selling dollars in October at 3.0742 against BOI 3.106 (10-20) / 3.091 (10-21) and Yahoo mid 3.1009 (10-20 17:08): 0.5% to 1.0% under reference, plus the ₪15.46 fee on ₪9,015.
- Pool unrealized result on what is still held: -1,584.05 USD on cost 27,941.33; NIS -2,228.60 (recorded rates) or -1,320.04 (BOI rates).

## 6. The October withdrawal: fees and tax in the records

- Six sells on 2026-10-20, 8 shares, gross $3,182.61, fee $24 each = $144, net $3,038.61. Each file's `usd_in` = gross - $24. Fee source in the notes: "app minimum", settlement 2026-10-21.
- Cash trail: $63.32 (app, before the sells) + $3,038.61 = $3,101.93; one conversion of $2,932.47 → ₪9,015 (fee ₪15.46, carried by Idi); left **$169.46**.
- Fee split: the $144 was charged to stakes pro rata to the withdrawal, Mom $127.79 (8,000/9,015), Idi $16.21. Units redeemed at 0.99419 = pool $31,223.85 / 31,406.32 units on 10-20.
- **Tax: no record of any capital-gains tax withheld.** No tax field, no tax line, no post-settlement app balance in any file. The ledger's cash math assumes zero. The only hint anywhere is the unexplained $3.13 in `transactions\2026-10-20 fee reconcile.md` ("settled fees above the estimates, a small charge or withholding"), which predates the October sells.
- Size of the question (data for the tax agent, no conclusion):

| Ticker | Sh | Sell $ | Cost $ | Gain $ before fee | Fee $ | BOI at buy | BOI 10-20 | Gain NIS before fee (BOI) |
|---|---|---|---|---|---|---|---|---|
| AAPL | 1 | 342.21 | 320.12 | +22.09 | 24.00 | 3.023 | 3.106 | +95.18 |
| AMZN | 2 | 263.55 | 252.22 | +22.66 | 24.00 | 3.023 | 3.106 | +112.25 |
| GOOGL | 1 | 343.54 | 334.87 | +8.67 | 24.00 | 3.086 | 3.106 | +33.63 |
| META | 1 | 689.90 | 657.59 | +32.31 | 24.00 | 3.023 | 3.106 | +154.93 |
| MSFT | 2 | 530.95 | 492.00 | +77.90 | 24.00 | 3.023 | 3.106 | +323.63 |
| NVDA | 1 | 217.96 | 218.35 | -0.39 | 24.00 | 3.023 | 3.106 | +16.91 |
| **Sum** | 8 | gross 3,182.61 | | **+163.24** | 144.00 | | | **+736.53** (after fees at 3.106: +289.27) |

- Earlier realized result: 46 GOOGL sold 2026-09-10 at $329.00 against $334.87 cost = -$315.02 before the $45.40 fee (`transactions\2026-09-10 sell GOOGL.md`). BOI rates 3.086 at buy, 3.023 at sale.
- Open accountant questions recorded in `transition.md`, both unanswered in the files: NIS-terms against USD-terms result; how gains and tax attribute when Mom's money sits inside Idi's account.

## 7. Dividends since pooling (none logged)

Ex-dates after 2026-09-10 from Yahoo, on shares held at the ex-date. Gross; US withholding (25% per `Money.md`, W-8BEN status unanswered) would cut this. No dividend transaction exists in the ledger.

| Ticker | Ex-date | $/share | Shares at ex-date | Gross $ |
|---|---|---|---|---|
| VRT | 2026-09-14 | 0.063 | 1 | 0.06 |
| TSM | 2026-09-16 | 1.107 | 4 | 4.43 |
| AVGO | 2026-09-21 | 0.65 | 5 | 3.25 |
| META | 2026-09-21 | 0.525 | 3 | 1.58 |
| MU | 2026-10-14 | 0.15 | 1 | 0.15 |
| ASML | 2026-10-27 | 2.096 | 1 | 2.10 |
| GEV | 2026-10-27 | 0.5 | 1 | 0.50 |
| **Sum** | | | | **12.07** |


Yahoo shows no ex-date yet in November for AAPL, MSFT, LLY, CEG (their last were August). A sale before those ex-dates forgoes the next payment.

## 8. Numbers not verified, with the reason

1. **USD cash $169.46.** Computed by the ledger on 10-23. Last app reading in the files is $63.32 before the 10-20 sells. Unlogged dividends (about $12.07 gross) and any tax or fee debits since would change it. Read the app balance.
2. **Tax withheld on the October sells.** Absent from the records; presence or absence at the bank is unknown.
3. **Buy and sell fees.** The 09-10 fees ($24 × 18, $45.40) are app estimates "pending settlement"; the 10-20 fees are the app minimum. The $3.13 reconcile row is unexplained.
4. **GOOGL lot.** Buy fee and the FX leg of 2026-01-29 unknown. The 3.0968 rate in `transition.md` has no stated source (BOI that day: 3.086).
5. **Share counts against the app.** File-derived and consistent across `transactions/` and `companies/`; the app's holdings screen was not seen today.
6. **Activity after 10-23.** None in the files. Fills typed into the Cash Console live in a browser's localStorage and would be invisible here.
7. **Unit value 0.99419 on 10-20.** Rests on positions $31,160.53 at 17:08 that day, an intraday figure that cannot be rebuilt from daily closes. The withdrawal date 10-21 is marked "assumed" in the files.
8. **Who paid the ₪60.01 conversion fee on 09-10** (Mom's shekels or Idi's). The file says only "separate ₪ line".
9. **The ₪ value of Mom's stake at exit.** Shown at Yahoo mid and BOI. The bank's rate for selling dollars today is unknown until the app quotes it.
10. **Premarket prices.** Last 1-minute bar at 13:48 IST, thin volume; the open can differ.
11. **Purchase-date FX for NIS gains.** 3.0694 is a bank conversion rate, written on the buy files; the tax-relevant rate is outside this file's scope.
12. **Dividend entitlement.** Derived from ex-dates and share counts; no payment was seen.

## 9. Files

- `C:\Users\jep\.claude\jobs\4828e83c\tmp\cash-positions.json`: `totals`, `positions` (19 objects), `dividends_ex_since_pool`.
- Helpers: `cash_fetch.py`, `cash_compute.py`, `cash_build_md.py`; raw fetches in `fetch\`.
