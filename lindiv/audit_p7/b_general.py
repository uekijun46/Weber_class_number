#!/usr/bin/env python3
"""(b) Lemma D7 with pairs found by the auditor's own exhaustive search.

For (ell, n): compute for EVERY alpha = 1 mod 7 in (0, M) the data (E_d, y_d, e_d) for d = 1, w, w^2 and
(h_w, h_{w^2}); group alphas with equal data; a pair for Lemma D7 is two alphas of one group with h_1 = 1, 0
and y_1 != Pi/2.  (The data for -d follow from those for d; the final check uses d7_hypotheses, which tests
all six d directly.)  For up to K pairs the difference of the brute-force St is compared with the
right-hand side of Lemma D7.  The number of groups containing a pair is reported for each n (so one sees
from which n on pairs exist; n1(ell) is only a sufficient bound).

usage: b_general.py p ell nmin nmax   (general p: representatives of Delta/+-1 = Teichmueller lifts of 1..(p-1)/2; copy of b_lemmaD7.py)
old usage: ell nmin nmax [K] [nobrute]
"""
import sys, random
import numpy as np
from common import params, brute_c, St_brute, d7_hypotheses, d7_rhs, quantities, St_formula_np

p = int(sys.argv.pop(1))
ell, nmin, nmax = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
K = int(sys.argv[4]) if len(sys.argv) > 4 else 30
nobrute = len(sys.argv) > 5
s, f = params(p, ell)
rng = random.Random(1126)
print(f"p={p} ell={ell} (s,f)=({s},{f})")
for n in range(max(nmin, 2 * s - 1), nmax + 1):
    M = p ** (n + 1); N = n - s + 1; pN = p ** N; ps = p ** s
    reps = [pow(t, p ** n, M) for t in range(1, (p + 1) // 2)]
    v = ((pow(p + 1, p ** (n - s), M * p) - 1) // pN) % ps
    invtab = np.zeros(ps, dtype=np.int64)
    for t in range(ps):
        if t % p:
            invtab[t] = pow(t, -1, ps)
    al = np.arange(1, M, p, dtype=np.int64)
    key = np.zeros(len(al), dtype=np.int64)
    h1 = None; y1 = None
    for d in reps:
        xt = (d * al) % M
        x = xt % pN
        E = xt // pN
        y = x % ell
        h = (2 * x < pN).astype(np.int64)
        e = invtab[(x % ps) * v % ps]
        key = ((key * ps + E) * ell + y) * ps + e
        if d == 1:
            h1 = h; y1 = y
        else:
            key = key * 2 + h
    Pi = pN % ell
    good = (2 * y1 - Pi) % ell != 0
    order = np.lexsort((h1, key))
    ks = key[order]; hs = h1[order]; gs = good[order]; als = al[order]
    # adjacent entries with same key, h1 = 0 then 1
    hit = np.nonzero((ks[1:] == ks[:-1]) & (hs[:-1] == 0) & (hs[1:] == 1) & gs[1:])[0]
    print(f" n={n}: alphas={len(al)} groups={len(np.unique(key))} groups_with_pair={len(hit)}", end="")
    if len(hit) == 0:
        print()
        continue
    pick = rng.sample(list(hit), min(K, len(hit)))
    c = idx = None
    if not nobrute:
        c, idx = brute_c(p, ell, n)
    nb = 0; nf = 0; nh = 0
    for i in pick:
        a1, a0 = int(als[i + 1]), int(als[i])      # a1 has h_1 = 1, a0 has h_1 = 0
        ok, why = d7_hypotheses(p, ell, n, s, a1, a0)
        if not ok:
            nh += 1
            print("\n  hypothesis check failed:", a1, a0, why)
            continue
        rhs = d7_rhs(p, ell, n, s, a1)
        if not nobrute:
            diff = (St_brute(p, ell, n, s, c, idx, a1) - St_brute(p, ell, n, s, c, idx, a0)) % ell
            if not np.array_equal(diff, rhs):
                nb += 1
        dif2 = (St_formula_np(p, ell, n, s, a1) - St_formula_np(p, ell, n, s, a0)) % ell
        if not np.array_equal(dif2, rhs):
            nf += 1
    print(f" tested={len(pick)} hyp_fail={nh} brute_mismatch={'n/a' if nobrute else nb} formula_mismatch={nf}", flush=True)
