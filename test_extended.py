import unittest
import numpy as np
from scipy.stats import norm
from scipy.integrate import quad
from extended_benchmarks import ellip_truth,ellip_draw,joint_truth,half_chord,max_quantile
class RevisionTests(unittest.TestCase):
    def test_ellipsoid_isotropic(self):
        self.assertAlmostEqual(ellip_truth(1),np.exp(-.5)/2,places=12)
    def test_ellipsoid_bound(self):
        for k in [10,100,10000]:
            v=ellip_draw(np.linspace(0,2*np.pi,1000),k)
            self.assertLessEqual(v.max(),np.sqrt(k)/2)
            self.assertGreater(ellip_truth(k),0)
    def test_full_flux(self):
        for y in [-2.,0.,2.]:
            t=.4; q=norm.pdf(t-y)
            full=quad(lambda z:-(y+z)/2*norm.pdf(z),-np.inf,t-y)[0]
            flux=-y*norm.cdf(t-y)/2-q/2
            self.assertAlmostEqual(full,q+flux,places=11)
    def test_growing_M_truth(self):
        for m in [3,30,300,3000]:
            self.assertLessEqual(joint_truth(m,.5,.6),1/np.sqrt(2*np.pi))
        self.assertAlmostEqual(joint_truth(1,0,.4),norm.pdf(.4),places=12)
    def test_direction_margin(self):
        rng=np.random.default_rng(7);x=rng.normal(size=(1000,10));x/=np.linalg.norm(x,axis=1)[:,None]
        for eps in [.1,.3,.5]:
            y=eps*x;y[:,0]+=1;y/=np.linalg.norm(y,axis=1)[:,None]
            self.assertGreaterEqual(y[:,0].min(),(1-eps)/(1+eps))
    def test_half_chord_mean(self):
        for c in [.2,.5,1.]:
            val=quad(lambda z:half_chord(c,z)*norm.pdf(z),-10,10)[0]
            self.assertAlmostEqual(val,norm.pdf(.4),places=10)
    def test_max_distribution(self):
        for m in [1,3,3000]:
            self.assertAlmostEqual(norm.cdf(max_quantile(.5,m))**m,.5,places=10)
if __name__=='__main__':unittest.main()
