"""Map Idi's ticked dark events (display names) to templates via the list's machine table; emit DEM lines."""
import re, glob
P = r'D:/work/vault/projects/XCOM/ticklists-2026-11-30/dark-events.md'
t = open(P, encoding='utf-8').read().replace('\r\n', '\n')
body, _, table = t.partition('## Machine table')
ticked, sec = [], None
for l in body.split('\n'):
    if l.startswith('## '):
        sec = l[3:]
    m = re.match(r'^- \[x\] \*\*(.+?)\*\*(.*)$', l, re.I)
    if m:
        ticked.append((sec, m.group(1), m.group(2)))
rows = {}
for l in table.split('\n'):
    c = [x.strip() for x in l.strip().strip('|').split('|')]
    if len(c) >= 3 and '`' in c[1]:
        rows.setdefault(c[0], []).append((c[1].strip('`'), c[2], c[3] if len(c) > 3 else ''))
out, miss = [], []
for sec, name, rest in ticked:
    r = rows.get(name)
    if not r:
        miss.append(name); continue
    if len(r) > 1:
        print('MULTI', name, r)
    for tpl, mod, gate in r:
        out.append((sec, name, tpl, mod, rest.strip()))
print('ticked', len(ticked), 'mapped', len(out), 'missing', miss)
for sec, name, tpl, mod, rest in out:
    print('%-45s %-40s %s | %s' % (tpl, name, mod, rest[:90]))
open(r'C:/Users/jep/.claude/jobs/9975caa0/tmp/me/de_ticked.txt', 'w').write('\n'.join(t for _, _, t, _, _ in out))
