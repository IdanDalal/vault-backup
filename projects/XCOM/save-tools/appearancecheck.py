# Read-only: walk every AppearanceStore in a save, flag tag/size anomalies. Usage: python -I appearancecheck.py savescan.py <save>...
import sys,struct,re,collections
src=open(sys.argv[1],encoding='utf-8').read().split("\nif __name__")[0]
g={}; exec(compile(src,sys.argv[1],'exec'),g)
def i32(b,p): return struct.unpack_from('<i',b,p)[0]
def rstr(b,p):
    n=i32(b,p)
    if 0<n<512: return b[p+4:p+3+n].decode('latin1'), p+4+n
    if -512<n<0: return b[p+4:p+4-2*n-2].decode('utf-16le'), p+4-2*n
    if n==0: return '',p+4
    raise ValueError('badstr %d at %d'%(n,p))
def rname(b,p):
    s,p=rstr(b,p); return s,i32(b,p),p+4
def walk(b,p,end,path,out,depth=0):
    while p<end:
        name,num,p=rname(b,p)
        if name=='None': return p
        typ,_,p=rname(b,p); size=i32(b,p); idx=i32(b,p+4); p+=8
        extra=''
        if typ=='StructProperty': extra,_,p=rname(b,p)
        elif typ=='ByteProperty': extra,_,p=rname(b,p)
        elif typ=='BoolProperty': p+=1
        out.append((path+'.'+name,typ,size,idx,extra))
        if typ=='StructProperty' and depth<4:
            q=walk(b,p,p+size,path+'.'+name,out,depth+1)
            if q!=p+size: out.append((path+'.'+name,'SIZE-MISMATCH',size,q-p,extra))
        p+=size
    return p
for fn in sys.argv[2:]:
    blob,n=g['load'](fn)
    stats=collections.Counter(); anomalies=[]; total=0
    for m in re.finditer(rb'\x10\x00\x00\x00AppearanceStore\x00',blob):
        p=m.start()
        try:
            name,num,p=rname(blob,p); typ,_,p=rname(blob,p); size=i32(blob,p); idx=i32(blob,p+4); p+=8
            start=p; cnt=i32(blob,p); p+=4; total+=1
            for e in range(cnt):
                out=[]; p=walk(blob,p,start+size,'AS[%d]'%e,out)
                for t in out:
                    stats[(t[0].split('.',1)[1] if '.' in t[0] else t[0],t[1])]+=1
                    if t[3]!=0 or t[1]=='SIZE-MISMATCH': anomalies.append((m.start(),)+t)
            if p!=start+size: anomalies.append((m.start(),'ARRAY-END',p-start,size))
        except Exception as ex:
            anomalies.append((m.start(),'PARSE-ERROR',str(ex)))
    print('==',fn.split('/')[-1],'stores',total,'anomalies',len(anomalies))
    for a in anomalies[:15]: print('  ',a)
    import json; json.dump({"|".join(k):v for k,v in stats.items()}, open(fn.split("/")[-1].replace(" ","_")+".stats.json","w"))
