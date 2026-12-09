#!/usr/bin/env python3
"""Checks of Section 3 of paper/lindiv.tex from the definitions:
 (1) Proposition 3.2 (closed formula) against the definition of c_j, for small (p, l, n), all (or 200 random) alpha;
 (2) the two ways of computing S~ from the definition (all c_j at once / one alpha) agree;
 (3) Lemma 3.3: for pairs (alpha, alpha') found by exhaustive search that satisfy its hypotheses, the difference
     S~(alpha) - S~(alpha') computed from the definition equals 2 Y^((U+1-E_1) e_1) / (y_1 - Pi/2)."""
import random, sys
from common import *
random.seed(20261209)
cases = [(5,3,2),(5,3,3),(5,7,3),(5,7,4),(5,11,2),(5,11,3),(5,19,2),(5,101,3),(5,43,3),
         (7,3,2),(7,3,3),(7,5,2),(7,13,2),(7,19,3),(7,29,2),(7,97,3),
         (11,3,3),(11,5,2),(11,23,2),(11,43,2),(13,3,2),(13,5,2),(13,17,2),(13,53,2),(3,7,3),(3,19,3),(3,5,3)]
bad = 0; tot = 0; seen = set()
for p, l, n in cases:
    s, f = sf(p, l)
    if n < 2 * s - 1: print("skip", p, l, n, "n < 2s-1"); continue
    M = p ** (n + 1); pn = p ** n; ps = p ** s
    c = brute_c(p, l, n)
    g = p + 1
    alphas = [pow(g, j, M) for j in (range(pn) if pn <= 400 else random.sample(range(pn), 200))]
    nb = 0
    for al in alphas:
        j = None
        # index j of alpha: brute force
        x = 1
        for jj in range(pn):
            if x == al: j = jj; break
            x = x * g % M
        direct = [int(c[(j + m * p ** (n - s)) % pn]) for m in range(ps)]
        form, _ = formula_St(p, l, n, s, al)
        tot += 1
        if direct != form: nb += 1
    # (2) on three alphas
    for al in alphas[:3]:
        x = 1
        for jj in range(pn):
            if x == al: j = jj; break
            x = x * g % M
        if brute_St_single(p, l, n, s, al) != [int(c[(j + m * p ** (n - s)) % pn]) for m in range(ps)]: nb += 1000
    seen.add((s, f))
    print(f"p={p} l={l} n={n} (s,f)=({s},{f}): {len(alphas)} alpha, mismatches {nb}")
    bad += nb
print("Proposition 3.2: total alpha", tot, "mismatches", bad)

# (3) Lemma 3.3 by exhaustive search for pairs
def lemma33(p, l, n, limit=40):
    s, f = sf(p, l)
    M = p ** (n + 1); ps = p ** s; N = n - s + 1; pN = p ** N
    Pi = pN % l; U = (l * ps - 3) // 2
    D = delta_group(p, M)
    groups = {}
    for al in range(1, M, p):
        q = quantities(p, l, n, s, al)
        key = tuple((q[d][0], q[d][1], q[d][3]) + ((q[d][2],) if d not in (1, M - 1) else ()) for d in D)
        groups.setdefault(key, {})[q[1][2]] = (al, q)
    found = 0; wrong = 0
    for key, g2 in groups.items():
        if 0 in g2 and 1 in g2:
            (a1, q1), (a0, q0) = g2[1], g2[0]
            y1 = q1[1][1]; E1 = q1[1][0]; e1 = q1[1][3]
            if (2 * y1 - Pi) % l == 0: continue
            S1 = brute_St_single(p, l, n, s, a1); S0 = brute_St_single(p, l, n, s, a0)
            diff = [(x - y) % l for x, y in zip(S1, S0)]
            rhs = [0] * ps
            rhs[((U + 1 - E1) * e1) % ps] = 2 * pow((y1 - Pi * pow(2, -1, l)) % l, -1, l) % l
            found += 1
            if diff != rhs: wrong += 1
            if found >= limit: break
    return found, wrong
tw = 0
for p, l, n in [(5,3,3),(5,3,4),(5,7,4),(5,11,3),(7,3,3),(7,3,4),(7,5,4),(7,13,3),(11,3,4),(11,5,3),(13,3,3),(13,5,3),(3,7,5),(3,5,5)]:
    s, f = sf(p, l)
    if n < 2 * s - 1: continue
    fo, wr = lemma33(p, l, n); tw += wr
    print(f"Lemma 3.3: p={p} l={l} n={n} (s,f)=({s},{f}): pairs satisfying the hypotheses {fo}, wrong differences {wr}")
print("Lemma 3.3 total wrong:", tw)
