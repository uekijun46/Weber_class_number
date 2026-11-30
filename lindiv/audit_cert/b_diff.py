#!/usr/bin/env python3
"""Audit, part b': differential test of the author's cfg_check.check_cfg against b_propc.check (and check_brute)
on perturbed and random configurations (most of them invalid).  Any disagreement on accept / reject is reported.
usage: b_diff.py SEED FILE   (run from lindiv/audit_cert; reads ../cfg_check.py)"""
import sys, random
from collections import Counter
sys.path.insert(0, "..")
from cfg_check import check_cfg
from b_propc import check, check_brute, lines

rng = random.Random(int(sys.argv[1]))
L = list(lines([sys.argv[2]]))
tot = 0; dis = []; acc = 0; reasons = Counter(); nbr = 0
for ell, s, nold, nc, cfgs in rng.sample(L, 400):
    for n, (d, r, K) in zip(range(nc, nold), cfgs):
        u = n + 1 - 2 * s
        cand = [(d, r, K), (d, r + 1, K), (d, r - 1, K), (d + 1, r, K), (d - 1, r, K), (d, r, K + 1), (d, r, K + 2), (d, r, K - 1),
                (-d, r + (K - 1) * d, K), (d * 5, r, K), (d, r + d, K), (d, r, 2 * K), (ell, r, K), (d, r, ell + 1), (d, -1, K),
                (d, 5 ** u - 1, K), (rng.randrange(1, 50), rng.randrange(5 ** u), 2), (rng.randrange(1, 5 ** u), rng.randrange(5 ** u), 2),
                (rng.randrange(1, 50), rng.randrange(min(ell, 5 ** u)), 4), (0, r, K), (d, r, 0)]
        # also n shifted by one with the same triple (the n <-> configuration correspondence)
        for dn in (0, 1, -1):
            for (d2, r2, K2) in (cand if dn == 0 else cand[:1]):
                if n + dn < 2 * s:
                    continue
                a = check_cfg(5, ell, n + dn, s, d2, r2, K2)
                b = check(ell, s, n + dn, d2, r2, K2)
                tot += 1; acc += a is None
                reasons[(a is None, b)] += 1
                if (a is None) != (b is None):
                    dis.append((ell, s, n + dn, d2, r2, K2, a, b))
                if ell < 1200000 and nbr < 150 and rng.random() < 0.01:
                    c = check_brute(ell, s, n + dn, d2, r2, K2); nbr += 1
                    if (c is None) != (b is None):
                        dis.append(("brute", ell, s, n + dn, d2, r2, K2, b, c))
print(f"triples tested {tot}; accepted by cfg_check.check_cfg {acc}; disagreements {len(dis)}; of these triples {nbr} also by brute force")
print("own verdicts (accepted by the author's checker?, own reason):")
for k, v in sorted(reasons.items(), key=lambda x: -x[1]):
    print("  ", k, v)
if dis:
    print(dis[:10])
