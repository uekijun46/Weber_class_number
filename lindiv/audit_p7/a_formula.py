#!/usr/bin/env python3
"""(a) St(alpha) from the definition versus the closed formula, p = 7 (also other p on request).

usage: a_formula.py [p]
For each (ell, n) in the list: all alpha = 1 mod p modulo M if there are at most LIMIT of them, otherwise
LIMIT random ones (fixed seed).  Also cases OUTSIDE the hypothesis n >= 2s-1 (expected: mismatch).
Also checks the relation St(g^j) = Y^(-floor(j/p^(n-s))) S_(j mod p^(n-s)) used in README_p7.md section 2.
"""
import sys, random
import numpy as np
from common import params, brute_c, St_brute, St_formula

p = int(sys.argv[1]) if len(sys.argv) > 1 else 7
LIMIT = 400
rng = random.Random(7_2026)
if p == 7:
    cases = [(3, 1), (3, 2), (3, 3), (3, 4), (5, 2), (5, 3), (11, 2), (11, 3), (13, 1), (13, 3), (29, 2), (29, 3),
             (43, 2), (31, 3), (31, 4), (67, 3), (67, 4), (97, 3), (97, 4), (197, 3), (19, 5), (19, 6)]
    outside = [(31, 2), (97, 2), (67, 2), (19, 4)]
else:
    cases = [(3, 2), (3, 3), (7, 3), (7, 4), (11, 2), (101, 3)]
    outside = [(7, 2)]
bad = 0
for (ell, n) in cases + outside:
    s, f = params(p, ell)
    if n < s:
        print(f"ell={ell} n={n}: n < s, skipped")
        continue
    expect_ok = n >= 2 * s - 1
    c, idx = brute_c(p, ell, n)
    M = p ** (n + 1)
    alphas = list(range(1, M, p))
    full = len(alphas) <= LIMIT
    if not full:
        alphas = rng.sample(alphas, LIMIT)
    mism = 0
    for al in alphas:
        if not np.array_equal(St_brute(p, ell, n, s, c, idx, al), St_formula(p, ell, n, s, al)):
            mism += 1
    # relation with S_k
    pn = p ** n
    st = p ** (n - s)
    rel_bad = 0
    for j in rng.sample(range(pn), min(pn, 50)):
        al = pow(p + 1, j, M)
        k, q = j % st, j // st
        Sk = np.array([c[(k + m * st) % pn] for m in range(p ** s)])
        if not np.array_equal(St_brute(p, ell, n, s, c, idx, al), np.roll(Sk, -q)):
            rel_bad += 1
    status = "OK" if (mism == 0) == expect_ok and rel_bad == 0 else "UNEXPECTED"
    if status != "OK":
        bad += 1
    print(f"p={p} ell={ell} (s,f)=({s},{f}) n={n} n>=2s-1:{expect_ok} alphas={len(alphas)}{'(all)' if full else '(random)'} "
          f"mismatches={mism} relation_bad={rel_bad} {status}", flush=True)
print("TOTAL UNEXPECTED:", bad)
