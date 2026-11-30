"""Install itemblock deliverables into live jepFixes with byte checks. Backups to tmp/me/bak-items/."""
import os, re, shutil
D = r'C:/Users/jep/.claude/jobs/9975caa0/tmp/itemblock/'
J = r'C:/Program Files (x86)/Steam/steamapps/common/XCOM 2/XCom2-WarOfTheChosen/XComGame/Mods/jepFixes/Config/'
CB = r'C:/Program Files (x86)/Steam/steamapps/common/XCOM 2/XCom2-WarOfTheChosen/XComGame/Mods/jepCovertBlock/Config/XComjepCovertBlock.ini'
BK = r'C:/Users/jep/.claude/jobs/9975caa0/tmp/me/bak-items/'
os.makedirs(BK, exist_ok=True)
rd = lambda p: open(p, 'rb').read().decode('latin1')
def blk(name):
    t = rd(D + name).replace('\r\n', '\n').rstrip('\n')
    assert '\r' not in t
    return t.split('\n')

# 1. GameCore: replacements then append (CRLF)
p = J + 'XComGameCore.ini'; shutil.copyfile(p, BK + 'XComGameCore.ini')
raw = rd(p); assert raw.count('\r\n') == raw.count('\n')
L = raw.split('\r\n')
rep = blk('XComGameCore.ini.replace')
pairs = {}
for i, l in enumerate(rep):
    m = re.match(r'^LINE (\d+) (OLD|NEW):$', l)
    if m: pairs.setdefault(int(m.group(1)), {})[m.group(2)] = rep[i + 1]
assert sorted(pairs) == [49, 50, 75, 77], pairs.keys()
for n, d in pairs.items():
    assert L[n - 1] == d['OLD'], ('OLD mismatch', n)
    L[n - 1] = d['NEW']
while L and L[-1] == '': L.pop()
L += [''] + blk('XComGameCore.ini.add') + ['']
open(p, 'wb').write('\r\n'.join(L).encode('latin1'))
print('GameCore: 4 replaced, appended', len(blk('XComGameCore.ini.add')), 'lines')

# 2. XComGame.ini append (CRLF)
p = J + 'XComGame.ini'; shutil.copyfile(p, BK + 'XComGame.ini')
raw = rd(p); assert raw.count('\r\n') == raw.count('\n')
L = raw.split('\r\n')
while L and L[-1] == '': L.pop()
L += [''] + blk('XComGame.ini.add') + ['']
open(p, 'wb').write('\r\n'.join(L).encode('latin1'))
print('XComGame: appended', len(blk('XComGame.ini.add')))

# 3. new files (LF)
for f in ('XComTemplateEditor.ini', 'XComSparkArsenal.ini', 'XComChosenSparkWeapon.ini'):
    assert not os.path.exists(J + f), f
    open(J + f, 'wb').write(('\n'.join(blk(f + '.add')) + '\n').encode('latin1'))
    print('new', f, len(blk(f + '.add')), 'lines')

# 4. probes: drop the repeated section header (file's only section), append under it (LF)
shutil.copyfile(CB, BK + 'XComjepCovertBlock.ini')
raw = rd(CB); assert '\r' not in raw
heads = re.findall(r'^\[.*\]$', raw, re.M); assert heads == ['[jepCovertBlock.UISL_jepCovertBlock]'], heads
add = [l for l in blk('XComjepCovertBlock.ini.add') if l != '[jepCovertBlock.UISL_jepCovertBlock]']
open(CB, 'wb').write((raw.rstrip('\n') + '\n' + '\n'.join(add) + '\n').encode('latin1'))
print('probes appended', sum(1 for l in add if l.startswith('+ProbeCommands')))
