"""Deterministic verification of Case C analytical mean, variance and IS bound."""
import math
from scipy.integrate import quad
from scipy.special import i0e

def moments(k):
    mean = math.sqrt(k) / 2 * math.exp(-0.5) * i0e((k - 1) / 4)
    second = k / 4 * math.exp(-1) * i0e((k - 1) / 2)
    return mean, second - mean * mean

def is_moments(k):
    # A at alpha induced by uniform beta, algebraically stable at all quadrants
    def value(beta):
        a = 1.0 / (math.cos(beta)**2 + math.sin(beta)**2 / k)
        return a / 2 * math.exp(-a / 2)
    mean = quad(value, 0, math.pi / 2, epsabs=1e-12)[0] * 2 / math.pi
    second = quad(lambda b: value(b)**2, 0, math.pi / 2, epsabs=1e-12)[0] * 2 / math.pi
    return mean, second - mean * mean

if __name__ == "__main__":
    print("kappa,uniform_mean,uniform_variance,importance_mean,importance_variance")
    for k in (10, 100, 10000):
        m, v = moments(k)
        mi, vi = is_moments(k)
        assert abs(m - mi) < 1e-9
        assert 0 <= vi <= math.exp(-2)
        print(f"{k},{m:.12f},{v:.12f},{mi:.12f},{vi:.12f}")
