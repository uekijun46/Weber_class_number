#!/usr/bin/env python3
"""Negative test of the unit test of ucheck.py (audit of 2026-12-07).

For a line with exceptional entries n:R', units3.py (p >= 11) moved to another R for layer n only after the gcd
condition failed for the main R.  So ucheck.py's layer test must give False for (R, n) and True for (R', n).
usage: negtest.py p FILE [max_lines]   (lines with exceptional entries are taken from FILE)
"""
import sys, runpy, os
from gmpy2 import mpz, powmod

p, fn = int(sys.argv[1]), sys.argv[2]
K = int(sys.argv[3]) if len(sys.argv) > 3 else 10
here = os.path.dirname(os.path.abspath(__file__))
sys.argv = ["ucheck.py", str(p), "3", "4", os.devnull]
g = runpy.run_path(os.path.join(here, "ucheck.py"))
layer_ok, Dlog = g["layer_ok"], g["Dlog"]


def zbase(R, top):
    x = 2
    while True:
        z = powmod(x, (R - 1) // p ** top, R)
        if powmod(z, p ** (top - 1), R) != 1:
            return z
        x += 1


done = 0; expected = 0; total = 0
for ln in open(fn):
    t = ln.split()
    if len(t) <= 5:
        continue
    ell, s, f, top, R = (int(x) for x in t[:5])
    for w in t[5:]:
        n, R2 = (int(x) for x in w.split(":"))
        res = []
        for Rr in (R, R2):
            Rm = mpz(Rr)
            res.append(layer_ok(Rm, ell, s, n, top, zbase(Rm, top), Dlog(Rm, ell, p ** min(n, s))))
        total += 1
        expected += res == [False, True]
        print(f"ell={ell} s={s} n={n}: main R -> {res[0]}, R' -> {res[1]}")
    done += 1
    if done >= K:
        break
print(f"entries {total}, with (main R fails, R' passes): {expected}")
