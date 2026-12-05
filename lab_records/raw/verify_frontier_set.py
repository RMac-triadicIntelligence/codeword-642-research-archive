from pathlib import Path
from itertools import combinations
import hashlib
for path in sorted(Path('frontier').glob('*.hex')):
 if 'candidates' in path.name:continue
 rows=[int(x,16) for x in path.read_text().split()]
 assert len(set(rows))==len(rows) and all(0<=x<1<<32 and x.bit_count()==15 for x in rows)
 dist=min((x^y).bit_count() for x,y in combinations(rows,2));assert dist>=12
 print(path.name,len(rows),len(rows)*(len(rows)-1)//2,dist,hashlib.sha256(path.read_bytes()).hexdigest())
