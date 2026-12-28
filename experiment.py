"""Synthetic, analytic-benchmark experiments; no external datasets."""
from pathlib import Path
import csv, platform
import numpy as np
import scipy
from scipy.special import ndtr
from scipy.stats import norm, chi2
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
ROOT=Path(__file__).parent
R=60; N=8192; SEED=20261228
B=np.array([0.25,0.7,1.1]); T=3.0

def poly_chord(x,b=B):
    # x: standard independent factors; condition along (1,1,1)/sqrt(3)
    u=np.ones(3)/np.sqrt(3)
    residual=x-(x@u)[:,None]*u
    roots=(b-residual)/u
    i=np.argmin(roots,axis=1)
    return -norm.pdf(roots[np.arange(len(x)),i])*b[i]/u[i]

def ball_cond(q,k,t=T):
    out=np.zeros_like(q,dtype=float)
    inside=q<t
    out[inside]=chi2.pdf(t-q[inside],k)
    return out

def summary(case,dim,method,values,truth):
    means=values.mean(axis=1); variances=values.var(axis=1,ddof=1)
    return dict(case=case,dimension=dim,method=method,truth=truth,estimate=means.mean(),
      bias=means.mean()-truth,rmse=np.sqrt(np.mean((means-truth)**2)),
      replicate_mcse=means.std(ddof=1)/np.sqrt(len(means)),
      median_sample_variance=np.median(variances),p90_sample_variance=np.quantile(variances,.9),
      max_sample_variance=variances.max())

def main():
    rng=np.random.default_rng(SEED); rows=[]
    prob=np.prod(ndtr(B)); true=-prob*np.sum(B*norm.pdf(B)/ndtr(B))
    x=rng.normal(size=(R,N,3)); event=np.all(x<=B,axis=-1)
    compressed=event*(np.sum(x*x,axis=-1)-3)
    chord=poly_chord(x.reshape(-1,3)).reshape(R,N)
    for dim in [50,500,5000]:
        # Exact nuisance score distribution rather than materialising N x dim paths.
        nuisance=rng.chisquare(dim-3,size=(R,N))-(dim-3)
        full=compressed+event*nuisance
        for method,values in [('full scale score',full),('factor score',compressed),('aligned chord',chord)]:
            rows.append(summary('polyhedral',dim,method,values,true))
    # 3-factor ball, high ambient dimension. Pilot learns top 2 of gradients.
    # Rotational symmetry: freezing any 2 of active 3 directions gives same law.
    # Actually fit on a rotated 50-dimensional independent pilot and evaluate
    # in factor coordinates using orthonormality (equivalent distribution).
    A=np.linalg.qr(rng.normal(size=(50,3)))[0]
    pilot=rng.normal(size=(1024,3)); gradients=2*pilot@A.T
    _,_,V=np.linalg.svd(gradients,full_matrices=False)
    U=V[:2].T
    assert np.linalg.norm((np.eye(50)-A@A.T)@U)<1e-10
    x=rng.normal(size=(R,N,3))
    J=A.T@U
    coords=x@J
    q2=np.maximum(0,np.sum(x*x,axis=-1)-np.sum(coords*coords,axis=-1))
    q1=np.sum(x[:,:,1:]**2,axis=-1)
    truth=chi2.pdf(T,3)
    for method,values in [('1D chord',ball_cond(q1,1)),('2D pilot polar',ball_cond(q2,2)),('3D active exact',np.full((R,N),truth))]:
        rows.append(summary('curved',50,method,values,truth))
    # near grazing: truncated exact second moment for 2D ball, k=1.
    # use quadrature instead of unstable Monte Carlo estimates of infinity.
    from scipy.integrate import quad
    eps=np.logspace(-1,-9,9); trunc=[]
    for e in eps:
        v=quad(lambda q: chi2.pdf(T-q,1)**2*chi2.pdf(q,1),0,T-e,epsabs=1e-9,limit=250)[0]
        trunc.append(v)
    with (ROOT/'results/summary.csv').open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
    np.savetxt(ROOT/'results/grazing.csv',np.c_[eps,trunc],delimiter=',',header='epsilon,truncated_second_moment',comments='')
    with (ROOT/'results/table.tex').open('w') as f:
        for r in rows:
            f.write(f"{r['case']} & {r['dimension']} & {r['method']} & {r['truth']:.5f} & {r['estimate']:.5f} & {r['rmse']:.5f} & {r['median_sample_variance']:.4g} \\\\\n")
    plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False})
    fig,ax=plt.subplots(1,2,figsize=(10,3.7))
    for m,sty in [('full scale score','o-'),('factor score','s--'),('aligned chord','^-.')]:
        rr=[r for r in rows if r['method']==m]
        ax[0].loglog([r['dimension'] for r in rr],[r['rmse'] for r in rr],sty,label=m,color={'full scale score':'black','factor score':'#777777','aligned chord':'#333333'}[m])
    ax[0].set(xlabel='Ambient Gaussian dimension',ylabel='RMSE (60 replicated means)',title='A. Polyhedral sensitivity')
    ax[0].legend(frameon=False,fontsize=8)
    ax[1].semilogx(eps,trunc,'o-',color='black');ax[1].invert_xaxis()
    ax[1].set(xlabel='Grazing exclusion threshold',ylabel='Truncated second moment',title='B. Curved one-dimensional chord')
    fig.tight_layout();fig.savefig(ROOT/'figures/scaling.pdf');plt.close(fig)
    (ROOT/'results/environment.txt').write_text(f'Python {platform.python_version()}\nNumPy {np.__version__}\nSciPy {scipy.__version__}\nMatplotlib {matplotlib.__version__}\nseed {SEED}; replications {R}; draws per replication {N}\n')
    for r in rows: print(r)
if __name__=='__main__':main()
