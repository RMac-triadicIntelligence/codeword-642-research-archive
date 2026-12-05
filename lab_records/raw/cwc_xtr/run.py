import subprocess, pathlib
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
out=Path('/tmp/cwc_xtr');src=Path('/tmp/cwc_all_cores');
def run(row):
 i,r=row;tag=f'r{i:03d}_{r:03d}';o=out/(tag+'.hex');p=subprocess.run(['/tmp/cwc_dual_search',str(src/f'core_{i}.hex'),str(o),'1','1500',str(8000+100*i+r)],capture_output=True,text=True,check=True);(out/(tag+'.log')).write_text(p.stdout);return (i,r,len(o.read_text().split()))
with ThreadPoolExecutor(2) as ex:
 for res in ex.map(run,((i,r) for r in range(40) for i in (102,114))): print(*res,flush=True)
