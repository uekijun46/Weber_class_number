# independent check of R psi(1) = 4 sum_a g^psi(N a^2/D) for k_p with h = 1 (p = 3, 5): sum over all ideals,
# = 2^{-n} (1/2 pi i) int_{(c)} (pi^n/D)^{-z} P(z) Gamma(z)^n zeta_K(2z) dz,  c > 1/2.
import sys, mpmath as mp
from fractions import Fraction as Fr
mp.mp.dps = 20
p = int(sys.argv[1]); acoef = [Fr(x) for x in sys.argv[2].split(',')]; c = mp.mpf(sys.argv[3])
m = p*p; n = p
g = next(a for a in range(2, m) if a % p and all(pow(a, (p*(p-1))//r, m) != 1 for r in (2, 3, 5, 7, 11, 13) if (p*(p-1)) % r == 0))
ind = {}; x = 1
for k in range(p*(p-1)): ind[x] = k; x = x*g % m
def zetaK(s):
    v = mp.zeta(s)
    for j in range(1, p):
        v *= sum(mp.expjpi(mp.mpf(2*j*ind[a])/p)*mp.zeta(s, mp.mpf(a)/m) for a in ind)/mp.power(m, s)
    return v
def L1(j):
    return -sum(mp.expjpi(mp.mpf(2*j*ind[a])/p)*mp.digamma(mp.mpf(a)/m) for a in ind)/m
rK = mp.re(mp.fprod(L1(j) for j in range(1, p)))
D = mp.mpf(p)**(2*(p-1))
hR = mp.sqrt(D)*rK/2**(n-1)
psi1 = sum(a*Fr(1, 4)**k for k, a in enumerate(acoef))
def P(z):
    u = 2*z - mp.mpf(1)/2
    return (4*z-1)*sum(mp.mpf(a.numerator)/a.denominator*u**(2*k) for k, a in enumerate(acoef))
f = lambda t: mp.re((mp.pi**n/D)**(-(c+1j*t)) * P(c+1j*t) * mp.gamma(c+1j*t)**n * zetaK(2*(c+1j*t)))
I = mp.quad(f, [0, 0.5, 1, 2, 4, 8, 16])/(mp.pi*2**n)
print(f"p={p}: hR = {mp.nstr(hR, 15)} (h=1 so R=hR);  4*sum g / psi(1) = {mp.nstr(4*I/ (mp.mpf(psi1.numerator)/psi1.denominator), 15)}")
