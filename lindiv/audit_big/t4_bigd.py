#!/usr/bin/env python3
"""Audit: units3.certify with the branch to units_big.py (default BIG_D = 50000) and without it (BIG_D = 10^12, i.e. the
code path of the earlier version: layer_ok_gcd with FLINT's gcd for every layer) must return the same primes R for the
same layers; the line must be the line of the file.   usage: t4_bigd.py ell nc 'expected fields ell s f nc R ...'"""
import sys, time
sys.path.insert(0, "..")
import units3
ell, top = int(sys.argv[1]), int(sys.argv[2])
t = time.time(); a = units3.certify(7, ell, top=top); t1 = time.time() - t
units3.BIG_D = 10 ** 12
t = time.time(); b = units3.certify(7, ell, top=top); t2 = time.time() - t
la = units3.line(ell, a[0], a[1], a[2], a[3]); lb = units3.line(ell, b[0], b[1], b[2], b[3])
want = None
for ln in open("tmp/all.txt"):
    if ln.startswith(str(ell) + " "):
        h = ln.split("|")[0].split()
        want = " ".join(h[:3] + h[4:])
print(f"ell={ell} s={a[0]} f={a[1]} top={top}: with units_big ({t1:.0f} s) and without ({t2:.0f} s) give the same result: {a == b}; "
      f"line equals the line of the file (without nold): {la == want and lb == want}")
sys.exit(0 if a == b and la == want else 1)
