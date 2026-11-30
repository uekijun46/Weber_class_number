#!/usr/bin/env python3
"""Certificates for "ell does not divide h(k_{p^n}) for every n", p = 5 and 7, using the smaller threshold n_c(ell)
(README_cauchy.md).  One line per odd prime ell != p in [lo, hi):

    ell s f nold nc R [n:R' ...] | d:rho0:K ...

  nold = n0(ell) (p = 5) or n1(ell) (p = 7): the threshold of README.md / README_p7.md; layers n >= nold are covered
         by the theorem there.
  after "|": one configuration (d, rho0, K) of Proposition C for each n = nc, ..., nold - 1 (found by cfg_find.py).
  before "|": unit certificate for the layers 1 <= n < nc, in the sense of units3.py with nc in place of the bound:
         R is a prime = 1 mod 2*ell*p^nc for which the test of units3.py holds for all these layers, except the
         layers listed as n:R', for which it holds with the prime R'.
Both searches are deterministic, so a file can be regenerated bit for bit.  Check with cert_check.py.
usage: cert_gen.py p lo hi [residue modulus]
"""
import sys
from sympy import primerange
from cfg_find import configurations
from units3 import certify, line

p, lo, hi = (int(x) for x in sys.argv[1:4])
res, mod = (int(sys.argv[4]), int(sys.argv[5])) if len(sys.argv) > 5 else (0, 1)
if p not in (5, 7):
    raise SystemExit("p must be 5 or 7")
for idx, ell in enumerate(primerange(max(lo, 3), hi)):
    if ell == p or idx % mod != res:
        continue
    s, f, nold, nc, cfgs = configurations(p, ell)
    s2, f2, top, used = certify(p, ell, top=nc)
    if used is None or (s2, f2, top) != (s, f, nc):
        print(f"FAIL {ell}", flush=True)
        raise SystemExit(1)
    t = line(ell, s, f, nc, used).split()
    print(" ".join([t[0], t[1], t[2], str(nold)] + t[3:] + ["|"] + [f"{d}:{r}:{K}" for d, r, K in cfgs]), flush=True)
