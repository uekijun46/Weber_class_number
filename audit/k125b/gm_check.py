# independent G_M^psi and g^psi(N^2/D) for k_{5^3} (mpmath + numpy), psi from R_k125_1e7_deg12.txt
import sys, re, math
import numpy as np, mpmath as mp
from fractions import Fraction as Fr
mp.mp.dps = 30
txt = open('/home/claude/weber_class_number/k125/kernel2/out/R_k125_1e7_deg12.txt').read()
Pline = re.search(r"coefficients: \[(.*?)\]", txt).group(1)
P = [Fr(s.strip().strip("'")) for s in Pline.split(',')]
# rebuild P from psi independently: psi(u) coefficients
ps = re.findall(r"\((-?\d+/\d+)\)u\^(\d+)", txt)
a = {int(e)//2: Fr(c) for c, e in ps}
# P(z) = (4z-1) psi(2z), u = 2z - 1/2 -> P(z) = 2u psi(u); evaluate via u directly
def Pz(z):
    u = 2*z - mp.mpf(1)/2
    return 2*u*sum(mp.mpf(a[k].numerator)/a[k].denominator * u**(2*k) for k in a)
# cross-check the printed P coefficients
for zz in (mp.mpf('0.3'), mp.mpc('0.4', '0.7')):
    v1 = Pz(zz); v2 = sum(mp.mpf(c.numerator)/c.denominator * zz**i for i, c in enumerate(P))
    print('P check', mp.nstr(abs(v1 - v2)/abs(v1), 5))
n = 125; logD = 468*mp.log(5)
# monoid generators (sieve independently)
Y, Q5, Q25, QI = 10**7, 10**5, 10**4, 2000
s = np.ones(Y+1, dtype=bool); s[:2] = False
for i in range(2, int(Y**0.5)+1):
    if s[i]: s[i*i::i] = False
pr = np.nonzero(s)[0]
def f_of(q):
    # residue degree in K = order of q in (Z/625)^x / mu_4
    x = pow(q, 4, 625); f = 1
    while x != 1: x = pow(x, 1, 625) * pow(q, 4, 625) % 625; f += 1
    return f
gens = []
cnt = {1:0, 5:0, 25:0, 125:0}
for q in pr:
    q = int(q)
    if q == 5: continue
    f = f_of(q)
    if f == 1 and q < Y: gens.append((math.log(q), 125)); cnt[1] += 1
    elif f == 5 and q < Q5: gens.append((5*math.log(q), 25)); cnt[5] += 1
    elif f == 25 and q < Q25: gens.append((25*math.log(q), 5)); cnt[25] += 1
    elif f == 125 and q < QI: gens.append((125*math.log(q), 1)); cnt[125] += 1
gens.append((math.log(5), 1))
print('counts', cnt)
Lg = np.array([g[0] for g in gens]); Mg = np.array([g[1] for g in gens], dtype=float)
def logE(z):
    zc = complex(z)
    return -np.sum(Mg*np.log1p(-np.exp(-2*zc*Lg)))
lpd = n*mp.log(mp.pi) - logD
def integrand(t, c, euler=True, lam=None):
    z = mp.mpc(c, t)
    if euler:
        v = mp.exp(-z*lpd + n*mp.loggamma(z) + mp.mpc(logE(z)))
    else:
        v = mp.exp(-z*lam + n*mp.loggamma(z))
    return (v*Pz(z)).real
c = mp.mpf(sys.argv[1]) if len(sys.argv) > 1 else mp.mpf('0.42')
pts = [mp.mpf(i)/40 for i in range(0, 121)]
I = mp.quad(lambda t: integrand(t, c), pts)
G = I/(mp.mpf(2)**n*mp.pi)
print('c =', c, ' G_M =', mp.nstr(G, 15))
# g^psi at a few N: g = 2^-n (1/pi) Re int_0^oo (pi^n N^2/D)^{-z} P Gamma^n dt
for l10 in (8, 12, 17.796, 25, 40):
    ell = mp.mpf(l10)*mp.log(10)
    lam = n*mp.log(mp.pi) + 2*ell - logD
    # saddle-ish c
    cc = mp.findroot(lambda x: n*mp.digamma(x) - lam, 0.5) if lam > n*mp.digamma(0.05) else mp.mpf('0.05')
    cc = max(cc, mp.mpf('0.05'))
    I = mp.quad(lambda t: integrand(t, cc, euler=False, lam=lam), [mp.mpf(i)/40 for i in range(0, 161)])
    print('log10 N =', l10, ' c =', mp.nstr(cc, 6), ' g =', mp.nstr(I/(mp.mpf(2)**n*mp.pi), 15))
