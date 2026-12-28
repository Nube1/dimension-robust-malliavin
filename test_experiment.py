import unittest
import numpy as np
from scipy.special import ndtr
from scipy.stats import chi2
from scipy.integrate import quad
from experiment import B,T,poly_chord,ball_cond
class Tests(unittest.TestCase):
    def test_chord_finite_difference(self):
        x=np.random.default_rng(9).normal(size=(1000,3))
        z=x-x.mean(axis=1)[:,None]
        f=lambda s:ndtr(np.sqrt(3)*np.min(B/s-z,axis=1))
        np.testing.assert_allclose(poly_chord(x),(f(1+1e-5)-f(1-1e-5))/2e-5,rtol=1e-6,atol=1e-8)
    def test_ball_convolution(self):
        for k in (1,2):
            v=quad(lambda q:chi2.pdf(T-q,k)*chi2.pdf(q,3-k),0,T,limit=200)[0]
            self.assertAlmostEqual(v,chi2.pdf(T,3),places=8)
    def test_empty_slice(self):
        np.testing.assert_equal(ball_cond(np.array([T,T+1]),2),0)
    def test_two_dim_bound(self):
        self.assertLessEqual(ball_cond(np.linspace(0,T,10000),2).max(),.5)
    def test_poly_bound(self):
        self.assertLessEqual(np.abs(poly_chord(np.random.default_rng(1).normal(size=(1000,3)))).max(),np.sqrt(3)*B.max()/np.sqrt(2*np.pi))
    def test_projected_gaussian_score(self):
        from scipy.stats import norm
        for theta in [-2., 0., 1.3]:
            score=quad(lambda z: -z*norm.pdf(z),-np.inf,theta)[0]
            self.assertAlmostEqual(score,norm.pdf(theta),places=10)
if __name__=='__main__':unittest.main()
