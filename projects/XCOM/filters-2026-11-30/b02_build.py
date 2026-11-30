"""Build install-ready jepFixes blocks for Idi's 2026-11-30 ticks, then verify by Combine replay with the blocks installed.
Outputs (LF): XComGameCore.ini.add, XComGameCore.ini.replace, XComGame.ini.add, XComTemplateEditor.ini.add, probes.add, verify.txt"""
import sys, os, re, json, collections
sys.path.insert(0, r"C:\Users\jep\.claude\jobs\0815ca4d\tmp\audit")
sys.path.insert(0, r"C:\Users\jep\.claude\jobs\9975caa0\tmp\itemlists")
import fix_common
from fix_common import minus_copy, parse_table, replay, raw_lines
from s17_replay_lib import entries_ls
fix_common.entries = entries_ls
OUT = r"C:\Users\jep\.claude\jobs\9975caa0\tmp\itemblock"
LST = r"C:\Users\jep\.claude\jobs\9975caa0\tmp\itemlists"
G = r"C:\Program Files (x86)\Steam\steamapps\common\XCOM 2\XCom2-WarOfTheChosen\XComGame"
W = r"C:\Program Files (x86)\Steam\steamapps\workshop\content\268500"
J = G + r"\Mods\jepFixes\Config"
blocked = json.load(open(os.path.join(OUT, "blocked.json")))
B = {d["t"].lower() for d in blocked}
loot = {t["name"]: t for t in json.load(open(os.path.join(LST, "loot_final.json")))}
log = open(os.path.join(OUT, "verify.txt"), "w", encoding="utf-8")
def P(*a):
    print(*a); print(*a, file=log)

def fullpath(origin):
    tag, rest = origin.split("|", 1); rel, ln = rest.rsplit(":", 1)
    key = tag.split(":")[0]
    if tag == "BASE": return os.path.join(G, "Config", rel), int(ln)
    if key.startswith("jepFixes"): return os.path.join(J, rel), int(ln)
    return os.path.join(W, key, "Config", rel), int(ln)

SEG = re.compile(r"Loots\[\s*\d+\s*\]\s*=\s*\([^()]*\)")
def rescale(entries, keep):
    """entries: list of (group, chance); keep: list of bools -> new chances (None for dropped); group totals kept"""
    out = [None] * len(entries)
    groups = collections.defaultdict(list)
    for i, (g, c) in enumerate(entries): groups[g].append(i)
    for g, idx in groups.items():
        old = sum(entries[i][1] for i in idx)
        kept = [i for i in idx if keep[i]]
        if not kept:
            raise SystemExit("group %s would be empty" % g)
        ks = sum(entries[i][1] for i in kept)
        raw = {i: entries[i][1] * old / ks for i in kept}
        fl = {i: int(raw[i]) for i in kept}
        rem = old - sum(fl.values())
        for i in sorted(kept, key=lambda i: -(raw[i] - fl[i]))[:rem]: fl[i] += 1
        for i in kept: out[i] = max(1, fl[i])
    return out

def tname(seg):
    m = re.search(r'TemplateName\s*=\s*"?([A-Za-z0-9_]+)', seg); return m.group(1) if m else None
def chance(seg): return int(re.search(r"\bChance\s*=\s*(\d+)", seg).group(1))
def group(seg):
    m = re.search(r"RollGroup\s*=\s*(\d+)", seg); return int(m.group(1)) if m else 0

