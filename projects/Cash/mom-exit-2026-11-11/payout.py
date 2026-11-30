"""Unit value at the fills of 2026-11-12 and Mom's payout. Remaining positions priced at the 1-minute bar at or before 18:28 UTC
(the app screenshot time, 20:28 IST). Anonymous Yahoo chart endpoint."""
import json, time, datetime, urllib.request

UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/128 Safari/537.36",
      "Accept": "application/json,text/plain,*/*"}
URL = "https://query1.finance.yahoo.com/v8/finance/chart/{s}?range=1d&interval=1m&includePrePost=false"
CUT = int(datetime.datetime(2026, 11, 12, 18, 28, tzinfo=datetime.timezone.utc).timestamp())
HELD = {"MSFT": 5, "GOOGL": 8, "AMZN": 9, "NVDA": 12, "AAPL": 5, "AVGO": 5, "META": 2, "SPCX": 11, "TSLA": 3, "TSM": 4, "ASML": 1,
        "SKHY": 6, "AMD": 2, "MU": 1, "LLY": 1, "CEG": 3, "GEV": 1, "PLTR": 4, "VRT": 1}
FILLS = {"NVDA": (5, 165.44), "GOOGL": (3, 302.00), "SPCX": (5, 142.79), "AVGO": (3, 364.22), "TSM": (2, 408.36),
         "AMZN": (6, 269.40), "MSFT": (2, 526.23), "AAPL": (4, 355.60), "TSLA": (2, 392.11), "AMD": (1, 581.48)}
COST = {"NVDA": 218.35, "GOOGL": 334.87, "SPCX": 149.88, "AVGO": 363.80, "TSM": 430.54, "AMZN": 252.22, "MSFT": 492.00,
        "AAPL": 320.12, "TSLA": 367.69, "AMD": 509.25}
CASH = 165.24
UNITS_TOTAL, UNITS_MOM = 28311.88, 10285.65


def bar(sym):
    with urllib.request.urlopen(urllib.request.Request(URL.format(s=sym), headers=UA), timeout=20) as r:
        j = json.loads(r.read())["chart"]["result"][0]
    rows = [(t, c) for t, c in zip(j["timestamp"], j["indicators"]["quote"][0]["close"]) if c is not None and t <= CUT]
    return rows[-1]


gross = sum(q * p for q, p in FILLS.values())
real = sum(q * (p - COST[t]) for t, (q, p) in FILLS.items())
rem = 0.0
print("remaining positions at 18:28 UTC")
for s, n in HELD.items():
    left = n - FILLS.get(s, (0, 0))[0]
    t, c = bar(s)
    rem += left * c
    print(f"  {s:6}{left:3} x {c:9.2f} ({datetime.datetime.fromtimestamp(t, datetime.timezone.utc):%H:%M}) = {left*c:10.2f}")
    time.sleep(0.25)
t, fx = bar("ILS=X")
pool = gross + rem + CASH
uv = pool / UNITS_TOTAL
mom = UNITS_MOM * uv
print(f"fills gross {gross:,.2f}; realized vs cost {real:+,.2f}")
print(f"remaining {rem:,.2f}; cash {CASH}; pool {pool:,.2f}; unit value {uv:.5f}")
print(f"Mom {UNITS_MOM} units = ${mom:,.2f}; Idi after = ${pool-mom:,.2f}")
print(f"USD/ILS mid {fx:.4f}: Mom at mid ILS {mom*fx:,.0f}; at 0.5%/1.0% under: {mom*fx*0.995:,.0f} / {mom*fx*0.99:,.0f}")
print(f"expected dollar balance after settlement, before third-party costs: {CASH+gross:,.2f}; left after Mom's payout: {CASH+gross-mom:,.2f}")
