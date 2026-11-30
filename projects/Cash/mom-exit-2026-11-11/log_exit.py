"""Stage the closing records of Mom's exit. argv[1] = live Cash dir (read only), argv[2] = worktree Cash dir (written).
Company notes and Mom.md / Idi.md are read from the LIVE copy so the daily refresh's price fields are kept."""
import re, sys
from pathlib import Path

LIVE, WT = Path(sys.argv[1]), Path(sys.argv[2])

USD_CONV, ILS_CONV = 9870.00, 31794.33
RATE = ILS_CONV / USD_CONV
UV = 0.95947
MOM_USD = 9868.74
MOM_UNITS = 10285.65
IDI_UNITS = 18026.23
TRACK_FEE = round(89 * 19 / 30, 2)          # +ONE, 2026-11-12 to 11-30
SENT = 30000.00
mom_gross = round(MOM_USD * RATE, 2)
mom_net = round(mom_gross - TRACK_FEE, 2)
remaining = round(mom_net - SENT, 2)
idi_usd = round(USD_CONV - MOM_USD, 2)
idi_ils = round(ILS_CONV - mom_gross, 2)
idi_units_red = round(idi_usd / UV, 2)
idi_units = round(IDI_UNITS - idi_units_red, 2)
cash_after = round(165.24 + 9813.49 - USD_CONV, 2)
life = round(mom_net + 8000 - 40000, 2)


def rw(src, dst, fn):
    with open(src, encoding="utf-8", newline="") as f:
        t = f.read()
    t2 = fn(t)
    assert t2 != t, f"no change in {src}"
    dst.parent.mkdir(parents=True, exist_ok=True)
    with open(dst, "w", encoding="utf-8", newline="") as f:
        f.write(t2)


# 1. share counts
NEW = {"NVDA": 7, "GOOGL": 5, "SPCX": 6, "AVGO": 2, "TSM": 2, "AMZN": 3, "MSFT": 3, "AAPL": 1, "TSLA": 1, "AMD": 1}
for t, n in NEW.items():
    rw(LIVE / "companies" / f"{t}.md", WT / "companies" / f"{t}.md",
       lambda s, n=n: re.sub(r"(?m)^shares: .*?(\r?)$", lambda m: f"shares: {n}{m.group(1)}", s, count=1))

# 2. withdraw rows
(WT / "transactions" / "2026-11-17 withdraw mom.md").write_text(f"""---
date: 2026-11-17
type: withdraw
ticker: ""
owner: "mom"
nis_out: {mom_net}
usd_in: {MOM_USD}
fee_nis: {TRACK_FEE}
fee_usd: 0
shares: 0
price_usd: {UV}
limit_usd: 0
fx_rate: {RATE:.4f}
note: "Mom's full exit. Her slice of the one conversion of $9,870 → ₪31,794.33 on 2026-11-17 (rate 3.2213, app conversion screen, no fee on the +ONE track) = $9,868.74 = ₪{mom_gross:,.2f}. fee_nis = the +ONE track fee for 2026-11-12 to 11-30 (₪89 × 19/30), taken for her exit and charged to her payout in place of $24 per sell. price_usd = one unit's value at the fills of 2026-11-12 = pool $27,164.30 ($9,813.49 fills + $17,185.57 remaining positions at 20:28 + $165.24 cash) ÷ 28,311.88 units = 0.95947. Paid in two transfers: ₪30,000 (date not recorded, between 11-17 and 11-30) and ₪{remaining:,.2f} to close. Third-party broker costs and any tax withheld on the ten sells stay with the pool (Idi)."
created: 2026-11-30
author: jep
tags:
  - cash-tx
---

# 2026-11-17 - withdraw ₪{mom_net:,.2f} (Mom, full exit)

Units redeemed = $9,868.74 / 0.95947 = 10,285.65, all of her units, so her stake goes 36.33% → 0 and the pool is Idi's alone. ₪{mom_gross:,.2f} converted for her, minus the ₪{TRACK_FEE} track fee = ₪{mom_net:,.2f}. Lifetime: ₪40,000 in, ₪8,000 + ₪{mom_net:,.2f} out, result ₪{life:,.2f} ({life/400:.2f}%).
""", encoding="utf-8")

(WT / "transactions" / "2026-11-17 withdraw idi.md").write_text(f"""---
date: 2026-11-17
type: withdraw
ticker: ""
owner: "idi"
nis_out: {idi_ils}
usd_in: {idi_usd}
fee_nis: 0
fee_usd: 0
shares: 0
price_usd: {UV}
limit_usd: 0
fx_rate: {RATE:.4f}
note: "Rounding row. The conversion was typed as $9,870, $1.26 above Mom's $9,868.74; that $1.26 = ₪{idi_ils} stays in Idi's shekel account, outside the pool. price_usd = the same 0.95947 as Mom's row."
created: 2026-11-30
author: jep
tags:
  - cash-tx
---

# 2026-11-17 - withdraw ₪{idi_ils} (Idi, rounding)

Units redeemed = $1.26 / 0.95947 = {idi_units_red}, so his units go 18,026.23 → {idi_units:,.2f}. Dollar cash after the conversion: $165.24 + $9,813.49 - $9,870 = ${cash_after}, before third-party costs or tax on the ten sells (app balance not yet read).
""", encoding="utf-8")

# 3. owners
CALL = (f"\n> [!info] 2026-11-17: full exit. Ten sells on 2026-11-12 ($9,813.49, bank fee $0 on the +ONE track), her 10,285.65 units "
        f"redeemed at 0.95947 = $9,868.74, converted at 3.2213 = ₪{mom_gross:,.2f}, minus the ₪{TRACK_FEE} track fee = ₪{mom_net:,.2f} "
        f"(₪30,000 sent, ₪{remaining:,.2f} to close). `total_usd` = 0 units; the pool is Idi's alone. Lifetime: ₪40,000 in, "
        f"₪{8000 + mom_net:,.2f} out, ₪{life:,.2f}. Records: `transactions/2026-11-17 withdraw mom.md`, `mom-exit-2026-11-11/`.\n")


def mom(s):
    s = re.sub(r"(?m)^total_usd: .*?(\r?)$", lambda m: f"total_usd: 0{m.group(1)}", s, count=1)
    return s.replace("\n## Her dollars", CALL + "\n## Her dollars", 1)


rw(LIVE / "Mom.md", WT / "Mom.md", mom)
rw(LIVE / "Idi.md", WT / "Idi.md",
   lambda s: re.sub(r"(?m)^total_usd: .*?(\r?)$", lambda m: f"total_usd: {idi_units}{m.group(1)}", s, count=1))

print(f"rate {RATE:.6f}; Mom gross ILS {mom_gross}; track fee {TRACK_FEE}; Mom net {mom_net}; sent {SENT}; REMAINING {remaining}")
print(f"Idi rounding: ${idi_usd} = ILS {idi_ils}; units {idi_units_red} -> {idi_units}; pool cash after ${cash_after}")
print(f"Mom lifetime ILS {life} ({life/400:.2f}%)")
