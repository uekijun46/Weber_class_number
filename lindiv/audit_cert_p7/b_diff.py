#!/usr/bin/env python3
"""Audit (p = 7): the author's cfg_check.check_cfg against the audit-side b_propc.check on configurations of the
certificates and on modified ones (most of which violate a condition).  The two verdicts (accept / reject) must
agree.  usage: b_diff.py file [number of lines]"""
import sys, random
sys.path.insert(0, "..")
import b_propc as B
from cfg_check import check_cfg

rng = random.Random(161803)
lines = open(sys.argv[1]).readlines()
want = int(sys.argv[2]) if len(sys.argv) > 2 else 300
pick = rng.sample(lines, want)
tot = acc = rej = dis = 0
reasons = {}
for ln in pick:
    head, tail = ln.split("|")
    h = head.split()
    ell, s, nold, nc = int(h[0]), int(h[1]), int(h[3]), int(h[4])
    cf = [tuple(int(x) for x in c.split(":")) for c in tail.split()]
    for k, (d, rho0, K) in enumerate(cf):
        n = nc + k
        pu = 7 ** (n + 1 - 2 * s)
        var = [(n, d, rho0, K), (n, d, rho0 + 1, K), (n, d, rho0 - 1, K), (n, d + 1, rho0, K), (n, d - 1, rho0, K), (n, d, rho0, K + 2),
               (n, d, rho0, K - 1), (n, d, rho0, 2), (n, 7 * d, rho0, K), (n + 1, d, rho0, K), (n - 1, d, rho0, K),
               (n, d, rng.randrange(pu), K), (n, rng.randrange(1, max(2, min(pu, 10 * d))), rho0, K), (n, 1, rng.randrange(min(pu, ell)), 2),
               (n, d, rho0 + d, K), (n, d, rho0 - d, K), (n, 2 * d, rho0, K), (n, d, rho0, 1), (n, d, rho0, 0), (n, ell, rho0, K),
               (n, d, rho0 + d, K - 2)]
        for (nn, dd, rr, KK) in var:
            if nn < 2 * s or dd < 0:
                continue
            a = B.check(ell, nn, s, dd, rr, KK)
            b = check_cfg(7, ell, nn, s, dd, rr, KK)
            tot += 1
            if (a is None) != (b is None):
                dis += 1
                if dis <= 10:
                    print("DISAGREE", ell, nn, s, dd, rr, KK, a, b)
            if a is None:
                acc += 1
            else:
                rej += 1; reasons[a] = reasons.get(a, 0) + 1
print(f"{want} lines of {sys.argv[1]}: {tot} triples, accepted by both {acc - 0}, rejected {rej}, disagreements {dis}")
print("reasons (b_propc):", sorted(reasons.items()))
