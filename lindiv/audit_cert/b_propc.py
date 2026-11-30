#!/usr/bin/env python3
"""Audit (docs/audit_cert.md), part b: Proposition C of README_cauchy.md, conditions 1-4, own implementation
(p = 5), written from sections 0, 2, 3 of README_cauchy.md.  Imports nothing of the repository.

Objects (p = 5): M = 5^(n+1), N = n+1-s, u = N-s >= 1.  w = the element of order 4 of (Z/M)^* with w = 2 mod 5
(computed here by Newton's iteration for x^2 + 1, not as 2^(5^n)).  E = {1, w}.  Kinds (eta, A), A a subset of
E - {eta}: four of them.  b0(eta) in (0, 5^s), b0 = eta^-1 mod 5^s; kappa(eta) = (eta b0 - 1)/5^s mod 5^N;
o(eta, A) = kappa(eta) + ell * sum(A) mod 5^N.  Term i (0 <= i < ell) of a kind: e = o + eta i mod 5^N,
row = e mod 5^u, power = e div 5^u.

modes:
  all  FILE...          every configuration of every line, rows built by solving i = eta^-1 (rho - o) mod 5^u
  brute SEED K FILE...  K random configurations: the rows rho_0, ..., rho_(K-1) are found by running over ALL
                        i in [0, ell) of all kinds (no congruence solved), then conditions 1-4.
"""
import sys, random
from collections import Counter


def teich2(M):
    x = 2
    while (x * x + 1) % M:
        x = (x - (x * x + 1) * pow(2 * x, -1, M)) % M
    if x % 5 != 2 or pow(x, 4, M) != 1 or pow(x, 2, M) == 1:
        raise RuntimeError("w")
    return x


def kinds(ell, s, n):
    M = 5 ** (n + 1); N = n + 1 - s; pN = 5 ** N; ps = 5 ** s
    w = teich2(M)
    out = []
    for eta in (1, w):
        other = w if eta == 1 else 1
        b0 = pow(eta, -1, ps)
        if not 0 < b0 < ps or (eta * b0 - 1) % ps:
            raise RuntimeError("b0")
        kappa = ((eta * b0 - 1) // ps) % pN
        for A in ((), (other,)):
            o = (kappa + ell * sum(A)) % pN
            out.append((eta % pN, b0, o))
    return out, pN, ps


def centered(x, m):
    x %= m
    return x - m if 2 * x > m else x


def conditions(ell, kd, pN, ps, pu, d, rho0, K, rows):
    """rows[t][k] = set of (i, power) of kind k in row rho0 + t d.  Conditions 2 (given the rows), 3, 4."""
    steps = [centered(pow(eta, -1, pN) * d, pN) for eta, b0, o in kd]
    for k, (eta, b0, o) in enumerate(kd):
        if (steps[k] * eta - d) % pN or 2 * abs(steps[k]) > pN:
            return "d_eta"
    c = sum(len(x) for x in rows[0])
    if c < 1:
        return "no column"
    if K < 2 * c:
        return "K < 2c"
    for k in range(len(kd)):
        if rows[0][k] and steps[k] % ell == 0:
            return "ell | d_eta"
        for t in range(1, K):
            if rows[t][k] != {(i + t * steps[k], m) for i, m in rows[0][k]}:
                return "condition 2"
    ys = Counter()
    for k, (eta, b0, o) in enumerate(kd):
        for i, m in rows[0][k]:
            if not 0 <= m < ps:
                return "power"
            ys[(-(b0 + ps * i) * pow(ps * steps[k], -1, ell)) % ell] += 1
    if 1 not in ys.values():
        return "condition 4"
    return None


def check(ell, s, n, d, rho0, K):
    if n < 2 * s:
        return "n < 2s"
    kd, pN, ps = kinds(ell, s, n)
    pu = pN // ps
    if not 1 <= K <= ell or d % ell == 0:
        return "condition 1 (K, d)"
    if not (0 <= rho0 < pu and 0 <= rho0 + (K - 1) * d < pu):
        return "condition 1 (rows)"
    rows = []
    for t in range(K):
        rho = rho0 + t * d
        cur = []
        for eta, b0, o in kd:
            i = pow(eta, -1, pu) * (rho - o) % pu
            S = set()
            while i < ell:
                e = (o + eta * i) % pN
                if e % pu != rho:
                    raise RuntimeError("row")
                S.add((i, e // pu))
                i += pu
            cur.append(S)
        rows.append(cur)
    return conditions(ell, kd, pN, ps, pu, d, rho0, K, rows)


def check_brute(ell, s, n, d, rho0, K):
    if n < 2 * s:
        return "n < 2s"
    kd, pN, ps = kinds(ell, s, n)
    pu = pN // ps
    if not 1 <= K <= ell or d % ell == 0:
        return "condition 1 (K, d)"
    want = {}
    for t in range(K):
        rho = rho0 + t * d
        if not 0 <= rho < pu:
            return "condition 1 (rows)"
        if rho in want:
            return "repeated row"
        want[rho] = t
    rows = [[set() for _ in kd] for _ in range(K)]
    for k, (eta, b0, o) in enumerate(kd):
        e = o
        for i in range(ell):
            t = want.get(e % pu)
            if t is not None:
                rows[t][k].add((i, e // pu))
            e += eta
            if e >= pN:
                e -= pN
    return conditions(ell, kd, pN, ps, pu, d, rho0, K, rows)


def lines(files):
    for fn in files:
        for ln in open(fn):
            head, tail = ln.split(" |")
            t = head.split()
            ell, s, f, nold, nc = (int(x) for x in t[:5])
            cfgs = [tuple(int(x) for x in w.split(":")) for w in tail.split()]
            yield ell, s, nold, nc, cfgs


if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "all":
        nl = ncf = 0; bad = []; smax = 0; ncmax = 0
        for ell, s, nold, nc, cfgs in lines(sys.argv[2:]):
            nl += 1
            if len(cfgs) != nold - nc:
                bad.append((ell, "count")); continue
            for n, (d, rho0, K) in zip(range(nc, nold), cfgs):
                ncf += 1
                r = check(ell, s, n, d, rho0, K)
                if r:
                    bad.append((ell, n, r))
            smax = max(smax, s); ncmax = max(ncmax, nc)
        print(f"files {sys.argv[2:]}: lines {nl}, configurations checked {ncf} (n = nc, ..., nold - 1 in this order), "
              f"largest s {smax}, largest nc {ncmax}, failures {len(bad)}")
        if bad:
            print("first failures:", bad[:10])
    else:
        seed, cnt = int(sys.argv[2]), int(sys.argv[3])
        pool = []
        for ell, s, nold, nc, cfgs in lines(sys.argv[4:]):
            for n, c in zip(range(nc, nold), cfgs):
                pool.append((ell, s, n) + c)
        rng = random.Random(seed)
        big = [x for x in pool if x[5] > 2]
        sample = rng.sample(pool, cnt - cnt // 3) + rng.sample(big, cnt // 3)
        bad = []
        for (ell, s, n, d, rho0, K) in sample:
            r1 = check_brute(ell, s, n, d, rho0, K)
            r2 = check(ell, s, n, d, rho0, K)
            if r1 or r2:
                bad.append((ell, n, r1, r2))
        print(f"brute force over all i < ell: {len(sample)} configurations ({cnt // 3} of them with K > 2; "
              f"largest K {max(x[5] for x in sample)}), seed {seed}, pool {len(pool)} configurations of {sys.argv[4:]}; failures {len(bad)}")
        if bad:
            print(bad[:10])
