#!/usr/bin/env python3
"""Audit of paper/lindiv.tex, fourth draft: Remark 4.17 (rem:HH) and the reason for keeping Theorem 4.5.

For p = 5 and every prime ell < LIM (ell != 5) with ell - 1 <= 5^s (5^s - 1):
  n5     = n_5(ell): least n >= 2s with 8 ell^2 5^(n+1) <= (5^(n-s+1) - 4)^2   (paper, Section 4.1)
  nHH(T) = least n >= max(2s-1, 1) with 5^(n+1-s) > M(T),  M(T) = max((T-1)^2, 1) + T^2,  T = |S*| ell.
           Horie-Horie, Lemma 3 (p. 557): ell | h_n/h_{n-1} and n >= 2s-1 imply 5^(n+1-s) <= M.
           For p = 5, V = {1, i} and N(a + b i) = a^2 + b^2, convex in (psi(1), psi(i)), so the maximum over
           the box [0,T]^2 is attained at a vertex and M(T) is exact.
  three choices of |S*|: (a) 5^s (the note's bound, |S*| <= p^s, p. 552);
                         (b) 5^s - f + 1 (exact value; sstar_v4.py);
                         (c) the bound of the proof of Theorem 1: M < (2 |S*| ell)^2 with |S*| = 5^s - f + 1.
Integer arithmetic only.  Primes from the auditor's own sieve (no sympy, no lindiv/ code).
Also lists, for ell < 10^6, the value 'top' of the certificate files lindiv/out/u_*.txt (read as data only),
to see whether the certificates cover layers n >= n_5(ell).
usage: python3 audit/lindiv_note_v4/hh_gap5_v4.py 100000000
"""
import sys, glob, os
from collections import Counter
import numpy as np

def primes_below(N):
    sieve = np.ones(N, dtype=bool); sieve[:2] = False
    for i in range(2, int(N ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i::i] = False
    return np.nonzero(sieve)[0]

def sf(p, l):
    f = 1; x = l % p
    while x != 1:
        x = x * l % p; f += 1
    y = pow(l, f, p ** 60) - 1; s = 0
    while y % p == 0:
        y //= p; s += 1
    return s, f

def n5(l, s):
    n = 2 * s
    while 8 * l * l * 5 ** (n + 1) > (5 ** (n - s + 1) - 4) ** 2:
        n += 1
    return n

def nHH(s, T):
    M = max((T - 1) ** 2, 1) + T * T
    n = max(2 * s - 1, 1)
    while 5 ** (n + 1 - s) <= M:
        n += 1
    return n

def nThm1(s, S, l):
    # least n >= 2s-1 with 5^(n+1-s) >= (2 S l)^2 > M
    n = max(2 * s - 1, 1)
    while 5 ** (n + 1 - s) < (2 * S * l) ** 2:
        n += 1
    return n

def main():
    LIM = int(sys.argv[1]) if len(sys.argv) > 1 else 10 ** 8
    P = primes_below(LIM)
    rng = Counter(); ga = Counter(); gb = Counter(); gc = Counter(); gas = Counter(); gbs = Counter()
    eq_a = []; eq_b = []; eq_c = []; rows = {}
    for l in P.tolist():
        if l in (2, 5):
            continue
        # quick filter: ell - 1 <= 5^s(5^s-1) needs 5^s >= sqrt(ell)
        s, f = sf(5, l)
        if l - 1 > 5 ** s * (5 ** s - 1):
            continue
        r = 0 if l < 10 ** 6 else (1 if l < 10 ** 7 else 2)
        rng[r] += 1
        a = n5(l, s)
        na = nHH(s, 5 ** s * l)
        Sx = 5 ** s - f + 1
        nb = nHH(s, Sx * l)
        nc = nThm1(s, Sx, l)
        ga[na - a] += 1; gb[nb - a] += 1; gc[nc - a] += 1
        gas[(s, na - a)] += 1; gbs[(s, nb - a)] += 1
        if na <= a: eq_a.append((l, s, f, a, na))
        if nb <= a: eq_b.append((l, s, f, a, nb))
        if nc <= a: eq_c.append((l, s, f, a, nc))
        rows[l] = (s, f, a, na, nb)
    print("primes ell < %d, ell != 5, with ell-1 <= 5^s(5^s-1): %d  (ell<1e6: %d, 1e6..1e7: %d, 1e7..1e8: %d)" % (
        LIM, sum(rng.values()), rng[0], rng[1], rng[2]))
    print("(a) |S*|=5^s       n_HH - n_5 : count", dict(sorted(ga.items())))
    print("    by (s, gap):", dict(sorted(gas.items())))
    print("    primes with n_HH <= n_5 (ell,s,f,n5,nHH):", eq_a)
    print("(b) |S*|=5^s-f+1   n_HH - n_5 : count", dict(sorted(gb.items())))
    print("    by (s, gap):", dict(sorted(gbs.items())))
    print("    primes with n_HH <= n_5:", eq_b)
    print("(c) Thm 1 bound, |S*|=5^s-f+1: n - n_5 : count", dict(sorted(gc.items())))
    print("    primes with n <= n_5:", eq_c)
    # certificate files for ell < 1e6 (data only)
    files = sorted(glob.glob("lindiv/out/u_*.txt"))
    seen = 0; top_ge_n5 = 0; top_lt_nHH = 0; mism = 0
    for fn in files:
        for line in open(fn):
            t = line.split()
            if len(t) < 5 or not t[0].isdigit():
                continue
            l = int(t[0])
            if l in rows:
                s, f, a, na, nb = rows[l]
                top = int(t[3])
                seen += 1
                if top != a: mism += 1
                if top > a: top_ge_n5 += 1
                if top < nb: top_lt_nHH += 1
    print("certificate files", files, ": lines for these primes:", seen,
          " top != n_5:", mism, " top > n_5:", top_ge_n5, " top < n_HH(b):", top_lt_nHH)

if __name__ == '__main__':
    main()
