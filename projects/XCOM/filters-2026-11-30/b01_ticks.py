"""Map Idi's ticked lines to templates; print every route per blocked template from items.json. Writes blocked.json"""
import json, os, re
TMP = r"C:\Users\jep\.claude\jobs\9975caa0\tmp\itemlists"
OUT = r"C:\Users\jep\.claude\jobs\9975caa0\tmp\itemblock"
TICK = r"D:\work\vault\projects\XCOM\ticklists-2026-11-30"
items = json.load(open(os.path.join(TMP, "items.json")))
def base_name(n):
    return re.sub(r"^(Superior|Super|Advanced|Adv\.|Basic)\s+", "", n)
ticked = {}
for f in ("weapon-mods.md", "pcs.md", "gems.md"):
    for l in open(os.path.join(TICK, f), encoding="utf-8"):
        if l.startswith("- [x]") or l.startswith("- [X]"):
            ticked.setdefault(f, []).append(re.search(r"\*\*(.+?)\*\*", l).group(1))
blocked = []
for f, names in ticked.items():
    for nm in names:
        if f == "weapon-mods.md":
            hits = [d for d in items if d["family"] == "weapon" and d["tier"] is not None and base_name(d["name"]) == nm]
            # base name derived from superior name; match on the base family
            if hits:
                fam = {d["t"].rsplit("_", 1)[0] for d in hits}
                hits = [d for d in items if d["family"] == "weapon" and d["t"].rsplit("_", 1)[0] in fam]
            else:
                hits = [d for d in items if d["family"] == "weapon" and d["name"] == nm]
        elif f == "pcs.md":
            hits = [d for d in items if d["family"] == "pcs" and d["name"] == nm]
        else:
            hits = [d for d in items if d["family"] == "gem" and d["ability_name"] == nm]
        if not hits:
            print("NO MATCH", f, nm)
        blocked += hits
print("ticked lines", {k: len(v) for k, v in ticked.items()}, "templates", len(blocked))
json.dump(blocked, open(os.path.join(OUT, "blocked.json"), "w"), indent=1)
for d in blocked:
    print(d["t"], "| loot:", ";".join("%s(%s)" % (t[0], t[2]) for t in d["loot"]), "| cfg:", ";".join("%s%s" % (c[0].strip(), c[1]) for c in d["cfg"]), "| canbuild:", d.get("canbuild"))
