# Read-only: name tokens present in the newer save only. Usage: python -I savediff.py savescan.py <older save> <newer save>
import sys,re,collections
src=open(sys.argv[1],encoding='utf-8').read().split("\nif __name__")[0]
g={}; exec(compile(src,sys.argv[1],'exec'),g)
def toks(fn):
    blob,n=g['load'](fn)
    return collections.Counter(m.group().decode() for m in re.finditer(rb'[A-Za-z_][A-Za-z0-9_]{5,60}',blob))
a=toks(sys.argv[2]); b=toks(sys.argv[3])
new=[(k,v) for k,v in b.items() if k not in a]
new.sort(key=lambda x:-x[1])
print('tokens only in newer save:',len(new))
for k,v in new[:80]: print(v,k)
