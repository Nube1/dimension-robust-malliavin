import unittest
import numpy as np
from scipy.optimize import linprog
from scipy.integrate import quad
import portfolio_benchmark as p

class PublicBenchmarkTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tr,cls.te,cls.info=p.data_load()
    def test_split_and_columns(self):
        self.assertEqual(self.tr.shape[1],49)
        self.assertLess(self.tr.index.max(),self.te.index.min())
        self.assertEqual(len(self.tr),5031);self.assertEqual(len(self.te),1508)
        self.assertFalse(self.tr.isna().any().any())
        self.assertFalse(self.te.isna().any().any())
    def test_capped_simplex(self):
        rng=np.random.default_rng(42)
        for d in p.DIMS:
            for x in rng.normal(size=(3,d)):
                sol=linprog(-x,A_eq=np.ones((1,d)),b_eq=[1],bounds=(0,.25),method="highs")
                self.assertTrue(sol.success)
                self.assertAlmostEqual(-sol.fun,p.worst(x),places=10)
                self.assertAlmostEqual(p.worst(x+0.1),p.worst(x)+0.1,places=10)
    def test_chord_derivative(self):
        mu,cov,L,u=p.fit(self.tr.iloc[:,:10].to_numpy())
        rng=np.random.default_rng(44);z=rng.standard_normal((100,10));K=3.
        deriv,pr=p.chord(z,mu,L,u,K)
        eps=1e-5
        _,plus=p.chord(z,mu,L,u,K-eps);_,minus=p.chord(z,mu,L,u,K+eps)
        np.testing.assert_allclose((plus-minus)/(2*eps),deriv,rtol=1e-6,atol=1e-9)
        self.assertTrue((deriv**2<=u@u/(2*np.pi)+1e-12).all())
    def test_polar_derivative(self):
        _,_,_,B,_=p.qfit(self.tr.to_numpy())
        rng=np.random.default_rng(51);y=rng.standard_normal((300,47));a=rng.uniform(0,2*np.pi,300)
        deriv,_=p.polar(y,a,B)
        eps=1e-6
        _,plus=p.polar(y,a,B/(1+eps));_,minus=p.polar(y,a,B/(1-eps))
        np.testing.assert_allclose((plus-minus)/(2*eps),deriv,rtol=5e-6,atol=1e-8)
        self.assertTrue((deriv<=1/B[:,:2].min()).all())
    def test_mixture_normalisation(self):
        _,_,_,B,_=p.qfit(self.tr.to_numpy())
        def q(a):
            return np.mean(np.sqrt(B[:,0]*B[:,1])/(B[:,0]*np.cos(a)**2+B[:,1]*np.sin(a)**2))
        self.assertAlmostEqual(quad(q,0,2*np.pi,epsabs=1e-10)[0]/(2*np.pi),1.,places=9)
    def test_lp_outputs(self):
        import pandas as pd
        a=pd.read_csv(p.OUT/"public_lp_checks.csv")
        self.assertEqual(len(a),50);self.assertLess(a.abs_error.max(),1e-9)
    def test_reference_vs_reported(self):
        import pandas as pd
        a=pd.read_csv(p.OUT/"public_portfolio.csv")
        for d in p.DIMS:
            b=a[a.d==d].set_index("method")
            self.assertLess(b.loc["aligned chord","mean_per_draw_variance"],b.loc["score","mean_per_draw_variance"])
            for m in ["score","aligned chord"]:
                row=b.loc[m]
                self.assertLess(abs(row.discrepancy),4*np.sqrt(row.reference_se**2+row.replicate_mcse**2))
if __name__=="__main__": unittest.main()
