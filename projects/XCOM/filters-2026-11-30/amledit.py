"""AML: deactivate 1949300408, 2782908294, 3741725370; Community Configs 3574513142 ignores 1949300408. Text-level edit, backup, field diff."""
import json, re, shutil
S = r'C:/XCOM2 AML 1.6.0-beta/settings.json'
PRE = r'D:/work/aml-settings-2026-11-30-pre.json'
POST = r'D:/work/aml-settings-2026-11-30.json'
shutil.copyfile(S, PRE)
txt = open(S, 'rb').read().decode('utf-8')
def seg(wid):
    m = re.search(r'"WorkshopID": %d,' % wid, txt); assert m, wid
    start = txt.rfind('"Index":', 0, m.start()); end = txt.find('"Index":', m.end())
    if end < 0: end = len(txt)
    return start, end
for wid in (1949300408, 2782908294, 3741725370):
    a, b = seg(wid); s = txt[a:b]
    assert s.count('"isActive": true') == 1, (wid, s.count('"isActive": true'))
    txt = txt[:a] + s.replace('"isActive": true', '"isActive": false') + txt[b:]
a, b = seg(3574513142); s = txt[a:b]
nl = '\r\n' if '\r\n' in s else '\n'
indent = re.search(r'\n( *)"IgnoredDependencies"', s).group(1)
if re.search(r'"IgnoredDependencies": \[\]', s):
    s = re.sub(r'"IgnoredDependencies": \[\]', '"IgnoredDependencies": [%s%s  1949300408%s%s]' % (nl, indent, nl, indent), s, count=1)
else:
    m = re.search(r'"IgnoredDependencies": \[', s); assert m
    s = s[:m.end()] + '%s%s  1949300408,' % (nl, indent) + s[m.end():]
txt = txt[:a] + s + txt[b:]
open(S, 'wb').write(txt.encode('utf-8'))
A = json.load(open(PRE, encoding='utf-8-sig')); B = json.load(open(S, encoding='utf-8-sig'))
fa = {x['ID']: x for c in A['Mods']['Entries'].values() for x in c['Entries']}
fb = {x['ID']: x for c in B['Mods']['Entries'].values() for x in c['Entries']}
print('changed fields:', [(fb[k].get('Name'), f, fa[k][f], fb[k][f]) for k in fa for f in fa[k] if fa[k][f] != fb[k].get(f)])
print('top-level equal except Mods:', all(A[k] == B[k] for k in A if k != 'Mods'), '| entries', len(fa), len(fb))
act = {x.get('WorkshopID') for x in fb.values() if x.get('isActive')}
red = [x['Name'] for x in fb.values() if x.get('isActive') and [d for d in x.get('Dependencies') or [] if d not in act and d not in (x.get('IgnoredDependencies') or [])]]
print('active mods still missing a dependency:', red)
shutil.copyfile(S, POST)
