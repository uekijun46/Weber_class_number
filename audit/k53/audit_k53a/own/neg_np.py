# independent (float, NOT rigorous) estimate of NEG = zeta_K(2s) sup_{Y0<=N<Nfar} max(0,-g)N^{2s} + far part
import sys, numpy as np, mpmath as mp
from fractions import Fraction as Fr
from scipy.special import loggamma, digamma
from scipy.optimize import brentq
def gvals(p, acoef, l10s, deg=40, nsub=200):
    n = p; logD = 2*(p-1)*np.log(p)
    x, w = np.polynomial.legendre.leggauss(deg)
    out = []
    for l10 in l10s:
        ell = l10*np.log(10); Lam = n*np.log(np.pi) + 2*ell - logD
        F = lambda c: n*digamma(c) - Lam
        c = brentq(F, 1e-3, 500) if F(1e-3) < 0 else 1e-3
        c = max(c, 0.03)
        T = min(40.0, 12.0/np.sqrt(n)*max(1, c)*3)
        edges = np.linspace(0, T, nsub+1)
        t = np.concatenate([(edges[i]+edges[i+1])/2+(edges[i+1]-edges[i])/2*x for i in range(nsub)])
        W = np.concatenate([(edges[i+1]-edges[i])/2*w for i in range(nsub)])
        z = c+1j*t; u = 2*z-0.5
        P = (4*z-1)*sum(float(a)*u**(2*k) for k, a in enumerate(acoef))
        L = -z*Lam + n*loggamma(z)
        sh = L.real.max()
        out.append((np.exp(sh)*np.sum(W*np.real(np.exp(L-sh)*P))/(np.pi*2**n)))
    return np.array(out)
def zetaK(p, s):
    mp.mp.dps = 20; m = p*p
    g = next(a for a in range(2, m) if a % p and pow(a, p-1, m) != 1 and all(pow(a, (p*(p-1))//r, m) != 1 for r in range(2, p) if (p-1) % r == 0 and all(r % d for d in range(2, r))))
    ind = {}; x = 1
    for k in range(p*(p-1)): ind[x] = k; x = x*g % m
    assert_ok = len(ind) == p*(p-1)
    if not assert_ok: raise SystemExit("primitive root")
    hz = {a: mp.zeta(s, mp.mpf(a)/m) for a in ind}
    v = mp.zeta(s)
    for j in range(1, p):
        v *= sum(mp.expjpi(mp.mpf(2*j*ind[a])/p)*hz[a] for a in ind)/mp.power(m, s)
    return mp.re(v)
if __name__ == '__main__':
    p = int(sys.argv[1]); acoef = [Fr(x) for x in sys.argv[2].split(',')]; Y0 = float(sys.argv[3]); l10far = float(sys.argv[4])
    sig = float(Fr(sys.argv[5])); sigf = float(Fr(sys.argv[6]))
    l10 = np.arange(np.log10(Y0), l10far, 0.002)
    gv = gvals(p, acoef, l10)
    wneg = np.maximum(0, -gv)*10**(2*sig*l10)
    i = np.argmax(wneg)
    zK = float(zetaK(p, 2*sig)); zKf = float(zetaK(p, 2*sigf))
    print(f"sup weighted neg = {wneg[i]:.5e} at 10^{l10[i]:.3f}; zeta_K({2*sig}) = {zK:.6e}; finite NEG ~ {wneg[i]*zK:.5e}")
    print(f"sign changes of g at log10 N: {[round(float(l10[j]),3) for j in range(1,len(gv)) if np.sign(gv[j])!=np.sign(gv[j-1])]}")
    lf = np.arange(l10far, l10far+40, 0.01)
    gf = gvals(p, acoef, lf)
    wf = np.abs(gf)*10**(2*sigf*lf)
    print(f"far: sup |g| N^(2s') = {wf.max():.4e} at 10^{lf[np.argmax(wf)]:.3f}; zeta_K({2*sigf}) = {zKf:.5e}; far NEG ~ {wf.max()*zKf:.4e}")
