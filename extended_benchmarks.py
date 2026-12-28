"""Revision benchmarks with exact analytic/numerical-quadrature targets."""
from pathlib import Path
import csv, time
import numpy as np
from scipy.stats import norm, chi2
from scipy.special import ndtr, ndtri
from scipy.integrate import quad
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
ROOT=Path(__file__).parent
R,N=100,10000
SEED=20261229
def half_chord(c,z,t=.4):
    c=np.abs(c)
    return norm.pdf((t-np.sqrt(np.maximum(0,1-c*c))*z)/c)/c
def ellip_truth(kappa,t=1.):
    return quad(lambda a: np.sqrt(kappa)*np.exp(-t*(np.cos(a)**2+kappa*np.sin(a)**2)/2)/2,0,np.pi/2,epsabs=1e-12)[0]*2/np.pi
def ellip_draw(v,kappa,t=1.):
    return np.sqrt(kappa)*np.exp(-t*(np.cos(v)**2+kappa*np.sin(v)**2)/2)/2
def max_quantile(u,m):
    return ndtri(np.exp(np.log(u)/m))
def joint_truth(m,rho,b):
    return quad(lambda u: norm.pdf(b-rho*max_quantile(u,m)),0,1,epsabs=1e-10)[0]
def summarize(case,dim,method,fn,truth,infinite=False,r=R,n=N):
    start=time.perf_counter()
    vals=fn((r,n))
    elapsed=time.perf_counter()-start
    means=vals.mean(1); se=vals.std(1,ddof=1)/np.sqrt(n)
    # deterministic exact computations: allow tiny numerical rounding
    cov=np.mean(np.abs(means-truth)<=1.96*se+1e-13)
    mse=np.mean((means-truth)**2)
    return dict(case=case,dimension=dim,method=method,truth=truth,mean=means.mean(),rmse=np.sqrt(mse),
        mean_se=se.mean(),coverage=cov,seconds=elapsed,ms_per_rep=1000*elapsed/r,
        mse_times_seconds=mse*elapsed/r,median_variance=np.median(se**2*n),
        infinite_variance=infinite,replications=r,draws=n)
def main():
    rng=np.random.default_rng(SEED); rows=[]
    t=.4; truth=norm.pdf(t)
    for d in [2,10,100]:
        def score(shape):
            z=rng.normal(size=shape);return -z*(z<=t)
        rows.append(summarize('A',d,'location score',score,truth))
        rows.append(summarize('A',d,'aligned',lambda s:np.full(s,truth),truth))
        def random(shape):
            c=np.sqrt(rng.beta(.5,(d-1)/2,size=shape))
            return half_chord(c,rng.normal(size=shape),t)
        rows.append(summarize('A',d,'uniform chord',random,truth,True))
        for eps in [.1,.3,.5]:
            def smooth(shape,eps=eps):
                a=np.sqrt(rng.beta(.5,(d-1)/2,size=shape))*rng.choice([-1,1],size=shape)
                c=(1+eps*a)/np.sqrt(1+eps**2+2*eps*a)
                return half_chord(c,rng.normal(size=shape),t)
            rows.append(summarize('A',d,f'aligned jitter {eps}',smooth,truth))
    for r in [2,4,8]:
        for k in sorted(set([1,2,r])):
            t=float(r);truth=chi2.pdf(t,r)
            def curved(shape):
                if k==r:return np.full(shape,truth)
                q=rng.chisquare(r-k,size=shape); a=t-q
                return np.where(a>0,chi2.pdf(np.maximum(a,1e-300),k),0.)
            rows.append(summarize('B',f'{r}/{k}',f'conditional k={k}',curved,truth,k==1 and k<r))
    for kappa in [10,100,10000]:
        truth=ellip_truth(kappa)
        rows.append(summarize('C',kappa,'anisotropic polar',lambda s:ellip_draw(rng.uniform(0,2*np.pi,size=s),kappa),truth))
    for m in [3,30,300,3000]:
        rho=.5;b=rho*ndtri(.5**(1/m));truth=joint_truth(m,rho,b)
        def chord(s):return norm.pdf(b-rho*max_quantile(rng.uniform(size=s),m))
        def cm(s):
            z=rng.normal(size=s); mx=max_quantile(rng.uniform(size=s),m)
            return -z*(z+rho*mx<=b)
        def fd(s):
            z=rng.normal(size=s); mx=max_quantile(rng.uniform(size=s),m)
            value=z+rho*mx;h=.025
            return ((value<=b+h).astype(float)-(value<=b-h).astype(float))/(2*h)
        for name,fn in [('chord',chord),('CM score',cm),('CRN FD h=.025',fd)]:
            rows.append(summarize('D',m,name,fn,truth))
    # covariance and jump score checks: independent rank-one scale-variance parameter
    # and a Poisson count event. They are independent analytic benchmark studies.
    b=.8; truth=-b*norm.pdf(b)/2
    def cov(s):
        x=rng.normal(size=s);return (x<=b)*(x*x-1)/2
    rows.append(summarize('E',1,'covariance score',cov,truth))
    lam=2.;T=1.5; truth=-T*np.exp(-lam*T)
    def jump(s):
        j=rng.poisson(lam*T,size=s);return (j==0)*(j/lam-T)
    rows.append(summarize('F',1,'Poisson score',jump,truth))
    with (ROOT/'results/extended.csv').open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
    # Full tables are compact, report finite-rep diagnostics for divergent cases
    for case in 'ABCDEF':
        with (ROOT/f'results/bench_{case}.tex').open('w') as f:
            for z in [r for r in rows if r['case']==case]:
                marker='*' if z['infinite_variance'] else ''
                f.write(f"{z['dimension']} & {z['method']}{marker} & {z['truth']:.5f} & {z['mean']:.5f} & {z['rmse']:.5f} & {z['mean_se']:.5f} & {z['coverage']:.2f} & {z['ms_per_rep']:.2f} "+r'\\'+'\n')
    fig,ax=plt.subplots(1,2,figsize=(10,3.7))
    for method in ['location score','aligned','uniform chord','aligned jitter 0.5']:
        v=[x for x in rows if x['case']=='A' and x['method']==method]
        ax[0].plot([x['dimension'] for x in v],[x['rmse'] for x in v],marker='o',label=method)
    ax[0].set(xscale='log',xlabel='Ambient dimension',ylabel='Empirical RMSE',title='A. Direction-law stress test');ax[0].legend(fontsize=7,frameon=False)
    for method in ['chord','CM score','CRN FD h=.025']:
        v=[x for x in rows if x['case']=='D' and x['method']==method]
        ax[1].plot([x['dimension'] for x in v],[x['rmse'] for x in v],marker='o',label=method)
    ax[1].set(xscale='log',xlabel='Number of constraints M',ylabel='Empirical RMSE',title='B. Growing constraints, common cone');ax[1].legend(fontsize=7,frameon=False)
    fig.tight_layout();fig.savefig(ROOT/'figures/revision_benchmarks.pdf')
    print(f'{len(rows)} configurations; seed {SEED}; {R} replicates x {N} draws each')
    for z in rows: print(z)
if __name__=='__main__':main()
