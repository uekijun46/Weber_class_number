#!/usr/bin/env python3
"""Audit, part k: the change of units3.py (commit 1978010 -> 4e53d3a).
(1) Dlog2 against units2.Dlog: same base and same logarithms on random elements of the subgroup of order ell.
(2) certify(5, ell) with top = None (the old call): the line must be the line of the older certificates
    (out/u_*.txt for s >= 3, made by units2.py with the gcd condition; out/c24_*.txt.gz for the class s = 2, f = 2).
(3) certify(5, ell, top = n0(ell)) must give the same line as top = None.
run from lindiv/audit_cert"""
import sys, random, gzip
sys.path.insert(0, "..")
from gmpy2 import mpz, powmod, is_prime
import units2, units3

rng = random.Random(5)
bad = 0; n = 0
for ell in (1000003, 1000033, 2000003, 7812499, 9999991):
    k = 1
    while not is_prime(1 + 2 * ell * 5 ** 9 * k):
        k += 1
    R = mpz(1 + 2 * ell * 5 ** 9 * k)
    for nd in (1, 50, 5000, 10 ** 6):
        a = units3.Dlog2(R, ell, nd); b = units2.Dlog(R, ell, nd)
        if a.w != b.w:
            bad += 1
        for _ in range(40):
            e = rng.randrange(ell); h = powmod(a.w, e, R)
            n += 1
            if a.log(h) != e or b.log(h) != e:
                bad += 1
print(f"(1) Dlog2 against units2.Dlog and against the known exponent: {n} logarithms, differences {bad}")
old = {}
for fn in ("../out/u_0.txt", "../out/u_1.txt"):
    for ln in open(fn):
        t = ln.split()
        if t and t[0].isdigit():
            old[int(t[0])] = ln.strip()
cand = [e for e, ln in old.items() if int(ln.split()[1]) in (3, 4) and e > 200000]
sel = rng.sample(sorted(cand), 25)
d2 = d3 = 0
for ell in sel:
    s, f, top, used = units3.certify(5, ell)
    d2 += units3.line(ell, s, f, top, used) != old[ell]
    s2, f2, top2, used2 = units3.certify(5, ell, top=units3.bound(5, ell, s))
    d3 += (s2, f2, top2, used2) != (s, f, top, used)
print(f"(2) certify(5, ell) for {len(sel)} primes with s = 3, 4 below 10^6: lines different from out/u_*.txt: {d2}")
c24 = {}
with gzip.open("../out/c24_0.txt.gz", "rt") as g:
    for i, ln in enumerate(g):
        if i >= 4000:
            break
        c24[int(ln.split()[0])] = ln.strip()
sel = rng.sample(sorted(c24), 40)
d4 = 0
for ell in sel:
    s, f, top, used = units3.certify(5, ell)
    d4 += units3.line(ell, s, f, top, used) != c24[ell]
    s2, f2, top2, used2 = units3.certify(5, ell, top=units3.bound(5, ell, s))
    d3 += (s2, f2, top2, used2) != (s, f, top, used)
print(f"    certify(5, ell) for {len(sel)} primes of out/c24_0.txt.gz (s = 2): lines different: {d4}")
print(f"(3) top = bound(5, ell, s) against top = None: differences {d3}")
