import sys
s=[int(x,16)for x in open('/tmp/core640.hex')]
cand=[int(x,16) for x in open('/tmp/core640low.hex')]
q=[x for x in cand if all((x^y).bit_count()>=12 for y in s)]
g=[sum(1<<j for j,y in enumerate(q) if (x^y).bit_count()>=12) for x in q]
from collections import Counter
print('compatible',len(q),Counter(m.bit_count() for m in g),flush=True)
print('nonrare',sum(not((x>>18)&1)for x in q),flush=True)
with open('/tmp/core640zero.hex','w') as f:
 for x in q:f.write(f'{x:08X}\n')
