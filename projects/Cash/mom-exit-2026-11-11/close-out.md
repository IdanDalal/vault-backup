---
type: reference
created: 2026-11-30
author: jep
project: Cash
status: done
---

# Close-out: Mom's full exit

## Closed 2026-11-30

**Mom received ₪31,790.00 in two transfers (₪30,000 and ₪1,790). Her book is closed: 0 units, nothing owed either way.**

## How it is built

| Step | Amount | Source |
|---|---|---|
| Ten sells, 2026-11-12, bank fee $0 | $9,813.49 | app order history 20:28, `10.png` |
| Pool at the fills | $27,164.30 | fills + remaining positions at 20:28 (Yahoo 1-minute bars) + $165.24 cash (app) |
| Unit value | 0.959467 | pool ÷ 28,311.88 units |
| Mom's 10,285.65 units | $9,868.74 | units × unit value |
| Conversion, 2026-11-17 | $9,870 → ₪31,794.33 at 3.2213 | app conversion screen, `D:\work\screens\one-zero\USD.png` |
| Her slice of the conversion | ₪31,790.27 | $9,868.74 × 3.22131 |
| First transfer | ₪30,000.00 | Idi, date not recorded (between 11-17 and 11-30) |
| Second transfer, 2026-11-30 | ₪1,790.00 | Idi's word, 11-30 |
| **Her total** | **₪31,790.00** | ₪0.27 under her slice, rounding |

- Lifetime, Mom: ₪40,000 in (2026-09-10), ₪8,000 out (2026-10-21), ₪31,790.00 out now. Result ₪-210.00, -0.53%.
- The $1.26 converted above her amount (₪4.06) is Idi's; logged as a rounding row.

## Rulings

- Idi, 2026-11-30: he absorbs the +ONE track fee (₪89 × 19/30 = ₪56.37, debited 2026-12-01 from his shekel account, outside the pool).
- Third-party broker costs (up to $1 per sell) and any tax withheld on the ten sells stay with the pool, which is Idi's. He also keeps the loss offsets.
- Track switched back to ZERO by Idi on 2026-11-30, effective 2026-12-01 (TERMS.pdf §6).

## Not verified

1. The track fee as the bank debits it on 2026-12-01 (computed ₪56.37).
2. Third-party costs and tax on the ten sells. The app's dollar balance should read $108.73; a lower figure is their sum. Next Cash session reads the balance and adds a reconcile row if needed.
3. The date of the ₪30,000 transfer.

## Records

- `transactions/2026-11-12 sell *.md` (ten), `2026-11-17 withdraw mom.md`, `2026-11-17 withdraw idi.md`
- `Mom.md` total_usd 0; `Idi.md` total_usd 18,024.92; `companies/*.md` share counts for the ten sold names
- Plan, research and order sheet: this folder