def rewrite(value, sep=","):
    """value = logical table text (no +/-). Returns (new single-line value, report)"""
    segs = SEG.findall(value)
    ents = [(group(s), chance(s)) for s in segs]
    keep = [not (tname(s) and tname(s).lower() in B) for s in segs]
    new = rescale(ents, keep)
    head = re.match(r'\s*\(\s*TableName\s*=\s*"?([A-Za-z0-9_]+)"?', value).group(1)
    parts = []; k = 0; rep = []
    for s, kp, nc in zip(segs, keep, new):
        if not kp:
            rep.append("drop %s(%d)" % (tname(s), chance(s))); continue
        body = re.sub(r"\s+", "", s)
        body = re.sub(r"^Loots\[\d+\]", "Loots[%d]" % k, body)
        body = re.sub(r"\bChance=\d+", "Chance=%d" % nc, body, count=1)
        parts.append(body); k += 1
        rep.append("%s %d->%d" % (tname(s), chance(s), nc))
    return '( TableName = "%s", %s )' % (head, sep.join(parts)), rep, ents, keep, new

# ---------------- 1. loot tables owned by other mods: '-' byte copy + '+' rewrite ----------------
TABLES = ["MeleeUpgradeDropBsc", "MeleeUpgradeDropAdv", "MeleeUpgradeDropSup", "ShieldUpgradeDropBsc", "ShieldUpgradeDropAdv", "ShieldUpgradeDropSup",
          "ChemUpgradeDropBsc", "ChemUpgradeDropAdv", "ChemUpgradeDropSup", "pexmPCS0", "pexmGEM1", "pexmGEM2", "pexmGEM3"]
LABEL = {"Melee": "Melee Attachments 2134785102", "Shiel": "Shield Attachments 2197927839", "ChemU": "Immolator + Chemthrower 1918448514", "pexmP": "Psionics Ex Machina 2222545926", "pexmG": "Psionics Ex Machina 2222545926"}
core = ["; jepFixes 2026-11-30 (Idi ticks, weapon mods + PCS + GEMs): Idi's 11 weapon-mod, 20 PCS and 30 GEM ticks leave these tables.",
        "; Each pair: byte copy of the source mod's '+' line ('+' -> '-'), then a jep rewrite without the ticked names, kept weights rescaled",
        "; so every roll group sums to its old total (method of the 11-15 PCS fix). Owned, installed and equipped copies are untouched.",
        "[XComGame.X2LootTableManager]"]
for tn in TABLES:
    t = loot[tn]; path, ln = fullpath(t["origin"])
    minus = minus_copy(path, ln)
    # logical value of the effective line, from the same source
    val = None
    for l2, sec, cmd, k, v in entries_ls(path):
        if l2 == ln and k.lower() == "loottables": val = v; break
    assert val, (tn, path, ln)
    newv, rep, ents, keep, new = rewrite(val)
    core.append("; %s: %s (source %s:%d)" % (tn, LABEL[tn[:5]], os.path.relpath(path, W), ln))
    core += [l.decode("ascii") for l in minus]
    core.append("+LootTables=" + newv)
    P("TABLE", tn, "| old groups", dict(collections.Counter()), "|", "; ".join(rep))

# ---------------- 2. jep's own PCS lines: in-place replacement ----------------
jl = raw_lines(os.path.join(J, "XComGameCore.ini"))
repl = []
for tn in ["PCSDropsRare", "PCSDropsEpic", "BlackMarketPCS_01", "BlackMarketPCS_03"]:
    hits = [i for i, l in enumerate(jl) if l.startswith(b"+LootTables") and re.search(rb'TableName\s*=\s*"' + tn.encode() + rb'"', l)]
    assert len(hits) == 1, (tn, hits)
    i = hits[0]; line = jl[i].decode("ascii")
    segs = SEG.findall(line)
    sep = line[line.index(segs[0]) + len(segs[0]): line.index(segs[1])]
    sep = sep.strip() and sep.rstrip() if sep.strip() == "," else sep
    val = line.split("=", 1)[1]
    newv, rep, ents, keep, new = rewrite(val, sep=", " if ", Loots" in line else ",")
    newline = line.split("=", 1)[0] + "=" + newv
    repl.append((i + 1, line, newline))
    P("REPLACE J\\XComGameCore.ini:%d %s | %s" % (i + 1, tn, "; ".join(rep)))

