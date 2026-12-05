from collections import Counter
import sys
n=sys.argv[1]
a=[int(x,16) for x in open('data/seed'+n+'.hex')]
rare=min(range(32),key=lambda i:sum((x>>i)&1 for x in a))
c=[x for x in a if not (x>>rare)&1]
b={}
for x in c:
 y=x^c[0]
 while y:
  i=y.bit_length()-1
  if i not in b:b[i]=y;break
  y^=b[i]
v=[c[0]]
for x in b.values():v.extend([y^x for y in v])
core=[x for x in v if x.bit_count()==15]
with open('/tmp/core'+n+'.hex','w') as f:
 for x in core:f.write(f'{x:08X}\n')
addons=[x for x in a if (x>>rare)&1]
print(rare,len(core),Counter(sum((x^y).bit_count()<12 for y in core) for x in addons))
