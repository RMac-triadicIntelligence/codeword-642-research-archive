import subprocess,pathlib
from concurrent.futures import ThreadPoolExecutor
root=pathlib.Path('/tmp/cwc_core_screen')
def run(f):
 i=int(f.stem.split('_')[-1]); out=root/f'out_{i:02d}.hex'
 r=subprocess.run(['/tmp/cwc_dual_search',str(f),str(out),'8','380',str(7300+i)],capture_output=True,text=True,check=True)
 print(f.stem,len(out.read_text().split()),flush=True);(root/(f.stem+'.log')).write_text(r.stdout)
with ThreadPoolExecutor(2) as p:list(p.map(run,sorted(root.glob('core_*.hex'))))
