#!/usr/bin/env python3
"""Audit of paper/lindiv.tex, Table 1: the heuristic sum  sum_l sum_{n>=n0} (phi(p^n)/d) l^(-2d),  d = order of l mod p^n,
and the exact form  -log prod_{k>=2} (1 - l^(-dk))^(phi(p^n)/d)  (Miller's form of the Cohen-Lenstra heuristic).
Floating point; numerical values only.  usage: heuristic.py p X n0"""
import sys, math
import numpy as np
import gmpy2

def primes_below(X):
    sieve = np.ones(X // 2, dtype=bool); sieve[0] = False          # index i <-> 2i+1
    for i in range(1, (int(X ** 0.5) + 1) // 2 + 1):
        if sieve[i]:
            q = 2 * i + 1
            sieve[q * q // 2::q] = False
    pr = 2 * np.nonzero(sieve)[0] + 1
    return np.concatenate(([2], pr[pr < X]))

def sf(p, l):
    f = 1
    while pow(l, f, p) != 1: f += 1
    s = 1
    while pow(l, f, p ** (s + 1)) == 1: s += 1
    return s, f

def terms(p, l, s, f, n0, nmax_extra=3):
    """list of (n, simple term, exact term) for n0 <= n <= max(s, n0) + nmax_extra, skipping negligible ones"""
    out = []
    ll = math.log(l)
    for n in range(n0, max(s, n0) + nmax_extra + 1):
        d = f * p ** max(0, n - s)
        if 2 * d * ll > 200: break
        phi = (p - 1) * p ** (n - 1)
        q = math.exp(-d * ll)
        simple = phi / d * q * q
        exact = -(phi / d) * sum(math.log1p(-q ** k) for k in range(2, 60))
        out.append((n, simple, exact))
    return out

def main(p, X, n0):
    pr = primes_below(X)
    pr = pr[pr != p]
    # s >= 2 iff l^(p-1) = 1 mod p^2 ; vectorised filter, then exact (s, f) in Python for the candidates
    r = pr % (p * p); acc = np.ones_like(r)
    for _ in range(p - 1): acc = acc * r % (p * p)
    cand = pr[(acc == 1)]                                            # primes with s >= 2; a prime with s = 1 has d >= p at every layer n >= 2,
    # so its terms are < phi(p^n) l^(-2p), negligible for l >= 5000; all l < 5000 are examined below
    # primes with s = 1 only contribute at layers n >= 2 with d >= f p; include them all when n0 <= 2, and all l < 5000 always
    small = pr[pr < 5000]
    todo = np.union1d(cand, small)
    tot_s = tot_e = 0.0; top = []; bysf = {}
    for l in todo.tolist():
        s, f = sf(p, l)
        for n, a, b in terms(p, l, s, f, n0):
            tot_s += a; tot_e += b
            top.append((a, l, n, s, f))
    top.sort(reverse=True)
    print(f"p={p} X={X:.0e} layers n>={n0}: primes below X (l != p): {len(pr)}; examined {len(todo)}")
    print(f"  sum over l<X, simple form  sum (phi/d) l^(-2d)      = {tot_s:.4e}")
    print(f"  sum over l<X, exact form   -log prod (1-l^(-dk))^.. = {tot_e:.4e}")
    print("  largest terms (term, l, n, s, f):", [(f"{a:.2e}", l, n, s, f) for a, l, n, s, f in top[:6]])
    # tail l >= X: only d = 1 matters (l = 1 mod p^n).  Exact for X <= l < 10X, integral beyond.
    tail_exact = 0.0; tail_int = 0.0; per_layer = []
    li = lambda Y: 1.0 / (Y * math.log(Y)) * (1 - 1 / math.log(Y) + 2 / math.log(Y) ** 2)   # int_Y^inf dt/(t^2 log t), asymptotic
    n = n0
    while p ** n < 10 ** 14:
        q = p ** n; phi = (p - 1) * p ** (n - 1); t = 0.0
        k0 = (X - 1) // q + 1
        k = k0 + (k0 % 2)                                            # l = 1 + q k must be odd, so k even
        while 1 + q * k < 10 * X:
            l = 1 + q * k
            if gmpy2.is_prime(l): t += phi / (l * l)
            k += 2
        beyond = li(max(10 * X, 2 * q)) if q < 10 * X else phi / q * 0.411 / (q * math.log(2 * q)) * (q / phi)
        per_layer.append((n, t, beyond)); tail_exact += t; tail_int += beyond
        n += 1
    print(f"  tail l>=X, d=1 classes: exact part X<=l<10X = {tail_exact:.3e}, estimate of the rest = {tail_int:.3e}, total ~ {tail_exact+tail_int:.3e}")
    print(f"  for comparison: int_X^inf dt/(t^2 log t) ~ {li(X):.3e} per layer with p^n << X; number of layers with p^n < X: {sum(1 for n, _, _ in per_layer if p**n < X)}")
    print("  per layer (n, exact X..10X, rest):", [(n, f"{a:.2e}", f"{b:.2e}") for n, a, b in per_layer[:10]])

if __name__ == "__main__":
    main(int(sys.argv[1]), int(float(sys.argv[2])), int(sys.argv[3]))
