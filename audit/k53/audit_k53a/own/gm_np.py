# independent (float, scipy/numpy; not Arb): G_M^psi by Gauss-Legendre on Re z = c, t in [0, T]
import sys, numpy as np
from fractions import Fraction as Fr
from scipy.special import loggamma
sys.path.insert(0, '/home/claude/audit_k53a/own')
from gm import primes_below
def GM(p, acoef, S, c, T=3.0, nsub=600, deg=20):
    n = p; m = p*p
    inert = [q for q in primes_below(2000) if q != p and pow(q, p-1, m) != 1]
    logD = 2*(p-1)*np.log(p)
    x, w = np.polynomial.legendre.leggauss(deg)
    edges = np.linspace(0, T, nsub+1)
    t = np.concatenate([(edges[i]+edges[i+1])/2 + (edges[i+1]-edges[i])/2*x for i in range(nsub)])
    W = np.concatenate([(edges[i+1]-edges[i])/2*w for i in range(nsub)])
    z = c + 1j*t
    lE = np.zeros_like(z)
    for q in S: lE -= n*np.log1p(-np.exp(-2*z*np.log(q)))
    for q in inert: lE -= np.log1p(-np.exp(-2*n*z*np.log(q)))
    lE -= np.log1p(-np.exp(-2*z*np.log(p)))
    u = 2*z - 0.5
    P = (4*z-1)*sum(float(a)*u**(2*k) for k, a in enumerate(acoef))
    L = z*(logD - n*np.log(np.pi)) + n*loggamma(z) + lE
    sh = L.real.max()
    f = np.real(np.exp(L - sh)*P)
    return np.exp(sh)*np.sum(W*f)/(np.pi*2**n), np.exp(L[-1].real-sh)
if __name__ == '__main__':
    p = int(sys.argv[1]); acoef = [Fr(x) for x in sys.argv[2].split(',')]; src = sys.argv[3]
    if src.endswith('.txt'):
        S = sorted({int(l) for l in open(src) if l.strip() and not l.startswith('#')})
    else:
        Y = int(float(src)); S = [q for q in primes_below(Y) if q != p and pow(q, p-1, p*p) == 1]
    for c in map(float, sys.argv[4:]):
        for nsub in (300, 600):
            G, tl = GM(p, acoef, S, c, nsub=nsub)
            print(f"|S|={len(S)} c={c} nsub={nsub}: G_M = {G:.12e}  rel f(T) = {tl:.1e}")
