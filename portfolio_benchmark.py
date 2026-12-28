"""Public-data-calibrated Gaussian portfolio stress benchmark; no trading advice."""
import os
os.environ.setdefault("OPENBLAS_NUM_THREADS","1")
os.environ.setdefault("OMP_NUM_THREADS","1")
import argparse,csv,hashlib,io,json,math,platform,re,time,urllib.request,zipfile
from pathlib import Path
import numpy as np
import pandas as pd
import scipy
from scipy.special import ndtr
from scipy.optimize import linprog
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT=Path(__file__).resolve().parent
DATA=ROOT/"data"/"49_Industry_Portfolios_daily_CSV.zip"
URL="https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/ftp/49_Industry_Portfolios_daily_CSV.zip"
OUT=ROOT/"results"
DIMS=(5,10,20,30,49)
SEED=20261228
N=4096
R=48
NREF=524288
CAP=.25
SHRINK=.05
EXPECTED_SHA="40f34cf571d1f6ae4aed9474ef4445adfdd06a34f6bd826b5830853d50d68353"

def data_load(path=DATA):
    if not path.exists():
        path.parent.mkdir(exist_ok=True)
        with urllib.request.urlopen(URL,timeout=120) as r: path.write_bytes(r.read())
    with zipfile.ZipFile(path) as z:
        raw=z.read(z.namelist()[0]).decode("latin1").splitlines()
    idx=next(i for i,l in enumerate(raw) if "Average Value Weighted Returns -- Daily" in l)
    header=idx+1
    orig=[]
    for l in raw[header+1:]:
        if not re.match(r"^\d{8},",l): break
        orig.append(l)
    df=pd.read_csv(io.StringIO("\n".join([raw[header]]+orig)),index_col=0)
    df.index=pd.to_datetime(df.index.astype(str),format="%Y%m%d")
    df=df.replace([-99.99,-999.0],np.nan)
    assert df.shape[1]==49 and df.index.is_monotonic_increasing and df.index.is_unique
    windows=df.loc["2000-01-01":"2025-12-31"]
    train0=windows.loc[:"2019-12-31"]
    test0=windows.loc["2020-01-01":]
    train=-train0.dropna() # negative return, in percentage points
    test=-test0.dropna()
    manifest=dict(source=URL,header=raw[0],sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
                  series="Average Value Weighted Returns -- Daily",units="percentage points; loss=-return",
                  archive_first=str(df.index.min().date()),archive_last=str(df.index.max().date()),
                  train_first=str(train.index.min().date()),train_last=str(train.index.max().date()),
                  test_first=str(test.index.min().date()),test_last=str(test.index.max().date()),
                  train_rows=len(train),test_rows=len(test),train_dropped=len(train0)-len(train),test_dropped=len(test0)-len(test),
                  columns=list(df.columns),seed=SEED,N=N,R=R,NREF=NREF,shrinkage=SHRINK,cap=CAP,
                  python=platform.python_version(),numpy=np.__version__,scipy=scipy.__version__,pandas=pd.__version__)
    return train,test,manifest

def worst(x):
    # exact capped simplex solution: cap=1/4, top four losses
    return np.partition(x,-4,axis=-1)[...,-4:].mean(axis=-1)

def fit(x):
    mu=x.mean(axis=0)
    cov=np.cov(x,rowvar=False)
    cov=(1-SHRINK)*cov+SHRINK*np.diag(np.diag(cov))
    L=np.linalg.cholesky(cov); u=np.linalg.solve(L,np.ones(len(mu)))
    return mu,cov,L,u

def phi(x): return np.exp(-.5*x*x)/math.sqrt(2*math.pi)

def chord(z,mu,L,u,K):
    h=u/np.linalg.norm(u); c=1/np.linalg.norm(u)
    residual=z-(z@h)[:,None]*h
    a=(K-worst(mu+residual@L.T))/c
    return phi(a)/c,ndtr(-a)

def summary(d,method,means,vars_,times,target,targetse):
    means=np.asarray(means); vars_=np.asarray(vars_)
    return dict(d=d,method=method,estimate=float(means.mean()),reference=target,reference_se=targetse,
      discrepancy=float(means.mean()-target),replicate_mcse=float(means.std(ddof=1)/np.sqrt(len(means))),
      rmse_to_reference=float(np.sqrt(np.mean((means-target)**2))),
      mean_per_draw_variance=float(vars_.mean()),mean_replicate_ms=float(np.mean(times)*1000),
      coverage_vs_reference=float(np.mean(np.abs(means-target)<=1.96*np.sqrt(vars_/N))),
      rmse2_times_ms=float(np.mean((means-target)**2)*np.mean(times)*1000))

