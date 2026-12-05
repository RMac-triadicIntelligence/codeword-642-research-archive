import numpy as np
from collections import Counter
import itertools
def vals(n):return [int(x.strip(),16) for x in open('data/seed'+str(n)+'.hex')]
c=vals(640)
rank=lambda x:sum((x^y).bit_count()%4==2 for y in c)
print(sorted(((x,rank(x))for x in c),key=lambda e:-e[1])[:5])
print([(k,sum(x>>k&1 for x in c))for k in range(32) if sum(x>>k&1 for x in c)<100])
