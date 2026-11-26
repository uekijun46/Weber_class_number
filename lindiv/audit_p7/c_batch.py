#!/usr/bin/env python3
"""(c, batch) Lemma L7 construction for all odd primes ell != 7 below LIM and some large ones, at n = n1 + off.
usage: c_batch.py LIM off"""
import sys, random
from common import params, n1_p7, small_is_prime
import c_lemmaL7 as c
LIM, off = int(sys.argv[1]), int(sys.argv[2])
rng = random.Random(5)
ells = [l for l in range(3, LIM) if l != 7 and small_is_prime(l)]
big = []
while len(big) < 40:
    l = rng.randrange(10 ** 4, 10 ** 9) | 1
    if small_is_prime(l):
        big.append(l)
tot = okc = 0; minH = None; fails = []; probs = []; formula_bad = 0; formula_done = 0
for l in ells + big:
    s, f = params(7, l)
    n = n1_p7(l, s) + off
    if n < 2 * s - 1:
        continue
    r = c.run(l, n)
    tot += 1
    if r["prob"]:
        probs.append((l, n, r["prob"]))
    if r["ok"]:
        okc += 1
        if "formula_diff_equals_rhs" in r:
            formula_done += 1
            formula_bad += (not r["formula_diff_equals_rhs"])
    else:
        fails.append((l, s, n, r.get("why")))
    if "H_over_a" in r and (minH is None or r["H_over_a"] < minH[0]):
        minH = (r["H_over_a"], l, n)
print(f"offset {off}: cases={tot} pair_constructed={okc} failures={len(fails)} cases_with_failed_intermediate_claims={len(probs)} "
      f"formula_checked={formula_done} formula_bad={formula_bad} min H/a={minH}")
print(" first failures:", fails[:8])
print(" first intermediate problems:", probs[:4])
