#!/usr/bin/env python3
"""Audit of paper/lindiv.tex, Table 2 and Sections 6.3, 6.4: numbers that can be recomputed from the definitions alone
(numbers of primes, numbers of layers below n_p(l), primes needing Theorem 4.4, the two congruence classes).
Exact integer arithmetic.  The split of the layers of p = 5, 7, l >= 10^6 into unit certificates and configurations depends on
the search and is not recomputed here; only the total  sum (n_p(l) - 1)  is."""
import numpy as np, gmpy2, sys
from gmpy2 import isqrt, iroot

def primes_below(X):
    sieve = np.ones(X // 2, dtype=bool); sieve[0] = False
    for i in range(1, (int(X ** 0.5) + 1) // 2 + 1):
        if sieve[i]:
            q = 2 * i + 1
            sieve[q * q // 2::q] = False
    pr = 2 * np.nonzero(sieve)[0] + 1
    return pr[pr < X]                      # odd primes

def s_array(p, pr):
    """f and s for every odd prime in pr (pr must not contain p)"""
    f = np.zeros(len(pr), dtype=np.int64); r = pr % p; acc = np.ones_like(r)
    for k in range(1, p):
        acc = acc * r % p
        f[(f == 0) & (acc == 1)] = k
    r2 = pr % (p * p); acc = np.ones_like(r2)
    for _ in range(p - 1): acc = acc * r2 % (p * p)
    s = np.ones(len(pr), dtype=np.int64)
    idx = np.nonzero(acc == 1)[0]
    for i in idx.tolist():
        l = int(pr[i]); ff = int(f[i]); k = 2
        while pow(l, ff, p ** (k + 1)) == 1: k += 1
        s[i] = k
    return s, f

def thresholds(p, s, nmax=90):
    """(n_start, list L) with: n_p(l) = n_start + (number of entries of L that are < l), given s"""
    out = []
    if p == 5:
        n0 = 2 * s
        for n in range(n0, nmax):
            N = n - s + 1
            out.append(int(isqrt((5 ** N - 4) ** 2 // (8 * 5 ** (n + 1)))) if 5 ** N > 4 else 0)
    elif p == 7:
        n0 = 3 * s - 1
        for n in range(n0, nmax): out.append(int(isqrt(100 * 7 ** (n + 1 - 3 * s) // 36481)))
    else:
        cst = 1621 if p == 11 else 1573
        n0 = 5 * s - 1
        for n in range(n0, nmax): out.append(int(iroot(10 ** 8 * p ** (n + 1 - 5 * s) // cst ** 4, 4)[0]))
    return n0, out

def np_array(p, pr, s):
    res = np.zeros(len(pr), dtype=np.int64)
    for sv in np.unique(s).tolist():
        n0, L = thresholds(p, sv)
        if any(L[i] > L[i + 1] for i in range(len(L) - 1)): raise RuntimeError("thresholds not monotone")
        m = s == sv
        res[m] = n0 + np.searchsorted(np.array(L, dtype=object).astype(np.float64) if max(L) > 2**62 else np.array(L), pr[m], side="left")
    return res

def direct_np(p, l, s):                    # definition, for spot checks
    if p == 5:
        n = 2 * s
        while not (8 * l * l * 5 ** (n + 1) <= (5 ** (n - s + 1) - 4) ** 2): n += 1
        return n
    if p == 7:
        n = 3 * s - 1
        while not 100 * 7 ** (n + 1 - 3 * s) >= 36481 * l * l: n += 1
        return n
    cst = 1621 if p == 11 else 1573
    n = 5 * s - 1
    while not 10 ** 8 * p ** (n + 1 - 5 * s) >= cst ** 4 * l ** 4: n += 1
    return n

XMAX = int(float(sys.argv[1])) if len(sys.argv) > 1 else 10 ** 8
allpr = primes_below(max(XMAX, 220_000_000) if XMAX >= 10**8 else XMAX)
print("odd primes below 10^6, in [10^6,10^7), in [10^7,10^8):",
      int((allpr < 10**6).sum()), int(((allpr >= 10**6) & (allpr < 10**7)).sum()), int(((allpr >= 10**7) & (allpr < 10**8)).sum()))
rng = np.random.default_rng(1)
for p, X in ((5, 10**8), (7, 10**8), (11, 10**7), (13, 10**7)):
    X = min(X, XMAX)
    pr = allpr[(allpr < X) & (allpr != p)]
    s, f = s_array(p, pr); npv = np_array(p, pr, s)
    for i in rng.integers(0, len(pr), 2000).tolist():           # spot check against the definition
        if direct_np(p, int(pr[i]), int(s[i])) != int(npv[i]): raise RuntimeError("n_p mismatch")
    for i in np.nonzero(s >= 4)[0].tolist():
        if direct_np(p, int(pr[i]), int(s[i])) != int(npv[i]): raise RuntimeError("n_p mismatch (large s)")
    for lo, hi in ((3, 10**6), (10**6, 10**7), (10**7, 10**8)):
        if hi > X: continue
        m = (pr >= lo) & (pr < hi)
        line = f"p={p} [{lo:.0e},{hi:.0e}): primes {int(m.sum())}, layers below n_p: {int((npv[m]-1).sum())}, max n_p {int(npv[m].max())}, max s {int(s[m].max())}"
        if p == 5:
            need = m & (pr - 1 <= 5 ** s.astype(object) * (5 ** s.astype(object) - 1))
            line += f", primes with l-1 <= 5^s(5^s-1): {int(need.sum())}"
        print(line)
    if p == 5 and XMAX >= 10**8:
        q = allpr[(allpr > 10**6) & (allpr < 220_000_000) & (allpr % 25 == 24) & (allpr % 125 != 124)]
        s2, f2 = s_array(5, q)
        if not ((s2 == 2).all() and (f2 == 2).all()): raise RuntimeError("class (2,2)")
        n2 = np_array(5, q, s2)
        print(f"p=5 class (s,f)=(2,2), 10^6<l<2.2e8: primes {len(q)} (below 1.955e8: {int((q<195_500_000).sum())}), layers {int((n2-1).sum())}, max n_5 {int(n2.max())};"
              f" of them l>=10^8: {int((q>=10**8).sum())} primes, l in [1e8, G=195446486]: {int(((q>=10**8)&(q<=195446486)).sum())}")
        q0 = allpr[(allpr < 10**6) & (allpr % 25 == 24) & (allpr % 125 != 124)]
        print("   same class below 10^6:", len(q0))
    if p == 7 and XMAX >= 10**8:
        m = (pr > 10**6) & (s == 2) & (f == 6)
        chk = (pr > 10**6) & np.isin(pr % 49, (19, 31)) & (np.array([pow(int(x), 6, 343) != 1 for x in pr[(pr > 10**6) & np.isin(pr % 49, (19, 31))]]).sum() >= 0)
        print(f"p=7 class (s,f)=(2,6), 10^6<l<10^8: primes {int(m.sum())}, layers {int((npv[m]-1).sum())}, max n_7 {int(npv[m].max())}; below G(7,2,6)=80937988: {int((m & (pr<=80937988)).sum())}")
