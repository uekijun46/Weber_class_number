#!/usr/bin/env python3
"""Configurations for Proposition C (README_cauchy.md), one line per prime:
    ell s f nold nc d:rho0:K ...        (one triple for each n = nc, nc+1, ..., nold-1)
nold = n0(ell) for p = 5, n1(ell) for p = 7 (the thresholds of README.md, README_p7.md); nc = n_c(ell).
usage: cfg_gen.py p lo hi residue modulus
"""
import sys
from sympy import primerange
from units3 import params, bound
from cauchy_p import find

p, lo, hi, res, mod = (int(x) for x in sys.argv[1:6])
for idx, ell in enumerate(primerange(max(lo, 3), hi)):
    if ell == p or idx % mod != res:
        continue
    s, f = params(p, ell); nold = bound(p, ell, s)
    cfgs = []
    n = nold - 1
    while n >= 2 * s:
        c = find(p, ell, n)
        if c is None:
            break
        cfgs.append(c); n -= 1
    nc = n + 1
    print(ell, s, f, nold, nc, " ".join(f"{d}:{r}:{K}" for d, r, K in reversed(cfgs)), flush=True)