# ---------------- 3. AddItemsToDecks ----------------
mp = os.path.join(W, "2833889867", "Config", "XComGame.ini")
ml = raw_lines(mp)
game = ["; jepFixes 2026-11-30 (Idi ticks): More POI Types reward decks. EpicPCS loses Impact Fields and Smart Macrophages (11 cards stay);",
        "; SuperiorMeleeUpgrade loses the 4 ticked melee superiors (Frame, Rapier, Pommel stay). Byte copies of 2833889867 XComGame.ini lines.",
        "[RewardDeckBuilder.X2DownloadableContentInfo_RewardDeckBuilder]"]
deck_targets = ["ImpactFieldsPCS", "SmartMacrophagesPCS", "Sheath_Sup", "Coating_Sup", "Reflector_Sup", "Hilt_Sup"]
for nm in deck_targets:
    hits = [i for i, l in enumerate(ml) if re.match(rb"\s*\+AddItemsToDecks\s*=\s*\(ItemName=" + nm.encode() + rb",", l)]
    assert len(hits) == 1, (nm, hits)
    game += [l.decode("ascii") for l in minus_copy(mp, hits[0] + 1)]
    P("DECK -AddItemsToDecks", nm, "source line", hits[0] + 1)

# ---------------- 4. Template Master ----------------
tm = ["; jepFixes 2026-11-30 (Idi ticks): Template Master edits (W\\2363075446, X2DLCInfo_Last.uc:3, config TemplateEditor; runs RUN_LAST after",
      "; zzzWeaponSkinReplacer). RewardDecks Remove takes the ticked item out of one deck; decks rebuild on the first Avenger screen each session",
      "; (RewardDecksRefresher 665435869). Every deck keeps cards: RNGupgMEME keeps 7 vanilla, 3 melee, 3 shield superiors and the SPARK Experimental Magazine;",
      "; Experimental_PexM_PCS keeps the unticked buildable PCS; Experimental_PexM_GEM keeps the unticked buildable GEMs. Templates stay, so owned copies stay.",
      "[WOTCIridarTemplateMaster.X2DLCInfo_Last]"]
rng = [d["t"] for d in blocked if d["family"] == "weapon" and any(c[1] == "CHANGE_TEMPLATE" and "RNGupgMEME" in c[3] for c in d["cfg"])]
for t in rng: tm.append("+Edit_X2ItemTemplate=(T=%s, P=RewardDecks, OP=Remove, V=RNGupgMEME)" % t)
tm.append("+Edit_X2ItemTemplate=(T=RequiemNavigatorPCS, P=CanBeBuilt, V=false)")
nP = nG = 0
for d in blocked:
    if d.get("canbuild") and d.get("ability_found"):
        deck = "Experimental_PexM_PCS" if d["family"] == "pcs" else "Experimental_PexM_GEM"
        tm.append("+Edit_X2ItemTemplate=(T=%s, P=RewardDecks, OP=Remove, V=%s)" % (d["t"], deck))
        if d["family"] == "pcs": nP += 1
        else: nG += 1
items = json.load(open(os.path.join(LST, "items.json")))
leftP = [d["t"] for d in items if d["family"] == "pcs" and d.get("canbuild") and d.get("ability_found") and d["t"].lower() not in B]
leftG = [d["t"] for d in items if d["family"] == "gem" and d.get("canbuild") and d.get("ability_found") and d["t"].lower() not in B]
P("TM RNGupgMEME removes", len(rng), rng)
P("TM PexM PCS deck removes", nP, "| buildable PCS left", len(leftP), leftP)
P("TM PexM GEM deck removes", nG, "| buildable GEMs left", len(leftG))

