# Read-only: list named UObjects on the crash stack of an XCOM 2 minidump (engine or WER).
# Usage: python -I dumpstack.py <dump.dmp>   (name table at exe+0x1DAF450, UObject Name +0x48, Class +0x50, Outer +0x40; verified 2026-12-19)
import sys, struct, mmap, bisect, collections
fn=sys.argv[1]
f=open(fn,'rb'); mm=mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ)
sig,ver,nstreams,dirrva=struct.unpack_from('<4sIII',mm,0)
streams=collections.defaultdict(list)
for i in range(nstreams):
    t,sz,rva=struct.unpack_from('<III',mm,dirrva+12*i); streams[t].append((sz,rva))
R=[]
for sz,rva in streams.get(5,[]):
    n=struct.unpack_from('<I',mm,rva)[0]
    for i in range(n):
        s,l,o=struct.unpack_from('<QII',mm,rva+4+16*i); R.append((s,s+l,o))
for sz,rva in streams.get(9,[]):
    n,base=struct.unpack_from('<QQ',mm,rva); off=base
    for i in range(n):
        s,l=struct.unpack_from('<QQ',mm,rva+16+16*i); R.append((s,s+l,off)); off+=l
R.sort(); starts=[r[0] for r in R]
def rd(va,ln):
    i=bisect.bisect_right(starts,va)-1
    while i>=0 and R[i][0]<=va:
        if va+ln<=R[i][1]: o=R[i][2]+va-R[i][0]; return mm[o:o+ln]
        i-=1
    return None
def q(va):
    b=rd(va,8); return struct.unpack('<Q',b)[0] if b else None
def d(va):
    b=rd(va,4); return struct.unpack('<i',b)[0] if b else None
sz,rva=streams[6][0]
code,flags,rec,addr=struct.unpack_from('<IIQQ',mm,rva+8)
cs,crva=struct.unpack_from('<II',mm,rva+8+152)
rsp=struct.unpack_from('<Q',mm,crva+0x98)[0]; rip=struct.unpack_from('<Q',mm,crva+0xF8)[0]
print('code',hex(code),'addr',hex(addr),'rsp',hex(rsp),'ranges',len(R))
sz,rva=streams[4][0]; nm=struct.unpack_from('<I',mm,rva)[0]
for i in range(nm):
    o=rva+4+108*i; b,s=struct.unpack_from('<QI',mm,o); nrva=struct.unpack_from('<I',mm,o+20)[0]
    l=struct.unpack_from('<I',mm,nrva)[0]; name=mm[nrva+4:nrva+4+l].decode('utf-16le')
    if b<=addr<b+s: print('fault module',name.split('\\')[-1],hex(addr-b))
    if name.lower().endswith('xcom2.exe'): exe=(b,s)
GPTR=exe[0]+0x359f450-0x17f0000+0x0 if False else None
# GNames global at exe+0x1daf450 (from full dump: 0x7ff6e359f450-0x7ff6e17f0000)
gva=exe[0]+0x1daf450; GP=q(gva); GNUM=d(gva+8); K=0x14
print('GNames',GP and hex(GP),GNUM)
def name(i):
    if i is None or i<0 or not GNUM or i>=GNUM: return None
    e=q(GP+8*i)
    if not e: return None
    b=rd(e+K,64)
    if not b: return None
    z=b.find(b'\0'); return b[:z].decode('latin1') if z>0 else None
NO,CO,OO=0x48,0x50,0x40
def nm(o): return name(d(o+NO))
def pkg(o):
    ch=[];x=o
    for _ in range(4):
        x=q(x+OO)
        if not x or not(0x10000<x<0x7fffffffffff): break
        n=nm(x)
        if not n: break
        ch.append(n)
    return '.'.join(reversed(ch))
last=None
for a in range(rsp,rsp+0x6000,8):
    c=q(a)
    if not c or not(0x10000<c<0x7fffffffffff): continue
    cl=q(c+CO)
    if not cl or not(0x10000<cl<0x7fffffffffff): continue
    cn=nm(cl); n=nm(c)
    if not cn or not n: continue
    if cn in ('IntProperty','NameProperty','ByteProperty','BoolProperty','FloatProperty','StrProperty'): continue
    if (n,cn)==last: continue
    last=(n,cn); print(hex(a-rsp), f'{pkg(c)}.{n}', '['+cn+']')
