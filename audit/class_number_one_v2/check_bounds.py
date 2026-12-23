"""Independent floating point recomputation (not a proof) of the quantities of Table 4:
 hR (from the logarithms of the conjugates of pi, Lemma 6.1 + class number formula; cf. (2.1)),
 G_M^psi by formula (5.2) with own numpy code on two lines Re z = c,
 and the bound psi(1) hR / (4 (G - NEG)) with the rounded table entries.
Does not use kernel2/.  Printed, not asserted."""
import sys, os, re
import numpy as np
import mpmath as mp
from scipy.special import loggamma
from fractions import Fraction as Fr

mp.mp.dps = 30
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))

FIELDS = {31: (31, 1), 37: (37, 1), 41: (41, 1), 43: (43, 1), 47: (47, 1), 53: (53, 1), 59: (59, 1), 125: (5, 3)}
TABLE = {  # Y0, G >=, NEG <=, h <
    31: (1000849, '3.4715515e31', '2.5855e28', '444.9206'),
    37: (347609, '9.8147454e39', '2.5624e37', '10656.72'),
    41: (597133, '1.4432763e46', '6.0749e43', '65647.61'),
    43: (359129, '3.3498195e50', '6.5812e47', '66467.43'),
    47: (1000793, '1.6690547e57', '1.8346e54', '144939.68'),
    53: (1000003, '3.1551672e62', '6.9888e60', '7.7426e9'),
    59: (1001023, '2.3207074e73', '1.0733e72', '7.6823020e10'),
    125: (10002943, '6.1938047e114', '4.6306e106', '9.5691e9'),
}
TFILE = {31: 'first_layers/k31_1/span_primes.txt', 37: 'relations/k37_1/span_primes.txt',
         41: 'relations/k41_1/span_primes.txt', 43: 'relations/k43_1/span_primes.txt',
         47: 'relations/k47_1/span_primes2.txt'}
RFILE = {31: 'kernel2/out/R_k31_psi1.txt', 37: 'kernel2/out/R_k37_psi1.txt', 41: 'kernel2/out/R_k41_psi1.txt',
         43: 'kernel2/out/R_k43_psi1.txt', 47: 'kernel2/out/R_k47_psi1.txt', 53: 'kernel2/out/R_k53_1e6_deg4.txt',
         59: 'kernel2/out/R_k59_1e6_deg4.txt', 125: 'k125/kernel2/out/R_k125_1e7_deg12.txt'}

def psi_coeffs(m):  # coefficients of psi in powers of u^2, u = s - 1/2
    if m <= 47:
        return [Fr(1)]
    if m in (53, 59):
        return [Fr(156567, 2500000), Fr(398679, 100000), Fr(-2373, 2500)]
    return [Fr(183881567, 1250000), Fr(-1195938079, 500000), Fr(853604753, 50000), Fr(-6857090559, 100000),
            Fr(102518291, 625), Fr(-1113212989, 5000), Fr(1350178311, 10000)]

def primes_upto(n):
    s = np.ones(n + 1, dtype=bool); s[:2] = False
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]: s[i * i::i] = False
    return np.nonzero(s)[0]

def residue_degree(q, p, n):
    M = p ** (n + 1); N = p ** n
    # order of q in (Z/M)^x / H, H = elements of order dividing p-1
    x = pow(q, p - 1, M)  # image in the p-part, a cyclic group of order N
    f = 1
    y = x
    while y != 1:
        y = y * x % M; f += 1
    return f