# ---------------- 5. SPARK Arsenal injection + Chosen SPARK rifle pre-installed upgrade (Speed Loader) ----------------
sp = os.path.join(W, "2127166233", "Config", "XComSparkArsenal.ini")
spl = raw_lines(sp)
spark = ["; jepFixes 2026-11-30 (Idi ticks): Speed Loader leaves the vanilla upgrade tables. Byte copies of 2127166233 XComSparkArsenal.ini lines.",
         "; Class X2Item_SparkArsenal.uc:1,3 config(SparkArsenal); AddLootTables adds each entry with Highlander AddEntryStatic, which recalculates",
         "; the roll group to 100, so Advanced/SuperiorWeaponUpgrades keep their totals without these rows.",
         "[WOTCMoreSparkWeapons.X2Item_SparkArsenal]"]
hits = [i for i, l in enumerate(spl) if re.match(rb"\s*\+ExperimentalMagazineLootEntry\s*=", l) and b'"IRI_SpeedLoader_Upgrade"' in l]
assert len(hits) == 2, hits
for i in hits:
    spark += [l.decode("ascii") for l in minus_copy(sp, i + 1)]
    P("SPARK -ExperimentalMagazineLootEntry source line", i + 1)
cs = os.path.join(W, "2341587817", "Config", "XComChosenSparkWeapon.ini")
csl = raw_lines(cs)
chosen = ["; jepFixes 2026-11-30 (Idi ticks): Chosen SPARK rifles stop arriving with a Speed Loader installed (3 upgrades stay).",
          "; Class X2Item_ChosenSparkWeapon.uc:1,32 config(ChosenSparkWeapon), applied on acquisition (:139-143). A rifle already owned keeps its upgrade.",
          "[ChosenSparkWeapen.X2Item_ChosenSparkWeapon]"]
hits = [i for i, l in enumerate(csl) if re.match(rb'\s*\+CHOSENSPARKRIFLEUpgrades\s*=\s*"IRI_SpeedLoader_Upgrade"', l)]
assert len(hits) == 1, hits
chosen += [l.decode("ascii") for l in minus_copy(cs, hits[0] + 1)]
P("CHOSEN -CHOSENSPARKRIFLEUpgrades source line", hits[0] + 1)

def wr(name, lines):
    open(os.path.join(OUT, name), "w", encoding="ascii", newline="\n").write("\n".join(lines) + "\n")
wr("XComGameCore.ini.add", core)
wr("XComGame.ini.add", game)
wr("XComTemplateEditor.ini.add", tm)
wr("XComSparkArsenal.ini.add", spark)
wr("XComChosenSparkWeapon.ini.add", chosen)
for cfg, sec, key, ours in [("SparkArsenal", "WOTCMoreSparkWeapons.X2Item_SparkArsenal", "ExperimentalMagazineLootEntry", spark),
                            ("ChosenSparkWeapon", "ChosenSparkWeapen.X2Item_ChosenSparkWeapon", "CHOSENSPARKRIFLEUpgrades", chosen)]:
    vf = os.path.join(r"C:\Users\jep\.claude\jobs\9975caa0\tmp\itemblock\verify", "XCom%s.ini" % cfg)
    os.makedirs(os.path.dirname(vf), exist_ok=True)
    open(vf, "w", encoding="ascii", newline="\n").write("\n".join(ours) + "\n")
    lgx = []
    stx = replay(cfg, sec, key, vf, lgx)
    P("VERIFY", cfg, key, "final", len(stx), "| jep no-match", len([e for e in lgx if e[0] == "nomatch-"]),
      "| jep removals", len([e for e in lgx if e[0] == "rem" and "jepFixes" in e[1]]), "| Speed Loader left:", [v[:60] for v, o in stx if "IRI_SpeedLoader_Upgrade" in v])
r = ["; In-place replacements for J\\XComGameCore.ini (jep's own 11-15 lines). Line numbers = live file 2026-11-30. Keep the file's CRLF.", ""]
for ln, old, new in repl:
    r += ["LINE %d OLD:" % ln, old, "LINE %d NEW:" % ln, new, ""]
wr("XComGameCore.ini.replace", r)

