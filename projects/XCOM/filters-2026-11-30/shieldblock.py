"""Insert the shield sitrep blocks into live jepFixes. Verifies each '-' line is a byte copy of a live '+' source line first."""
import glob, shutil
C = r'C:/Program Files (x86)/Steam/steamapps/common/XCOM 2/XCom2-WarOfTheChosen/XComGame/Mods/jepFixes/Config/'
BK = r'C:/Users/jep/.claude/jobs/9975caa0/tmp/me/'
WS = r'C:/Program Files (x86)/Steam/steamapps/workshop/content/268500/'
prop = open(r'C:/Users/jep/.claude/jobs/9975caa0/tmp/sitrepde/proposed_lines.txt', 'rb').read().decode('latin1').replace('\r\n', '\n').split('\n')
minus = [l for l in prop if l.startswith('-')]
assert len(minus) == 2, minus
# byte-copy check against every workshop XComInfiltration.ini
src = set()
for f in glob.glob(WS + '*/Config/XComInfiltration.ini'):
    for l in open(f, 'rb').read().decode('latin1').replace('\r\n', '\n').split('\n'):
        if l.startswith('+'):
            src.add(l[1:])
for m in minus:
    assert m[1:] in src, ('no source match', m)
print('byte-copy check: 2/2 match a workshop + line')

def insert(fname, anchor_sub, newlines, nth_section=None):
    p = C + fname
    raw = open(p, 'rb').read().decode('latin1')
    eol = '\r\n' if '\r\n' in raw else '\n'
    shutil.copyfile(p, BK + fname + '.bak-1130b')
    lines = raw.split(eol)
    idx = [i for i, l in enumerate(lines) if anchor_sub in l]
    assert len(idx) == 1, (fname, anchor_sub, idx)
    i = idx[0]
    for l in newlines:
        assert l not in lines, ('already present', l)
    lines[i + 1:i + 1] = newlines
    open(p, 'wb').write(eol.join(lines).encode('latin1'))
    print(fname, 'inserted after line', i + 1, ':', len(newlines), 'lines, eol', repr(eol))

insert('XComInfiltration.ini', 'CovertActionRisk_ARFMOverwatchWeakness', [minus[0]] if 'FlatRisk' in minus[0] else [minus[1]])
insert('XComInfiltration.ini', 'OverInfiltrationBonus_ARFMExtraAmmoXCOM', [m for m in minus if 'SitRepBonuses' in m])
insert('XCom_Sitrep_Categories_REDUX.ini', '+BlockedSitReps = "AbiziOTS_Leadership3"',
       ['; 2026-11-30, Idi\'s word: the two ARFM shield sitreps (Shield Deployment, Stolen Shields).',
        '+BlockedSitReps = "ARFMDESitrep_AlienShields"', '+BlockedSitReps = "ARFMDESitrep_XCOMShields"'])
insert('XComGameData.ini', '+ENVIROMENTAL_SITREPS_EXCLUDE=AbiziOTS_Leadership3',
       ['+ENVIROMENTAL_SITREPS_EXCLUDE=ARFMDESitrep_AlienShields', '+ENVIROMENTAL_SITREPS_EXCLUDE=ARFMDESitrep_XCOMShields'])
