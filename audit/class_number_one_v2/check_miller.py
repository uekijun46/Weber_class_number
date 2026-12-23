"""Floating point recomputation (not a proof) of Table 3 for m = 23 and m = 7^2: I(c), the sum over S, B, and
2c sqrt(pi)/(dB).  S: all split primes < 5e7 (k_23, own sieve); S_7 = {19} and the 29834 primes of
relations/cert_k7_2.txt (k_{7^2}).  Printed, not asserted."""
import os, numpy as np, mpmath as mp
mp.mp.dps = 30
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
def I(c):
    F = lambda x: mp.exp(-(x / c) ** 2) / mp.cosh(x / 2)
    f = lambda x: (1 - F(x)) / 2 * (1 / mp.sinh(x / 2) + 1 / mp.cosh(x / 2))
    return mp.quad(f, [0, 1, 5, 20, c, 3 * c, 10 * c, mp.inf])
def S(primes, c):
    tot = 0.0
    for q in primes:
        lq = np.log(q); k = 1
        while True:
            x = k * lq
            t = lq / q ** (k / 2) * np.exp(-(x / c) ** 2) / np.cosh(x / 2)
            if t < 1e-30: break
            tot += t; k += 1
    return tot
def sieve(n):
    s = np.ones(n, dtype=bool); s[:2] = False
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]: s[i * i::i] = False
    return np.nonzero(s)[0]
const = float(mp.pi / 2 + mp.euler + mp.log(8 * mp.pi))
for m, p, n, c, rd_claim, I_claim, B_claim, h_claim in [(23, 23, 1, 60, '5.9983367610', '1.2660224223', '0.3068684', '30.1354'),
                                                     (49, 7, 2, 80, '5.4803183790', '1.2651137825', '0.0380603', '152.0639')]:
    M = p ** (n + 1); N = p ** n
    e = sum((j + 1) * (p - 1) * p ** (j - 1) for j in range(1, n + 1))
    lrd = e / N * np.log(p)
    if m == 23:
        P = [int(q) for q in sieve(5 * 10 ** 7) if q != p and pow(int(q), p - 1, M) == 1]
    else:
        P = [19] + [int(l.split('|')[0]) for l in open(os.path.join(ROOT, 'relations/cert_k7_2.txt'))
                    if l.strip() and not l.startswith('#') and not l.startswith('L ')]
    Ic = float(I(c)); s = S(P, c)
    B = const - lrd - Ic + 2 * s
    h = 2 * c * np.sqrt(np.pi) / (N * B)
    print(f"m={m}: |S| = {len(P)}, I(c) = {Ic:.10f} (table <= {I_claim}), B = {B:.7f} (table >= {B_claim}), "
          f"h < {h:.4f} (table {h_claim})")
