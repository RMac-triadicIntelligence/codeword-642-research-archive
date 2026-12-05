import subprocess
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
jobs=[('guided',175,700,9003),('wide',95,550,9004),('wide',95,600,9005),('guided',130,900,9006)]
def run(job):
 mode,epochs,rounds,seed=job;out=Path(f'/tmp/cwc_641_{seed}.hex');p=Path(f'/tmp/cwc_641_{seed}.log');
 with p.open('w') as log:subprocess.run(['/tmp/cwc_dual_p3','structure/alternate_641.hex',str(out),str(epochs),str(rounds),str(seed),mode],stdout=log,check=True)
 print(job,len(out.read_text().split()),flush=True)
with ThreadPoolExecutor(2) as p:list(p.map(run,jobs))
