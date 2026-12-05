from pathlib import Path
import sys
sys.path.insert(0, 'structure')
from core_cosets import rref_basis

a=[int(x,16) for x in Path('data/seed640.hex').read_text().split()]; k=18; core=[x for x in a if x>>k&1==0]; r=rref_basis([x^core[0] for x in core]+[0xffffffff]);
def red(x):
 for b in sorted(r,reverse=True):
  if x>>b&1:x^=r[b]
 return x
def mul(x,y,p):
 z=0
 while y:
  if y&1:z^=x
  x<<=1
  if x>=32:x^=p
  y>>=1
 return z
allp=set(); perms=[]
for p in range(33,64,2):
 for t in range(1,32):
  v=[mul(i^k,t,p) for i in range(32)]
  for h in range(5):
   allp.add(tuple(i^k for i in v));v=[mul(i,i,p) for i in v]
def perm(x,v):return sum(1<<v[j] for j in range(32) if x>>j&1)
for v in allp:
 if len(set(v))==32 and all(red(perm(u,v))==0 for u in r.values()):perms.append(v)
cores=sorted(Path('/tmp/cwc_all_cores').glob('core_*.hex'))
assert len(cores)==527
all_cores={red(int(f.read_text()[:8],16)):f for f in cores}
seen=set()
for x,f in all_cores.items():
 if x in seen:continue
 orb={red(perm(x,v)) for v in perms};assert orb<=all_cores.keys();seen.update(orb);
 print(f.name,len(orb),flush=True)
