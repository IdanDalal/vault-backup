"""Sale scenarios for Mom's full exit. Reads cash-positions.json, prints a table per price basis.
Usage: python scenarios.py [close|premarket]
"""
import json, sys, itertools
from pathlib import Path

HERE = Path(__file__).parent
D = json.loads((HERE / "cash-positions.json").read_text(encoding="utf-8"))
T = D["totals"]
basis = sys.argv[1] if len(sys.argv) > 1 else "close"
PK = "last_close" if basis == "close" else "premarket"

RS = T["fx_boi_latest"]          # sale-date reference rate (BOI 11-10)
MID = T["fx_yahoo_now"]          # market mid for conversion estimate
FEE = 24.0
CASH = T["cash_usd_ledger"]
SHARE = T["units_mom"] / T["units_total"]
YTD_FEES_DED = -1028.0   # ILS, realized this year if fees deductible (GOOGL 09-10 loss, Oct gains)
YTD_NO_FEES = -444.0     # ILS, same without fee deduction

P = []
for p in D["positions"]:
    P.append(dict(t=p["ticker"], n=p["shares"], px=p[PK], c=p["cost_per_share"],
                  rp=p["fx_at_purchase_boi"], tgt=p["target_pct"]))
pool = sum(x["n"] * x["px"] for x in P) + CASH
stake = SHARE * pool
rem_pool = pool - stake


def taxable_ils(x, q):
    """Israeli rule as described by the CPA article: both-positive -> lower gain; both-negative -> smaller loss; mixed -> 0."""
    X = q * (x["px"] * RS - x["c"] * x["rp"])
    Y = q * (x["px"] - x["c"]) * RS
    if X > 0 and Y > 0:
        return min(X, Y)
    if X < 0 and Y < 0:
        return max(X, Y)
    return 0.0


def evaluate(sells):
    """sells: dict ticker -> qty"""
    gross = sum(sells.get(x["t"], 0) * x["px"] for x in P)
    orders = sum(1 for v in sells.values() if v > 0)
    fees = FEE * orders
    usd_pl = sum(sells.get(x["t"], 0) * (x["px"] - x["c"]) for x in P)
    tx = [taxable_ils(x, sells.get(x["t"], 0)) for x in P]
    net_tax_base = sum(tx)
    pos_only = sum(v for v in tx if v > 0)
    tax_low = 0.25 * max(0.0, net_tax_base - fees * RS + YTD_FEES_DED)
    tax_mid = 0.25 * max(0.0, net_tax_base + YTD_NO_FEES)
    tax_high = 0.25 * pos_only
    # leftover (Idi's) portfolio
    cash_left = CASH + gross - stake      # Mom takes stake (fees come out of her payout)
    rp = sum((x["n"] - sells.get(x["t"], 0)) * x["px"] for x in P) + cash_left
    drift = sum(abs(100 * (x["n"] - sells.get(x["t"], 0)) * x["px"] / rp - x["tgt"]) for x in P)
    return dict(gross=gross, orders=orders, fees=fees, usd_pl=usd_pl, base=net_tax_base,
                tax_low=tax_low, tax_mid=tax_mid, tax_high=tax_high, cash_left=cash_left,
                drift=drift, cash_pct=100 * cash_left / rp)


def dp(allowed, kmax, lo, hi, cash_w=0.5):
    """Minimise leftover drift (+0.5*idle cash %) per order count; proceeds in [lo, hi]. Knapsack over $1 buckets."""
    # state: (k, proceeds_rounded) -> (cost, sells)
    states = {(0, 0): (0.0, ())}
    for x in P:
        new = {}
        opts = range(0, x["n"] + 1) if x["t"] in allowed else [0]
        for (k, pr), (cost, sel) in states.items():
            for q in opts:
                k2 = k + (1 if q else 0)
                if k2 > kmax:
                    continue
                pr2 = pr + q * x["px"]
                if pr2 > hi:
                    continue
                d = abs(100 * (x["n"] - q) * x["px"] / rem_pool - x["tgt"])
                key = (k2, round(pr2))
                c2 = cost + d
                if key not in new or c2 < new[key][0]:
                    new[key] = (c2, sel + ((x["t"], q),) if q else sel)
        states = new
    best = {}
    for (k, pr), (cost, sel) in states.items():
        if pr < lo:
            continue
        cash_left = CASH + pr - stake
        tot = cost + cash_w * 100 * max(cash_left, 0) / rem_pool
        if k not in best or tot < best[k][0]:
            best[k] = (tot, dict(sel))
    return best


def show(name, sells):
    e = evaluate(sells)
    s = ", ".join(f"{q} {t}" for t, q in sells.items() if q)
    print(f"\n[{name}] {s}")
    print(f"  orders {e['orders']}  gross ${e['gross']:,.0f}  fees ${e['fees']:.0f}  realized USD P/L {e['usd_pl']:+,.0f}")
    print(f"  taxable base ILS {e['base']:+,.0f}  tax ILS low/mid/high {e['tax_low']:,.0f}/{e['tax_mid']:,.0f}/{e['tax_high']:,.0f}")
    print(f"  leftover: drift {e['drift']:.1f} pts, cash ${e['cash_left']:,.0f} ({e['cash_pct']:.1f}%)")
    return e


print(f"BASIS {basis}: pool ${pool:,.2f}  Mom stake ${stake:,.2f}  Idi leftover ${rem_pool:,.2f}  RS {RS}  mid {MID}")
ALL = {x["t"] for x in P}
LOSERS = {x["t"] for x in P if x["px"] < x["c"]}
WINNERS = ALL - LOSERS
lo, hi = stake - 100, stake + 400

# baseline: do-nothing drift of the current pool scaled (reference only)
cur = sum(abs(100 * x["n"] * x["px"] / pool - x["tgt"]) for x in P)
print(f"current pool drift {cur:.1f} pts; winners {sorted(WINNERS)}; losers {sorted(LOSERS)}")

res = {}
b = dp(ALL, 9, lo, hi)
for k in sorted(b):
    res[f"drift-best, {k} orders"] = show(f"drift-best, {k} orders", b[k][1])
b = dp(LOSERS, 9, lo, hi)
for k in sorted(b)[:4]:
    show(f"losers only, {k} orders", b[k][1])
b = dp(WINNERS, 9, lo - 2000, hi)
for k in sorted(b)[-1:]:
    show(f"winners only (max available), {k} orders", b[k][1])
# winners first then fill
w = {x["t"]: x["n"] for x in P if x["t"] in ("LLY", "AAPL", "MSFT", "AMZN")}
show("top earners whole: LLY AAPL MSFT AMZN (short of target)", w)

# Mom's net in ILS for a given order count
print("\nMom net ILS (stake - sell fees) * bank rate - conv fee; bank rate = mid*(1-s)")
for orders in (5, 6, 7):
    for s in (0.005, 0.0075, 0.010):
        usd = stake - FEE * orders
        ils = usd * MID * (1 - s)
        ils -= max(15.0, 0.0015 * ils)
        life = ils + T["mom_withdrawn_nis"] - T["mom_contributed_nis"]
        print(f"  orders {orders} spread {s*100:.2f}%: ${usd:,.0f} -> ILS {ils:,.0f}; lifetime {life:+,.0f} ({100*life/T['mom_contributed_nis']:+.1f}%)")
