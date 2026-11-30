"""PCS option B: '-' lines byte-copied from every StatBoostTable source row for Offense/Hacking/PsiOffense/Will L1-3,
then '+' rows pinned to each band's max. Checks other mods' rows for the same (level, stat) and the live file's sections."""
import re, glob, shutil
BASE = r'C:/Program Files (x86)/Steam/steamapps/common/XCOM 2/XCom2-WarOfTheChosen/XComGame/Config/DefaultGameData.ini'
WS = r'C:/Program Files (x86)/Steam/steamapps/workshop/content/268500/'
LIVE = r'C:/Program Files (x86)/Steam/steamapps/common/XCOM 2/XCom2-WarOfTheChosen/XComGame/Mods/jepFixes/Config/XComGameData.ini'
STATS = ('eStat_Offense', 'eStat_Hacking', 'eStat_PsiOffense', 'eStat_Will')
rx = re.compile(r'PowerLevel\s*=\s*(-?\d+)\s*,\s*StatType\s*=\s*(\w+)\s*,\s*MinBoost\s*=\s*(\d+)\s*,\s*MaxBoost\s*=\s*(\d+)')
def rows(path):
    out, sec = [], None
    for ln in open(path, 'rb').read().decode('latin1').replace('\r\n', '\n').split('\n'):
        s = ln.strip()
        if s.startswith('['): sec = s
        elif sec == '[XComGame.X2ItemTemplateManager]' and re.match(r'^[+]?StatBoostTable', ln):
            m = rx.search(ln)
            if m: out.append((ln, int(m.group(1)), m.group(2), int(m.group(3)), int(m.group(4))))
    return out
base = rows(BASE)
want = [r for r in base if r[2] in STATS and r[1] in (1, 2, 3)]
print('base rows matched', len(want))
for r in want: print('  ', r[0])
others = []
for f in glob.glob(WS + '*/Config/XComGameData.ini'):
    for r in rows(f):
        if r[2] in STATS and r[1] in (1, 2, 3):
            others.append((f.split('/')[-3], r[0]))
print('other mods rows for same stats/levels:', others)
assert len(want) == 12 and not others
minus = ['-' + (r[0][1:] if r[0].startswith('+') else r[0]) for r in want]
plus = ['+StatBoostTable=(PowerLevel=%d, StatType=%s, MinBoost=%d, MaxBoost=%d)' % (r[1], r[2], r[4], r[4]) for r in want]
raw = open(LIVE, 'rb').read().decode('latin1')
assert '\r\n' not in raw and 'X2ItemTemplateManager' not in raw
shutil.copyfile(LIVE, r'C:/Users/jep/.claude/jobs/9975caa0/tmp/me/XComGameData.ini.bak-1130pcs')
blk = ['', "; jepFixes 2026-11-30: stat PCS (Perception, Hacking, Psi, Will) roll the top of their vanilla band (Idi: low rolls read as a nerf).",
       "; X2ItemTemplateManager config(GameData) StatBoostTable; the roll takes the FIRST matching row, so base rows are removed by byte copy (tmp pcsb.py).",
       "; New PCS only: owned PCS keep their stored roll. Speed (Mobility 1/2/3) is fixed in vanilla and unchanged.",
       '[XComGame.X2ItemTemplateManager]'] + minus + plus
open(LIVE, 'w', newline='\n').write(raw.rstrip('\n') + '\n' + '\n'.join(blk) + '\n')
print('\n'.join(blk))
