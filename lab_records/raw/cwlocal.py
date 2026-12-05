import sys, numpy as np
from scipy.optimize import milp,LinearConstraint,Bounds
from scipy.sparse import coo_matrix
from itertools import combinations
from collections import Counter
c=[int(x,16) for x in open(sys.argv[1])]
q=[int(x,16) for x in open(sys.argv[2]) if int(x,16) not in set(c)]
bl={x:[i for i,y in enumerate(c) if (x^y).bit_count()<12]for x in q}
k=int(sys.argv[3]); q=[x for x in q if len(bl[x])<=k]
d=sorted(set.union(*(set(bl[x]) for x in q))); rev={v:i for i,v in enumerate(d)}
n=len(q)+len(d)
e1=[];e2=[];v1=[];v2=[];lb=[];ub=[]
# x=1 means include new, y=1 means drop old
for j,x in enumerate(q):
 for i in bl[x]:
  e1.append(j);e2.append(len(q)+rev[i]);v1.append(1);v2.append(-1);lb.append(-np.inf);ub.append(0)
 for l,y in enumerate(q[:j]):
  if (x^y).bit_count()<12:
   e1.append(j);e2.append(l);v1.append(1);v2.append(1);lb.append(-np.inf);ub.append(1)
m=len(e1)
ri=list(range(m))*2; ci=e1+e2; data=v1+v2
ri.extend([m]*len(d));ci.extend(range(len(q),n));data.extend([1]*len(d));lb.append(-np.inf);ub.append(int(sys.argv[4]))
ri.extend([m+1]*n);ci.extend(range(n));data.extend([1]*len(q)+[-1]*len(d));lb.append(1);ub.append(np.inf)
a=coo_matrix((data,(ri,ci)),shape=(m+2,n));obj=np.r_[-np.ones(len(q)),np.ones(len(d))]
print(n,len(q),len(d),m,flush=True)
res=milp(obj,integrality=np.ones(n),bounds=Bounds(0,1),constraints=LinearConstraint(a,lb,ub),options={'time_limit':90,'mip_rel_gap':0.0})
print(res.message,res.fun,flush=True)
if res.x is not None:
 chosen={c[i] for i in range(len(c)) if i not in rev or res.x[len(q)+rev[i]] <0.5} |{q[j] for j in range(len(q)) if res.x[j]>0.5}
 print(len(chosen))
 with open(sys.argv[5],'w')as f:
  for x in sorted(chosen):f.write("%08X\n"%x)
