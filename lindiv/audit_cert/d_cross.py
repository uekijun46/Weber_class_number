#!/usr/bin/env python3
"""Audit, part d': the own implementation of the test of Theorem 1' (d_thm1p.py) against the author's recorded
results for ell < 10^6 (lindiv/out/small_0.txt, small_1.txt: "ell s=.. f=.. ok pairs_used=..").  The pairs (y, h)
are taken in the same order, so "pairs_used" must agree, not only the verdict."""
import sys, re
from d_thm1p import nonconstant, s_f
n = bad = 0; byS = {}
for fn in sys.argv[1:]:
    for ln in open(fn):
        m = re.match(r"(\d+) s=(\d+) f=(\d+) (\w+) pairs_used=(\d+)", ln)
        if not m:
            continue
        ell, s, f, verdict, used = int(m[1]), int(m[2]), int(m[3]), m[4], int(m[5])
        ok, u = nonconstant(ell, s)
        n += 1; byS[s] = byS.get(s, 0) + 1
        if (s, f) != s_f(ell) or ok != (verdict == "ok") or u != used or not ell - 1 <= 5 ** s * (5 ** s - 1):
            bad += 1; print("DIFFERENT:", ln.strip(), ok, u)
print(f"primes compared {n} (by s: {sorted(byS.items())}); differences {bad}")
