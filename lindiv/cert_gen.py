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
The configurations depend on the version of the search in cfg_find.py.  "--search 1" gives the search with which the
files of out5c, out5d (p = 5, 10^6 <= ell < 10^8) and out7c (p = 7, 10^6 <= ell < 10^7) were made; their SHA-256
values are recorded for that version.  The default is version 2, which finds more configurations when p^s > ell
(and gives a smaller nc for a few other primes); the files of out7d (p = 7, 10^7 <= ell < 10^8) were made with it.
Layers with at least units3.BIG_D conjugates are computed by units_big.py, with LINDIV_PROCS processes; this does
not change the output.
usage: cert_gen.py p lo hi [residue modulus] [--search 1|2]
"""
import sys
from sympy import primerange
from cfg_find import configurations
from units3 import certify, line

import cfg_find
argv = sys.argv[1:]
if "--search" in argv:
    i = argv.index("--search"); cfg_find.SEARCH = int(argv[i + 1]); del argv[i:i + 2]
    if cfg_find.SEARCH not in (1, 2):
        raise SystemExit("--search 1 or 2")
p, lo, hi = (int(x) for x in argv[0:3])
res, mod = (int(argv[3]), int(argv[4])) if len(argv) > 4 else (0, 1)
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
