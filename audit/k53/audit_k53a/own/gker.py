# independent: g^psi(N^2/D) by direct quadrature on Re z = c (saddle), mpmath; P(z) = (4z-1) psi(2z), psi in u=s-1/2
import mpmath as mp
from fractions import Fraction as Fr
def Pz(acoef, z):
    u = 2*z - mp.mpf(1)/2
    return (4*z-1)*sum(mp.mpf(a.numerator)/a.denominator * u**(2*k) for k,a in enumerate(acoef))
def g(p, acoef, ell, dps=60, c=None):
    mp.mp.dps = dps
    n = p; logD = 2*(p-1)*mp.log(p)
    Lam = n*mp.log(mp.pi) + 2*ell - logD
    if c is None:
        F = lambda c: n*mp.digamma(c) - Lam
        if F(mp.mpf('0.05')) >= 0: c = mp.mpf('0.05')
        else:
            lo, hi = mp.mpf('0.05'), mp.mpf(1)
            while F(hi) < 0: hi *= 2
            for _ in range(60):
                mid = (lo+hi)/2
                if F(mid) < 0: lo = mid
                else: hi = mid
            c = (lo+hi)/2
    f = lambda t: mp.re(mp.exp(-(c+1j*t)*Lam + n*mp.loggamma(c+1j*t)) * Pz(acoef, c+1j*t))
    pts = [0] + [mp.mpf(k)/8 for k in range(1, 81)]
    I = mp.quad(f, pts)
    return I/(mp.pi*2**n), c
if __name__ == '__main__':
    import sys
    p = int(sys.argv[1]); acoef = [Fr(x) for x in sys.argv[2].split(',')]
    for l10 in sys.argv[3:]:
        ell = mp.mpf(l10)*mp.log(10)
        v, c = g(p, acoef, ell)
        print(l10, mp.nstr(v, 15), 'c=', mp.nstr(c, 5))