# ---------------- 5. verify: replay with blocks installed ----------------
vdir = os.path.join(OUT, "verify"); os.makedirs(vdir, exist_ok=True)
jt = [l.decode("ascii") for l in jl]
for ln, old, new in repl:
    assert jt[ln - 1] == old; jt[ln - 1] = new
vcore = os.path.join(vdir, "XComGameCore.ini")
open(vcore, "w", encoding="ascii", newline="\n").write("\n".join(jt) + "\n" + "\n".join(core) + "\n")
gl = [l.decode("ascii") for l in raw_lines(os.path.join(J, "XComGame.ini"))]
vgame = os.path.join(vdir, "XComGame.ini")
open(vgame, "w", encoding="ascii", newline="\n").write("\n".join(gl) + "\n" + "\n".join(game) + "\n")
lg = []
st = replay("GameCore", "XComGame.X2LootTableManager", "LootTables", vcore, lg)
mine = [e for e in lg if "jepFixes" in e[1]]
nm = [e for e in mine if e[0] == "nomatch-"]
rems = [e for e in mine if e[0] == "rem"]
P("VERIFY GameCore: jep events", len(mine), "| '-' with no match:", len(nm), [e[2][:60] for e in nm])
# each '-' removed exactly one live entry: count candidate '+' entries with identical value before our line
for e in rems:
    pass
names = collections.Counter(parse_table(v)[0].lower() for v, o in st)
P("VERIFY duplicate table names now:", {k: c for k, c in names.items() if c > 1})
left = []
for v, o in st:
    n, ents = parse_table(v)
    for i, d, b in ents:
        if (d.get("templatename") or "").lower() in B: left.append((n, d.get("templatename"), o))
P("VERIFY ticked names left in any final loot table:", left)
for v, o in st:
    n, ents = parse_table(v)
    if n in TABLES or n in ("PCSDropsRare", "PCSDropsEpic", "BlackMarketPCS_01", "BlackMarketPCS_03"):
        g = collections.Counter()
        for i, d, b in ents: g[int(d.get("rollgroup", 0))] += int(d.get("chance", 0))
        P("  final", n, "from", o, "group sums", dict(g), "entries", len(ents))
lg2 = []
st2 = replay("Game", "RewardDeckBuilder.X2DownloadableContentInfo_RewardDeckBuilder", "AddItemsToDecks", vgame, lg2)
nm2 = [e for e in lg2 if e[0] == "nomatch-" and "jepFixes" in e[1]]
P("VERIFY AddItemsToDecks: final", len(st2), "| jep no-match", len(nm2), "| ticked left:", [v for v, o in st2 if re.search(r"ItemName=(\w+)", v).group(1).lower() in B])
dk = collections.Counter()
for v, o in st2:
    for dn in re.findall(r"DeckNames=\(([^)]*)\)", v)[0].split(","): dk[dn.strip()] += 1
P("VERIFY deck card adds after:", dict(dk))
# exactly-one check for every '-' we wrote: count identical live '+' values across all sources
for cfg, sec, key, ours in [("GameCore", "XComGame.X2LootTableManager", "LootTables", core), ("Game", "RewardDeckBuilder.X2DownloadableContentInfo_RewardDeckBuilder", "AddItemsToDecks", game)]:
    tmp = os.path.join(vdir, "ours_%s.ini" % cfg)
    open(tmp, "w", encoding="ascii", newline="\n").write("\n".join(ours) + "\n")
    minus_vals = [v for ln, s, c, k, v in entries_ls(tmp) if c == "-" and k.lower() == key.lower()]
    plus_vals = []
    for tag, f, isb in fix_common.sources(cfg, None):
        for ln, s, c, k, v in entries_ls(f):
            if s.lower() == sec.lower() and k.lower() == key.lower() and c in "+.": plus_vals.append(v)
    for mv in minus_vals:
        n = sum(1 for pv in plus_vals if pv == mv)
        P("EXACT", cfg, "matches", n, "|", mv[:70])
log.close()
