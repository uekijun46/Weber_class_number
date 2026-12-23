"""Floating point estimate (not a proof) of the negative terms of Prop 5.4:
A_1 zeta_K(2 sigma_1) + A_2 zeta_K(2 sigma_2), with g evaluated on the saddle-point line by own numpy code
and zeta_K(s) = zeta(s) prod L(s, chi) by Hurwitz zeta (mpmath).  Point values on a grid in log10 y only,
so the estimate is expected to be slightly BELOW the rigorous upper bound of the table.  Printed, not asserted."""
import sys, re, os
import numpy as np
import mpmath as mp
from scipy.special import loggamma, digamma
from scipy.optimize import brentq
from fractions import Fraction as Fr
sys.path.insert(0, os.path.dirname(__file__))
from check_bounds import FIELDS, TABLE, RFILE, ROOT, psi_coeffs, _pf

mp.mp.dps = 20

def g_val(m, log_x):
    """g_N^psi(x) for x = exp(log_x), on the line through the saddle point."""
    p, n = FIELDS[m]; N = p ** n
    co = [float(c) for c in psi_coeffs(m)]
    a = N * np.log(np.pi) + log_x  # log(pi^N x)
    c = brentq(lambda s: N * digamma(s) - a, 1e-6, 200.0)
    def logF(t):
        z = c + 1j * t
        u = 2 * z - 0.5
        psi = sum(ck * u ** (2 * k) for k, ck in enumerate(co))
        return -z * a + np.log(4 * z - 1 + 0j) + np.log(psi + 0j) + N * loggamma(z)
    l0 = logF(np.array([0.0]))[0].real
    # width: second derivative N psi'(c)
    w = 1 / np.sqrt(N * float(mp.psi(1, c)))
    tmax = 12 * w + 2.0
    h = min(w / 40, 2e-3)
    ts = np.arange(0, tmax + h, h)
    if (len(ts) - 1) % 2: ts = np.append(ts, ts[-1] + h)
    vals = np.exp(logF(ts) - l0)
    wts = np.ones(len(ts)); wts[1:-1:2] = 4; wts[2:-1:2] = 2
    I = (h / 3) * np.sum(wts * vals)
    # g = 1/(2^N pi) Re int_0^inf ...
    return np.exp(l0 - N * np.log(2) - np.log(np.pi)) * I.real

def zetaK(m, s):
    p, n = FIELDS[m]; N = p ** n; M = p ** (n + 1)
    s = mp.mpf(s)
    gen = next(a for a in range(2, M) if all(pow(a, (p - 1) * N // r, M) != 1 for r in set(_pf((p - 1) * N))))
    dlog = {}
    x = 1
    for k in range((p - 1) * N):
        dlog[x] = k; x = x * gen % M
    hz = {b: mp.zeta(s, mp.mpf(b) / M) for b in range(1, M) if b % p}
    val = mp.zeta(s)
    for aa in range(1, N):
        L = mp.fsum(mp.expjpi(2 * mp.mpf(aa * dlog[b]) / N) * hz[b] for b in hz) / mp.mpf(M) ** s
        val *= L
    return mp.re(val)

if __name__ == '__main__':
    for m in [int(x) for x in sys.argv[1:]]:
        p, n = FIELDS[m]; N = p ** n
        e = sum((j + 1) * (p - 1) * p ** (j - 1) for j in range(1, n + 1)); logD = e * np.log(p)
        txt = open(os.path.join(ROOT, RFILE[m])).read()
        mm = re.search(r'NEG <= \[([0-9.e+]+) [^\]]*\] \(finite range, sigma = (\d+)/(\d+)\) \+ \[([0-9.e+]+) [^\]]*\] '
                       r'\(N >= 10\^([0-9.]+), sigma\' = (\d+)/(\d+)\)', txt)
        s1 = int(mm.group(2)) / int(mm.group(3)); far = float(mm.group(5)); s2 = int(mm.group(6)) / int(mm.group(7))
        Y0 = TABLE[m][0]
        best = (-1e300, None)
        for L10 in np.arange(np.log10(Y0), far, 1 / 32):
            gv = g_val(m, 2 * L10 * np.log(10) - logD)
            if gv < 0:
                wv = np.log10(-gv) + 2 * s1 * L10
                if wv > best[0]: best = (wv, L10)
        # refine
        L = best[1]
        for L10 in np.arange(L - 1 / 32, L + 1 / 32, 1 / 512):
            gv = g_val(m, 2 * L10 * np.log(10) - logD)
            if gv < 0:
                wv = np.log10(-gv) + 2 * s1 * L10
                if wv > best[0]: best = (wv, L10)
        bestfar = -1e300
        for L10 in np.arange(far, far + 20, 1 / 8):
            gv = g_val(m, 2 * L10 * np.log(10) - logD)
            if gv < 0: bestfar = max(bestfar, np.log10(-gv) + 2 * s2 * L10)
        z1 = zetaK(m, 2 * s1); z2 = zetaK(m, 2 * s2)
        A1z = mp.mpf(10) ** best[0] * z1
        A2z = (mp.mpf(10) ** bestfar * z2) if bestfar > -1e299 else 0
        print(f"m={m}: sigma1={s1}, sigma2={s2}, far=10^{far}; max point value of -g y^(2 sigma1) = 10^{best[0]:.4f} at "
              f"log10 y = {best[1]:.4f}; zeta_K(2 sigma1) = {mp.nstr(z1, 10)}, zeta_K(2 sigma2) = {mp.nstr(z2, 10)}")
        print(f"   estimate A1 zeta = {mp.nstr(A1z, 6)} (record finite part {mm.group(1)}), "
              f"A2 zeta (points in [far, far*1e20]) = {mp.nstr(A2z, 6)} (record {mm.group(4)}); table NEG <= {TABLE[m][2]}")
        sys.stdout.flush()
