#!/usr/bin/env python3
"""Primes ell in [lo, hi) with s(ell) >= smin for p, from the definitions (written by the audit of 2026-12-07).

f = order of ell mod p;  s = largest s with ell^f = 1 mod p^s  (README_p11.md / README_p13.md, section 1);
n1 = least n >= 5s-1 with 11^(n+1-5s) >= (16.21 ell)^4  (p = 11, Theorem 5), resp.
     least n >= 5s-1 with 13^(n+1-5s) >= (15.73 ell)^4  (p = 13, Theorem 7), compared in integers.
Prints: ell s f n1 and, per interval of length block, the number of such primes.
Primes are listed with a sieve of Eratosthenes written here (numpy), no sympy.
usage: bigs.py p smin lo hi block
"""
import sys
import numpy as np

p, smin, lo, hi, block = (int(x) for x in sys.argv[1:6])


def primes_below(n):
    sv = np.ones(n, dtype=bool); sv[:2] = False
    for q in range(2, int(n ** 0.5) + 1):
        if sv[q]:
            sv[q * q::q] = False
    return np.nonzero(sv)[0]


def sf(ell):
    f = 1
    while pow(ell, f, p) != 1:
        f += 1
    s = 1
    while pow(ell, f, p ** (s + 1)) == 1:
        s += 1
    return s, f


def n1(ell, s):
    c = {11: 1621, 13: 1573}[p]          # 16.21 resp. 15.73, as c/100
    n = 5 * s - 1
    while 100 ** 4 * p ** (n + 1 - 5 * s) < (c * ell) ** 4:
        n += 1
    return n


out = []
per = {}
cnt = 0
for ell in primes_below(hi):
    ell = int(ell)
    if ell < lo or ell == p or ell == 2:
        continue
    cnt += 1
    s, f = sf(ell)
    if s >= smin:
        out.append((ell, s, f, n1(ell, s)))
        a = lo + (ell - lo) // block * block
        per[a] = per.get(a, 0) + 1
print(f"# p={p}: odd primes != p in [{lo},{hi}): {cnt}; with s >= {smin}: {len(out)}")
for t in out:
    print(*t)
print("# per interval:", sorted(per.items()))
