"""Rebuild positions2.json from fetch2/ raw Yahoo JSON: last regular close per ticker, latest FX, app cash."""
import json, sys, datetime
from pathlib import Path

HERE = Path(__file__).parent
D = json.loads((HERE / "cash-positions.json").read_text(encoding="utf-8"))
F = HERE / "fetch2"
CASH_APP = float(sys.argv[1]) if len(sys.argv) > 1 else D["totals"]["cash_usd_ledger"]


def last_close(sym):
    j = json.loads((F / f"{sym}.daily.json").read_text(encoding="utf-8"))["chart"]["result"][0]
    ts = j["timestamp"]; cl = j["indicators"]["quote"][0]["close"]
    pairs = [(t, c) for t, c in zip(ts, cl) if c is not None]
    t, c = pairs[-1]; tp, cp = pairs[-2]
    d = datetime.datetime.fromtimestamp(t, datetime.timezone.utc).strftime("%Y-%m-%d")
    dp = datetime.datetime.fromtimestamp(tp, datetime.timezone.utc).strftime("%Y-%m-%d")
    return d, c, dp, cp


def last_intra(sym):
    j = json.loads((F / f"{sym}.intra.json").read_text(encoding="utf-8"))["chart"]["result"][0]
    ts = j.get("timestamp") or []; cl = j["indicators"]["quote"][0].get("close") or []
    pairs = [(t, c) for t, c in zip(ts, cl) if c is not None]
    if not pairs:
        return None, None
    t, c = pairs[-1]
    return datetime.datetime.fromtimestamp(t, datetime.timezone.utc).strftime("%Y-%m-%d %H:%M UTC"), c


rows = []
for p in D["positions"]:
    d, c, dp, cp = last_close(p["ticker"])
    it, ic = last_intra(p["ticker"])
    old = p["last_close"]
    p["prev_close"], p["prev_close_date"] = cp, dp
    p["last_close"], p["last_close_date"] = round(c, 2), d
    p["premarket"], p["premarket_time"] = (round(ic, 2) if ic else round(c, 2)), it
    rows.append((p["ticker"], p["shares"], old, round(c, 2), d, 100 * (c / old - 1), p["premarket"], it))
fd, fx, _, _ = last_close("ILS_X")
it, ifx = last_intra("ILS_X")
D["totals"]["fx_yahoo_now"] = round(ifx or fx, 4)
D["totals"]["fx_yahoo_time"] = it or fd
D["totals"]["cash_usd_ledger"] = CASH_APP
(HERE / "positions2.json").write_text(json.dumps(D, indent=1), encoding="utf-8")
print("ticker sh close_11-10 last_close date chg% latest_bar time")
tot_old = tot_new = 0
for r in rows:
    tot_old += r[1] * r[2]; tot_new += r[1] * r[3]
    print(f"{r[0]:6}{r[1]:3} {r[2]:9.2f} {r[3]:9.2f} {r[4]} {r[5]:+6.2f} {r[6]:9.2f} {r[7]}")
print(f"positions {tot_old:,.2f} -> {tot_new:,.2f} ({100*(tot_new/tot_old-1):+.2f}%)  fx {D['totals']['fx_yahoo_now']} at {D['totals']['fx_yahoo_time']}  cash {CASH_APP}")
