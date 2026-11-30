"""Generate byte-exact '-' removals for every RecruitSupplyCosts line that loads before jepFixes, then '+...=0'.
Also generate the Posthumous Risks Ambush removal. Prints the block; checks AML active state of each source."""
import json, re
AML = r'C:/XCOM2 AML 1.6.0-beta/settings.json'
WS = r'C:/Program Files (x86)/Steam/steamapps/workshop/content/268500/'
BASE = r'C:/Program Files (x86)/Steam/steamapps/common/XCOM 2/XCom2-WarOfTheChosen/XComGame/Config/DefaultGameData.ini'
d = json.load(open(AML, encoding='utf-8-sig'))
mods = {x.get('WorkshopID'): x for c in d['Mods']['Entries'].values() for x in c['Entries']}
def active(w):
    m = mods.get(w)
    return (m['Name'], m.get('isActive')) if m else ('NOT IN AML', None)

def lines(path, key):
    raw = open(path, 'rb').read().decode('latin1')
    sec = None
    out = []
    for ln in raw.replace('\r\n', '\n').split('\n'):
        s = ln.strip()
        if s.startswith('['):
            sec = s
        elif re.match(r'^[+]?' + key, ln):
            out.append((sec, ln))
    return out

print('; sources')
for src, path in [('base', BASE), (2310899968, WS + '2310899968/Config/XComGameData.ini'), (2567230730, WS + '2567230730/Config/XComGameData.ini')]:
    print(';', src, active(src) if src != 'base' else '')
    for sec, ln in lines(path, 'RecruitSupplyCosts'):
        body = ln[1:] if ln.startswith('+') else ln
        print('%s  -> -%s' % (sec, body))
print()
print(';', 2823200756, active(2823200756))
for sec, ln in lines(WS + '2823200756/Config/XComGameBoard.ini', 'ChangeRisk'):
    print('%s  -> -%s' % (sec, ln[1:]))
