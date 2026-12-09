#!/usr/bin/env python3
"""Differential test of mylib.check_configuration:
 (a) against a brute-force version (rows found by running over all i in [0, ell));
 (b) against the author's cfg_check.check_cfg (imported from DIR; used here only for comparison),
on configurations of a certificate file and on random mutations of them.
usage: diff_cfg.py FILE DIR NLINES SEED [PROB]     (PROB: fraction of the judged triples also judged by brute force; ell < 2*10^7, K <= 6 only)
"""
import sys, random
import numpy as np
import mylib as L

fn, d_author, nlines, seed = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
prob = float(sys.argv[5]) if len(sys.argv) > 5 else 0.0005
sys.path.insert(0, d_author)
import cfg_check
rng = random.Random(seed)


def brute(ell, n, s, d, rho0, K):
    """conditions 1-4 with rows from the full enumeration of i; returns True/False"""
    u = n + 1 - 2 * s
    if u < 1:
        return False
    pu = 5 ** u; ps = 5 ** s
    kd, pN = L.kinds(ell, n, s)
    if not 1 <= K <= ell or d % ell == 0:
        return False
    if any(not 0 <= rho0 + t * d < pu for t in range(K)):
        return False
    ii = np.arange(ell, dtype=np.int64)
    cols = []
    for eta, b0, o in kd:
        deta = pow(eta, -1, pN) * d % pN
        if 2 * deta > pN:
            deta -= pN
        e = np.array([(o + eta * int(i)) % pN for i in ii], dtype=np.int64) if eta * ell > 2 ** 62 else (o + eta * ii) % pN
        row = e % pu; pw = e // pu
        base = {(int(i), int(pw[i])) for i in np.nonzero(row == rho0)[0]}
        if base and deta % ell == 0:
            return False
        for t in range(1, K):
            cur = {(int(i), int(pw[i])) for i in np.nonzero(row == rho0 + t * d)[0]}
            if cur != {(i + t * deta, m) for i, m in base}:
                return False
        cols += [(-(b0 + ps * i) * pow(ps * deta, -1, ell)) % ell for i, m in base]
    if len(cols) < 1 or K < 2 * len(cols):
        return False
    return any(cols.count(y) == 1 for y in set(cols))


lines = [ln.split() for ln in open(fn)]
rng.shuffle(lines)
na = nb = da = db = 0; acc = 0
for t in lines[:nlines]:
    ell, s, f, nold, nc = (int(x) for x in t[:5])
    cf = t[t.index("|") + 1:]
    for n, c in zip(range(nc, nold), cf):
        d, rho0, K = (int(x) for x in c.split(":"))
        u = n + 1 - 2 * s
        cand = [(d, rho0, K)]
        for _ in range(4):
            k = rng.randrange(7)
            cand.append([(d + rng.choice((-1, 1)), rho0, K), (d, rho0 + rng.randrange(-3, 4), K), (d, rho0, K + rng.choice((-2, -1, 1, 2, 7))),
                         (rng.randrange(1, 300), rng.randrange(5 ** u), 2), (d, rng.randrange(5 ** u), K), (2 * d, rho0, max(2, K // 2)),
                         (d, rho0 + d, K - 1)][k])
        for (d2, r2, K2) in cand:
            if d2 < 0 or r2 < 0 or K2 < 1:
                continue
            mine = L.check_configuration(ell, n, s, d2, r2, K2) is None
            acc += mine
            theirs = cfg_check.check_cfg(5, ell, n, s, d2, r2, K2) is None
            nb += 1; db += (mine != theirs)
            if mine != theirs:
                print("DISAGREE with cfg_check:", ell, n, s, d2, r2, K2, mine, theirs)
            if K2 <= 6 and ell < 2 * 10 ** 7 and rng.random() < prob:
                br = brute(ell, n, s, d2, r2, K2)
                na += 1; da += (mine != br)
                if mine != br:
                    print("DISAGREE with brute force:", ell, n, s, d2, r2, K2, mine, br)
print(f"configurations and mutations judged: {nb} (accepted by mylib: {acc}); disagreements with the author's cfg_check.check_cfg: {db}; "
      f"compared with the brute-force version: {na}, disagreements: {da}")
