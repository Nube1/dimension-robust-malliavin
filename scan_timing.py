from pathlib import Path
import csv,time
import numpy as np
from scipy.special import ndtri
from scipy.stats import norm
ROOT=Path(__file__).parent
def main():
    rng=np.random.default_rng(20261230);R,N=15,2048;rows=[]
    for m in [3,30,300,3000]:
        b=.5*ndtri(.5**(1/m))
        for method in ['explicit scan','exact inversion']:
            times=[];means=[]
            for _ in range(R):
                start=time.perf_counter()
                if method=='explicit scan':
                    mx=rng.normal(size=(N,m)).max(axis=1)
                else:
                    mx=ndtri(np.exp(np.log(rng.uniform(size=N))/m))
                v=norm.pdf(b-.5*mx);means.append(v.mean())
                times.append(time.perf_counter()-start)
            rows.append(dict(M=m,method=method,median_ms=1000*np.median(times),mean=np.mean(means),replications=R,draws=N))
    with (ROOT/'results/scan_timing.csv').open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
    with (ROOT/'results/scan_table.tex').open('w') as f:
        for r in rows:
            f.write(f"{r['M']} & {r['method']} & {r['median_ms']:.3f} & {r['mean']:.5f} "+r'\\'+'\n')
    for r in rows:print(r)
if __name__=='__main__':main()
