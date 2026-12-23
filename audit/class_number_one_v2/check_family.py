"""Numerical check (floating point, not a proof) of Prop 5.3:
   psi(1) R(L) = 4 * sum over nonzero principal ideals a of g_d^psi(N(a)^2 / D_L),
for small totally real fields with class number 1, roots of unity +-1 and principal different:
Q(sqrt 5), k_3 = Q(zeta_9)^+, k_5, k_7 (first layers, conductor p^2).  The counts of ideals of norm n are the
Dirichlet coefficients of zeta(s) prod_chi L(s, chi).  g is computed by mpmath quadrature on Re z = c.
Printed, not asserted."""
import mpmath as mp
from fractions import Fraction as Fr

mp.mp.dps = 25

import numpy as np
from scipy.special import loggamma, digamma
from scipy.optimize import brentq

def g(d, psi, y):
    """g_d^psi(y) by Simpson's rule on the line Re z = c through the saddle point (numpy, double precision)."""
    psi = [float(x) for x in psi]
    a = float(mp.log(mp.pi ** d * y))
    c = brentq(lambda s: d * digamma(s) - a, 1e-6, 1e8)
    def logF(t):
        z = c + 1j * t
        u = 2 * z - 0.5
        ps = sum(ck * u ** (2 * k) for k, ck in enumerate(psi))
        return -z * a + np.log(4 * z - 1 + 0j) + np.log(ps + 0j) + d * loggamma(z)
    l0 = logF(np.array([0.0]))[0].real
    w = 1 / np.sqrt(d * float(mp.psi(1, c)))
    tmax = 40 * w + 10.0
    h = min(w / 60, 2e-3)
    ts = np.arange(0, tmax + h, h)
    if (len(ts) - 1) % 2: ts = np.append(ts, ts[-1] + h)
    vals = np.exp(logF(ts) - l0)
    wts = np.ones(len(ts)); wts[1:-1:2] = 4; wts[2:-1:2] = 2
    I = (h / 3) * np.sum(wts * vals)
    return mp.mpf(float(np.exp(l0 - d * np.log(2) - np.log(np.pi)) * I.real))

def field_data(kind):
    """Return (d, D, hR (=R since h=1), list a(n) for n <= nmax)."""
    if kind == 'sqrt5':
        d, D = 2, 5
        R = mp.log((1 + mp.sqrt(5)) / 2)
        chis = [lambda n: [0, 1, -1, -1, 1][n % 5]]
        return d, D, R, chis
    p = kind
    M = p * p; N = p
    gen = next(a for a in range(2, M) if all(pow(a, (p - 1) * p // r, M) != 1 for r in {2, 3, 5, 7, p} if ((p - 1) * p) % r == 0))
    dlog = {}; x = 1
    for k in range((p - 1) * p):
        dlog[x] = k; x = x * gen % M
    chis = []
    for aa in range(1, N):
        chis.append((lambda aa: (lambda n: 0 if n % p == 0 else mp.expjpi(2 * mp.mpf(aa * dlog[n % M]) / N)))(aa))
    e = 2 * (p - 1)
    D = p ** e
    # R from hR with h = 1 (class number formula via cyclotomic units, as in check_bounds.hR)
    H = [pow(gen, N * k, M) for k in range(p - 1)]
    l = [mp.fsum(mp.log(abs(2 * mp.sin(mp.pi * (pow(gen, k, M) * h % M) / M))) for h in H) for k in range(N)]
    prod = mp.mpf(1)
    for aa in range(1, N):
        prod *= abs(mp.fsum(mp.expjpi(2 * mp.mpf(aa * k) / N) * l[k] for k in range(N)))
    R = prod / 2 ** (N - 1)
    return N, D, R, chis

def coeffs(chis, nmax):
    a = [0] * (nmax + 1)
    for n in range(1, nmax + 1): a[n] = 1
    for chi in chis:
        b = [0] * (nmax + 1)
        vals = [0] + [chi(k) for k in range(1, nmax + 1)]
        for i in range(1, nmax + 1):
            if a[i] == 0: continue
            for j in range(1, nmax // i + 1):
                b[i * j] += a[i] * vals[j]
        a = b
    return [mp.re(x) for x in a]

PSIS = {'psi=1': [Fr(1)], 'psi4': [Fr(156567, 2500000), Fr(398679, 100000), Fr(-2373, 2500)],
        'psi=1+3u^2-5u^4': [Fr(1), Fr(3), Fr(-5)]}

for kind, nmax in [("sqrt5", 60), (3, 3000), (5, 9000), (7, 40000)]:
    d, D, R, chis = field_data(kind)
    a = coeffs(chis, nmax)
    for name, psi in PSIS.items():
        psi_f = [mp.mpf(x.numerator) / x.denominator for x in psi]
        psi1 = sum(ck * mp.mpf(1) / 4 ** k for k, ck in enumerate(psi_f))
        S = mp.mpf(0); last = None
        for n in range(1, nmax + 1):
            if a[n] == 0: continue
            gv = g(d, psi_f, mp.mpf(n) ** 2 / D)
            S += a[n] * gv; last = (n, gv)
        lhs = psi1 * R; rhs = 4 * S
        print(f"field {kind} (d={d}, D={D}) {name}: psi(1)R = {mp.nstr(lhs, 15)}, 4*sum = {mp.nstr(rhs, 15)}, "
              f"rel.diff {mp.nstr(abs(rhs / lhs - 1), 3)}; last term n={last[0]} g={mp.nstr(last[1], 3)}")
