#!/usr/bin/env python3
"""p = 5: the primes ell < LIM with ell - 1 <= 5^s (5^s - 1) (the primes of Theorem 4.5 of paper/lindiv.tex).

For each such ell, compare n_5(ell) (lindiv/units3.py, n0_p5) with the least integer n >= 2s-1 such that
    5^(n+1-s) > (5^s ell - 1)^2 + (5^s ell)^2.
By Horie-Horie, Tohoku Math. J. 61 (2009), Lemma 3 (p. 557), ell | h_n/h_{n-1} and n >= 2s-1 imply 5^(n+1-s) <= M.
For p = 5 the definition of M (p. 556) gives M = max((T-1)^2, 1) + T^2 with T = |S*| ell, and |S*| <= 5^s (p. 552);
hence the integer above is a bound that follows from their lemma.  Integer arithmetic only.
usage (from the repository root): python3 lindiv/hh09_compare/gap5.py 100000000
"""
import os, sys
from collections import Counter
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from units3 import params, n0_p5   # noqa: E402
from sympy import primerange       # noqa: E402

LIM = int(sys.argv[1]) if len(sys.argv) > 1 else 10 ** 8
gap = Counter(); by_s = Counter(); tot = 0; equal = []
for ell in primerange(3, LIM):
    if ell == 5:
        continue
    s, f = params(5, ell)
    if ell - 1 > 5 ** s * (5 ** s - 1):
        continue
    tot += 1
    n5 = n0_p5(ell, s)
    T = 5 ** s * ell
    M = max((T - 1) ** 2, 1) + T * T
    n = 2 * s - 1
    while 5 ** (n + 1 - s) <= M:
        n += 1
    gap[n - n5] += 1
    by_s[(s, n - n5)] += 1
    if n - n5 <= 0:
        equal.append((ell, s, f, n5, n))
print("primes ell < %d with ell-1 <= 5^s(5^s-1): %d" % (LIM, tot))
print("n_HH - n_5 : count  ", dict(sorted(gap.items())))
print("(s, n_HH - n_5) : count  ", dict(sorted(by_s.items())))
print("primes with n_HH <= n_5 (ell, s, f, n_5, n_HH):", equal)