def portfolio_run(train,test):
    rows=[]; diagnostics=[]; lp=[]
    for d in DIMS:
        x=train.iloc[:,:d].to_numpy(); hold=test.iloc[:,:d].to_numpy()
        mu,cov,L,u=fit(x); K=float(np.quantile(worst(x),.95))
        rng=np.random.default_rng(SEED+100*d)
        ref=[]; p=[]
        for _ in range(NREF//16384):
            v,pr=chord(rng.standard_normal((16384,d)),mu,L,u,K); ref.append(v);p.append(pr)
        ref=np.concatenate(ref); p=np.concatenate(p); target=float(ref.mean()); se=float(ref.std(ddof=1)/np.sqrt(len(ref)))
        rng=np.random.default_rng(SEED+100*d+1)
        methods=["score","CRN FD 0.10","CRN FD 0.025","aligned chord"]
        stats={m:([],[],[]) for m in methods}
        for rep in range(R):
            z=rng.standard_normal((N,d))
            # Same Gaussian draws, time each evaluation independently (excludes generation; includes transforms).
            for m in methods[rep%4:]+methods[:rep%4]:
                t=time.perf_counter()
                if m=="aligned chord": v,_=chord(z,mu,L,u,K)
                else:
                    r=worst(mu+z@L.T)
                    if m=="score": v=(r>K)*(z@u)
                    else:
                        step=.1 if m=="CRN FD 0.10" else .025
                        v=((r+step>K).astype(float)-(r-step>K).astype(float))/(2*step)
                elapsed=time.perf_counter()-t
                for k,a in enumerate([v.mean(),v.var(ddof=1),elapsed]): stats[m][k].append(a)
        for m in methods: rows.append(summary(d,m,*stats[m],target,se))
        obs=worst(hold)>K
        diagnostics.append(dict(d=d,train_K_pp=K,slope_pp=1/np.linalg.norm(u),score_information=float(u@u),
          conditional_variance_bound=float((u@u)/(2*np.pi)),train_breach=float((worst(x)>K).mean()),
          test_n=len(obs),test_breaches=int(obs.sum()),test_breach=float(obs.mean()),gaussian_breach=float(p.mean()),
          gaussian_probability_se=float(p.std(ddof=1)/np.sqrt(len(p))),reference_derivative=target,reference_se=se,
          cov_cond=float(np.linalg.cond(cov))))
        z=rng.standard_normal((10,d))
        for i,loss in enumerate(mu+z@L.T):
            t=time.perf_counter(); sol=linprog(-loss,A_eq=np.ones((1,d)),b_eq=[1.],bounds=(0,CAP),method="highs");elapsed=time.perf_counter()-t
            assert sol.success and abs(sol.fun+worst(loss))<1e-9
            lp.append(dict(d=d,case=i,closed_form=float(worst(loss)),lp_value=float(-sol.fun),abs_error=float(abs(sol.fun+worst(loss))),lp_ms=elapsed*1000))
        print("portfolio",d,"ref",target,"SE",se,"p",p.mean(),"holdout",obs.mean(),flush=True)
    return rows,diagnostics,lp

def qfit(x):
    mu,cov,_,_=fit(x)
    lam,P=np.linalg.eigh(cov)
    # Frozen minimum/maximum eigen-directions are the integrated frame.
    order=np.r_[0,len(lam)-1,np.arange(1,len(lam)-1)]
    lam=lam[order]; P=P[:,order]
    z=(x-mu)@P/np.sqrt(lam)
    w=np.array([np.ones(len(lam)),.25+lam/lam.mean(),.25+(1/lam)/(1/lam).mean()])
    quant=np.quantile(z*z@w.T,.95,axis=0)
    B=w/quant[:,None]
    return mu,lam,P,B,quant

def polar(y,angle,B):
    residual=y*y@B[:,2:].T
    beta=np.cos(angle)[...,None]**2*B[:,0]+np.sin(angle)[...,None]**2*B[:,1]
    gaps=1-residual
    r2=gaps/beta
    active=r2.argmin(axis=-1)
    s=np.min(r2,axis=-1)
    den=np.take_along_axis(beta,active[...,None],axis=-1)[...,0]
    return np.where(s>0,np.exp(-.5*np.maximum(s,0))/(2*den),0),np.where(s>0,-np.expm1(-.5*np.maximum(s,0)),0)

def qrun(train,test):
    d=49; x=train.to_numpy(); hold=test.to_numpy()
    mu,lam,P,B,quant=qfit(x)
    rng=np.random.default_rng(SEED+990)
    ref=[];p=[]
    for _ in range(NREF//16384):
        y=rng.standard_normal((16384,d-2)); a=rng.uniform(0,2*np.pi,len(y))
        v,pr=polar(y,a,B); ref.append(v);p.append(pr)
    ref=np.concatenate(ref);p=np.concatenate(p); target=float(ref.mean());se=float(ref.std(ddof=1)/np.sqrt(len(ref)))
    rng=np.random.default_rng(SEED+991)
    methods=["CRN FD 0.01","CRN FD 0.0025","uniform polar","mixture IS polar"]
    stats={m:([],[],[]) for m in methods}
    for rep in range(R):
        z=rng.standard_normal((N,d)); y=z[:,2:]; ang=rng.uniform(0,2*np.pi,N); j=rng.integers(0,len(B),N)
        for m in methods[rep%4:]+methods[:rep%4]:
            t=time.perf_counter()
            if m=="uniform polar": v,_=polar(y,ang,B)
            elif m=="mixture IS polar":
                a=np.arctan2(np.sin(ang)/np.sqrt(B[j,1]), np.cos(ang)/np.sqrt(B[j,0]))
                beta=np.cos(a)[:,None]**2*B[:,0]+np.sin(a)[:,None]**2*B[:,1]
                dens=np.mean(np.sqrt(B[:,0]*B[:,1])/beta,axis=1)
                v,_=polar(y,a,B);v=v/dens
            else:
                step=.01 if m=="CRN FD 0.01" else .0025
                q=(z*z@B.T).max(axis=1)
                v=((q<=1+step).astype(float)-(q<=1-step).astype(float))/(2*step)
            elapsed=time.perf_counter()-t
            for k,a in enumerate([v.mean(),v.var(ddof=1),elapsed]): stats[m][k].append(a)
    rows=[summary(d,m,*stats[m],target,se) for m in methods]
    z=(hold-mu)@P/np.sqrt(lam); obs=(z*z@B.T).max(axis=1)<=1
    zt=(x-mu)@P/np.sqrt(lam)
    info=dict(d=d,train_safe=float(((zt*zt@B.T).max(axis=1)<=1).mean()),test_n=len(obs),test_safe_n=int(obs.sum()),
       test_safe=float(obs.mean()),gaussian_safe=float(p.mean()),gaussian_prob_se=float(p.std(ddof=1)/np.sqrt(len(p))),
       reference_derivative=target,reference_se=se,quantiles=quant.tolist(),projected_diagonal=B[:,:2].tolist(),
       uniform_abs_bound=float(1/B[:,:2].min()),theta_units="dimensionless common normalised threshold shift")
    print("quadratic",info,flush=True); return rows,info

def savecsv(name,rows):
    pd.DataFrame(rows).to_csv(OUT/name,index=False)

def figures(rows,qrows):
    df=pd.DataFrame(rows)
    fig,ax=plt.subplots(1,2,figsize=(8.4,3.4))
    styles=["o-","s--","^:","D-."]
    for (m,g),st in zip(df.groupby("method",sort=False),styles):
        ax[0].plot(g.d,g.mean_per_draw_variance,st,label=m,ms=4)
        ax[1].plot(g.d,g.rmse_to_reference,st,label=m,ms=4)
    ax[0].set_ylabel("Mean per-draw variance");ax[1].set_ylabel("Replicate RMSE vs reference")
    for a in ax: a.set_xlabel("Industry count");a.set_yscale("log");a.grid(alpha=.25);a.set_xticks(DIMS)
    ax[0].legend(fontsize=7);fig.tight_layout();fig.savefig(ROOT/"figures"/"public_portfolio.pdf");plt.close(fig)

def save_frozen_parameters(tr):
    out={}
    for d in DIMS:
        x=tr.iloc[:,:d].to_numpy()
        mu,cov,L,u=fit(x)
        out[str(d)]={"mean":mu.tolist(),"covariance":cov.tolist(),"cholesky":L.tolist(),"common_shift_score":u.tolist(),"threshold":float(np.quantile(worst(x),.95))}
    mu,lam,P,B,quant=qfit(tr.to_numpy())
    out["quadratic"]={"mean":mu.tolist(),"eigenvalues":lam.tolist(),"eigenvectors":P.tolist(),"B":B.tolist(),"normalisers":quant.tolist()}
    (OUT/"frozen_model_parameters.json").write_text(json.dumps(out,indent=2))

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--allow-new-version",action="store_true",help="Explicitly permit a different upstream archive vintage.")
    args=parser.parse_args()
    OUT.mkdir(exist_ok=True); (ROOT/"figures").mkdir(exist_ok=True)
    tr,te,manifest=data_load()
    if manifest["sha256"] != EXPECTED_SHA and not args.allow_new_version:
        raise RuntimeError("Archive checksum differs from the published vintage; use --allow-new-version for a new study.")
    save_frozen_parameters(tr)
    print(json.dumps(manifest,indent=2),flush=True)
    rows,diagnostics,lp=portfolio_run(tr,te); qrows,qi=qrun(tr,te)
    savecsv("public_portfolio.csv",rows);savecsv("public_portfolio_diagnostics.csv",diagnostics);savecsv("public_lp_checks.csv",lp);savecsv("public_quadratic.csv",qrows)
    (OUT/"public_quadratic_diagnostics.json").write_text(json.dumps(qi,indent=2));(OUT/"public_data_manifest.json").write_text(json.dumps(manifest,indent=2))
    figures(rows,qrows)
    print("COMPLETE",flush=True)
if __name__=="__main__": main()