def hR(p, n):
    M = p ** (n + 1); N = p ** n
    g = next(a for a in range(2, M) if all(pow(a, (p - 1) * p ** n // r, M) != 1 for r in set(_pf((p - 1) * p ** n))))
    H = [pow(g, N * k, M) for k in range(p - 1)]
    l = [mp.fsum(mp.log(abs(2 * mp.sin(mp.pi * (pow(g, k, M) * h % M) / M))) for h in H) for k in range(N)]
    prod = mp.mpf(1)
    for a in range(1, N):
        S = mp.fsum(mp.expjpi(2 * mp.mpf(a * k) / N) * l[k] for k in range(N))
        prod *= abs(S)
    return prod / mp.mpf(2) ** (N - 1)

def _pf(x):
    out, d = [], 2
    while d * d <= x:
        while x % d == 0: out.append(d); x //= d
        d += 1
    if x > 1: out.append(x)
    return out

def ideal_set(m):
    """Return lists (norm, multiplicity) of the prime ideals of P, as in the proof of Prop 5.6."""
    p, n = FIELDS[m]; N = p ** n; M = p ** (n + 1)
    items = [(float(p), 1)]
    if m in TFILE:
        T = [int(x) for x in open(os.path.join(ROOT, TFILE[m])) if x.strip() and not x.startswith('#')]
    else:
        lim = 10 ** 6 if m in (53, 59) else 10 ** 7
        T = [int(q) for q in primes_upto(lim) if q != p and pow(int(q), p - 1, M) == 1]
    for q in T:
        items.append((float(q), N))
    nsplit = len(T)
    cnt = {}
    if n == 1:
        for q in primes_upto(1999):
            q = int(q)
            if q != p and pow(q, p - 1, M) != 1:
                items.append((float(q) ** N if q ** N < 1e300 else np.inf, 1)); cnt[N] = cnt.get(N, 0) + 1
    else:  # m = 125
        for q in primes_upto(10 ** 5):
            q = int(q)
            if q == p: continue
            f = residue_degree(q, p, n)
            if f == 5 and q < 10 ** 5 or f == 25 and q < 10 ** 4 or f == 125 and q < 2000:
                items.append((float(q) ** f if f * np.log10(q) < 300 else np.inf, N // f)); cnt[f] = cnt.get(f, 0) + 1
    return items, nsplit, cnt

def G_M(m, c, items, tmax=None, h=2e-4):
    p, n = FIELDS[m]; N = p ** n
    e = sum((j + 1) * (p - 1) * p ** (j - 1) for j in range(1, n + 1))
    logD = e * np.log(p)
    A = N * np.log(np.pi) - logD  # log(pi^N / D)
    co = [float(x) for x in psi_coeffs(m)]
    def logF(t):
        z = c + 1j * t
        u = 2 * z - 0.5
        psi = sum(ck * u ** (2 * k) for k, ck in enumerate(co))
        val = -z * A + np.log(4 * z - 1 + 0j) + np.log(psi + 0j) + N * loggamma(z)
        for norm, mult in items:
            if np.isfinite(norm):
                val = val - mult * np.log(1 - norm ** (-2 * z))
        return val
    # find tmax where |F| has decayed by 1e-18
    l0 = logF(np.array([0.0]))[0].real
    if tmax is None:
        tmax = 0.5
        while logF(np.array([tmax]))[0].real > l0 - 45:
            tmax *= 1.3
    ts = np.arange(0, tmax + h, h)
    total = 0j
    # Simpson in chunks
    nseg = len(ts) - 1
    if nseg % 2: ts = np.append(ts, ts[-1] + h); nseg += 1
    vals = np.empty(len(ts), dtype=complex)
    for i in range(0, len(ts), 20000):
        vals[i:i + 20000] = np.exp(logF(ts[i:i + 20000]) - l0)
    w = np.ones(len(ts)); w[1:-1:2] = 4; w[2:-1:2] = 2
    I = (h / 3) * np.sum(w * vals)
    # G = 1/(2^N pi) Re int ; with scale exp(l0)
    logG = l0 + np.log(I.real) - N * np.log(2) - np.log(np.pi)
    return logG / np.log(10), tmax

if __name__ == '__main__':
    which = [int(x) for x in sys.argv[1:]] or list(FIELDS)
    for m in which:
        p, n = FIELDS[m]
        txt = open(os.path.join(ROOT, RFILE[m])).read()
        hr_rec = re.search(r'hR = \[([0-9.e+]+)', txt).group(1)
        G_rec = re.search(r'G_M\^psi = \[([0-9.e+]+)', txt).group(1)
        c_rec = float(re.search(r'line c = ([0-9.]+)', txt).group(1))
        hr = hR(p, n)
        print(f"m={m}: hR = {mp.nstr(hr, 15)}, record {hr_rec}, rel. diff {mp.nstr(abs(hr / mp.mpf(hr_rec) - 1), 3)}")
        items, nsplit, cnt = ideal_set(m)
        print(f"   P: {nsplit} split primes, other primes by residue degree {cnt}")
        for c in (c_rec, c_rec + 0.04):
            lg, tm = G_M(m, c, items)
            print(f"   G_M on line c={c:.4f}: {mp.nstr(mp.mpf(10) ** lg, 12)} (t up to {tm:.2f}); record {G_rec}")
        Y0, G, NEG, hb = TABLE[m]
        ps1 = float(sum(psi_coeffs(m)[k] * Fr(1, 4) ** k for k in range(len(psi_coeffs(m)))))
        val = ps1 * hr / (4 * (mp.mpf(G) - mp.mpf(NEG)))
        print(f"   psi(1) hR / (4 (G_table - NEG_table)) = {mp.nstr(val, 12)}; table h < {hb}")
        sys.stdout.flush()
