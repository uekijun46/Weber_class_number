#!/usr/bin/env python3
"""Cross-check of the tail of the heuristic sum: the sum over primes X <= l < 10X of all terms (every order d, not only d = 1),
computed by the same routine as the main part (heuristic.py), for p = 11, 13 (X = 10^7, n >= 2) and for other layer ranges."""
import sys, math
import numpy as np
from heuristic import primes_below, sf, terms
def total(p, pr, n0):
    r = pr % (p * p); acc = np.ones_like(r)
    for _ in range(p - 1): acc = acc * r % (p * p)
    todo = np.union1d(pr[acc == 1], pr[pr < 5000])
    t = 0.0
    for l in todo.tolist():
        s, f = sf(p, l)
        for n, a, b in terms(p, l, s, f, n0): t += a
    return t
pr = primes_below(10**8)
for p, X, n0 in ((11, 10**7, 2), (13, 10**7, 2)):
    q = pr[pr != p]
    lo = total(p, q[q < X], n0); hi = total(p, q[(q >= X)], n0)
    print(f"p={p}: l<{X:.0e}: {lo:.4e};  {X:.0e}<=l<1e8: {hi:.3e}")
# sensitivity of Table 1 to the choice of the first layer
for p, X, n0s in ((5, 10**8, (2, 3, 4)), (7, 10**8, (1, 2, 3)), (11, 10**7, (1, 2)), (13, 10**7, (1, 2))):
    q = pr[(pr != p) & (pr < X)]
    print(f"p={p}, l<{X:.0e}:", ", ".join(f"n>={n0}: {total(p, q, n0):.3e}" for n0 in n0s))
