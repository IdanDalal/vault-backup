---
type: reference
created: 2026-11-30
author: jep
project: Cash
status: in-progress
---

# Close-out: Mom's full exit

## The number

**Left to transfer to Mom: ₪1,733.90.** After it her book is closed: 0 units, nothing owed either way.

## How it is built

| Step | Amount | Source |
|---|---|---|
| Ten sells, 2026-11-12, bank fee $0 | $9,813.49 | app order history 20:28, `10.png` |
| Pool at the fills | $27,164.30 | fills + remaining positions at 20:28 (Yahoo 1-minute bars) + $165.24 cash (app) |
| Unit value | 0.95947 | pool ÷ 28,311.88 units |
| Mom's 10,285.65 units | $9,868.74 | units × unit value |
| Conversion, 2026-11-17 | $9,870 → ₪31,794.33 at 3.2213 | app conversion screen, `D:\work\screens\one-zero\USD.png` |
| Her slice of the conversion | ₪31,790.27 | $9,868.74 × 3.22131 |
| +ONE track fee, 11-12 to 11-30 | -₪56.37 | ₪89 × 19/30, tariff footnote 7; charged to her payout in place of $24 per sell |
| **Her total** | **₪31,733.90** | |
| Already sent | -₪30,000.00 | Idi, date not recorded |
| **To close** | **₪1,733.90** | |

- The $1.26 converted above her amount (₪4.06) is Idi's; logged as a rounding row.
- Lifetime, Mom: ₪40,000 in (2026-09-10), ₪8,000 out (2026-10-21), ₪31,733.90 out now. Result ₪-266.10, -0.67%.

## Rules applied (jep's proposals, standing since Idi left them)

- She pays the cost taken for her exit: the track fee. In October she paid her share of the $24 sale fees the same way.
- Third-party broker costs (up to $1 per sell) and any tax withheld on the ten sells stay with the pool, which is Idi's. He also keeps the loss offsets.
- If Idi absorbs the track fee instead: ₪1,790.27 to close. If he hands her the whole conversion: ₪1,794.33.

## Not verified

1. The track fee as the bank will debit it on 2026-12-01 (computed ₪56.37).
2. Third-party costs and tax on the ten sells. The app's dollar balance should read $108.73; a lower figure is their sum.
3. The date of the ₪30,000 transfer.
4. Whether the track is already back on ZERO. A request made after 2026-11-30 takes effect 2027-01-01 and costs ₪89 for December (TERMS.pdf §6).

## Records

- `transactions/2026-11-12 sell *.md` (ten), `2026-11-17 withdraw mom.md`, `2026-11-17 withdraw idi.md`
- `Mom.md` total_usd 0; `Idi.md` total_usd 18,024.92; `companies/*.md` share counts for the ten sold names
- Plan, research and order sheet: this folder
