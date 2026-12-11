#!/usr/bin/env python3
"""The 5 mutated configurations that check_lines.py accepted in mutate.py (line 101 of the test file, ell = 10001687):
judged again by the author's cfg_check.check_cfg (DIR) and by a brute-force version (all i in [0, ell)).
usage: mutate_accept.py FILE DIR"""
import sys
import numpy as np
import mylib as L
sys.path.insert(0, sys.argv[2])
import cfg_check

def brute(ell, n, s, d, rho0, K):
    u = n + 1 - 2 * s; pu = 5 ** u; ps = 5 ** s
    kd, pN = L.kinds(ell, n, s)
    if u < 1 or not 1 <= K <= ell or d % ell == 0 or any(not 0 <= rho0 + t * d < pu for t in range(K)):
        return False
    ii = np.arange(ell, dtype=np.int64)
    cols = []
    for eta, b0, o in kd:
        deta = pow(eta, -1, pN) * d % pN
        if 2 * deta > pN:
            deta -= pN
        e = (o + eta * ii) % pN if eta * ell < 2 ** 62 else np.array([(o + eta * int(i)) % pN for i in ii], dtype=np.int64)
        row = e % pu; pw = e // pu
        want = set(rho0 + t * d for t in range(K))
        idx = np.nonzero(np.isin(row, np.array(sorted(want), dtype=np.int64)))[0]
        byrow = {}
        for i in idx:
            byrow.setdefault(int(row[i]), set()).add((int(i), int(pw[i])))
        base = byrow.get(rho0, set())
        if base and deta % ell == 0:
            return False
        for t in range(1, K):
            if byrow.get(rho0 + t * d, set()) != {(i + t * deta, m) for i, m in base}:
                return False
        cols += [(-(b0 + ps * i) * pow(ps * deta, -1, ell)) % ell for i, m in base]
    return len(cols) >= 1 and K >= 2 * len(cols) and any(cols.count(y) == 1 for y in set(cols))

t = open(sys.argv[1]).read().split("\n")[100].split()
ell, s, f, nold, nc = (int(x) for x in t[:5]); cf = [tuple(int(x) for x in c.split(":")) for c in t[t.index("|") + 1:]]
tests = [(0, (cf[0][0], cf[0][1], cf[0][2] + 2)), (0, (cf[0][0], cf[0][1] + 1, cf[0][2])), (1, (cf[1][0], cf[1][1], cf[1][2] + 2)),
         (2, (cf[2][0], cf[2][1] + 1, cf[2][2])), (2, (cf[2][0] + 1, cf[2][1], cf[2][2]))]
bad = 0
for j, (d, r, K) in tests:
    n = nc + j
    a = L.check_configuration(ell, n, s, d, r, K) is None
    b = cfg_check.check_cfg(5, ell, n, s, d, r, K) is None
    c = brute(ell, n, s, d, r, K)
    bad += not (a and b and c)
    print(f"ell={ell} n={n} (d,rho0,K)=({d},{r},{K}): mylib {a}, author's cfg_check {b}, brute force {c}")
print("all three agree that the 5 mutated configurations are valid:", bad == 0)
