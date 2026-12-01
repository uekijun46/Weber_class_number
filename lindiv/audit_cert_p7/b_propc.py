#!/usr/bin/env python3
"""Audit (p = 7): conditions 1-4 of Proposition C (README_cauchy.md, sections 0, 2, 3) for every configuration
d:rho0:K of the lines of out7c/c_*.txt.  Own implementation from the definitions; nothing of the repository is
imported.

n >= 2s, M = 7^(n+1), N = n+1-s, u = N-s.  w = 3^(7^n) mod M, E = {1, w, w^2}.
b0(eta) in (0, 7^s), b0 = eta^(-1) mod 7^s; kappa(eta) = (eta b0 - 1)/7^s mod 7^N.
kind (eta, A), A a subset of E minus {eta}: o = kappa(eta) + ell * sum(A) mod 7^N.   12 kinds.
term i (0 <= i < ell) of a kind: exponent e = o + eta i mod 7^N in [0, 7^N), row e mod 7^u, power floor(e / 7^u).
d_eta = absolutely least residue of eta^(-1) d mod 7^N.
 1. 0 <= rho0 + t d < 7^u (0 <= t < K), 1 <= K <= ell, ell does not divide d
 2. for every kind: {(i, power)} of row rho0 + t d  =  {(i + t d_eta, power)} of row rho0;  ell does not divide
    d_eta for the kinds with a term in row rho0
 3. c = number of terms in row rho0 >= 1, K >= 2c
 4. y = -(b0 + 7^s i) (7^s d_eta)^(-1) mod ell: some column has a y that no other column has

usage: b_propc.py i m file...     (lines with index i mod m in each file)
       b_propc.py brute ell n d rho0 K     (all i in [0, ell) are enumerated for the 12 kinds; no congruence is solved)
"""
import sys, time
from itertools import combinations

P = 7
_c = {}


def setup(n, s):
    key = (n, s)
    if key not in _c:
        M = P ** (n + 1); N = n + 1 - s; u = N - s
        pN = P ** N; pu = P ** u; ps = P ** s
        w = pow(3, P ** n, M)
        E = [1, w, w * w % M]
        # E represents Delta / +-1, Delta = mu_6
        if pow(w, 6, M) != 1 or pow(w, 3, M) != M - 1 or pow(w, 2, M) == 1 or len({min(e, M - e) for e in E}) != 3:
            raise RuntimeError("E")
        data = []
        for k, eta in enumerate(E):
            b0 = pow(eta, -1, ps)
            if not 0 < b0 < ps or (eta * b0 - 1) % ps:
                raise RuntimeError("b0")
            kappa = (eta * b0 - 1) // ps % pN
            others = [E[j] for j in range(3) if j != k]
            subs = [sum(c) for q in range(3) for c in combinations(others, q)]
            data.append((eta % pN, pow(eta, -1, pN), b0, kappa, subs))
        _c[key] = (pN, pu, ps, u, data)
    return _c[key]


def check(ell, n, s, d, rho0, K):
    if n < 2 * s:
        return "n < 2s"
    pN, pu, ps, u, data = setup(n, s)
    if u < 1:
        return "u < 1"
    if not 1 <= K <= ell or d % ell == 0:
        return "1: K or d"
    if not (0 <= rho0 < pu and 0 <= rho0 + (K - 1) * d < pu):
        return "1: rows"
    cols = 0
    ys = {}
    for eta, einv, b0, kappa, subs in data:
        de = einv * d % pN
        if 2 * de > pN:
            de -= pN
        einvu = einv % pu
        for sub in subs:
            o = (kappa + ell * sub) % pN
            base = None
            for t in range(K):
                rho = rho0 + t * d
                i = einvu * (rho - o) % pu
                cur = []
                while i < ell:
                    e = (o + eta * i) % pN
                    if e % pu != rho:
                        return "internal: row"
                    cur.append((i, e // pu))
                    i += pu
                if t == 0:
                    base = cur
                    if cur:
                        if de % ell == 0:
                            return "2: ell | d_eta"
                        cols += len(cur)
                        den = pow(ps * de, -1, ell)
                        for i, m in cur:
                            y = -(b0 + ps * i) * den % ell
                            ys[y] = ys.get(y, 0) + 1
                else:
                    sh = t * de
                    if set(cur) != {(i + sh, m) for i, m in base} or len(cur) != len(base):
                        return "2: rows differ"
    if cols < 1 or K < 2 * cols:
        return "3: K < 2c"
    if 1 not in ys.values():
        return "4: no simple pole"
    return None


def brute(ell, n, s, d, rho0, K):
    """the same conditions, with the rows found by running over all i in [0, ell) for every kind"""
    M = P ** (n + 1); N = n + 1 - s; u = N - s
    pN = P ** N; pu = P ** u; ps = P ** s
    w = pow(3, P ** n, M)
    E = [1, w, w * w % M]
    if not 1 <= K <= ell or d % ell == 0 or u < 1:
        return "1"
    rows = {rho0 + t * d: t for t in range(K)}
    if len(rows) != K or min(rows) < 0 or max(rows) >= pu:
        return "1: rows"
    cols = 0; ys = {}
    for eta in E:
        b0 = [b for b in range(1, ps) if (eta * b - 1) % ps == 0]
        if len(b0) != 1:
            return "b0"
        b0 = b0[0]
        kappa = (eta * b0 - 1) // ps
        de = [x for x in ((pow(eta, -1, pN) * d) % pN, (pow(eta, -1, pN) * d) % pN - pN) if 2 * abs(x) < pN]
        de = de[0]
        if (eta * de - d) % pN:
            return "d_eta"
        others = [x for x in E if x != eta]
        for q in range(3):
            for A in combinations(others, q):
                o = kappa + ell * sum(A)
                found = [set() for _ in range(K)]
                e = o % pN
                for i in range(ell):
                    t = rows.get(e % pu)
                    if t is not None:
                        found[t].add((i, e // pu % ps))
                    e += eta
                    e %= pN
                for t in range(1, K):
                    if found[t] != {(i + t * de, m) for i, m in found[0]}:
                        return "2"
                if found[0]:
                    if de % ell == 0:
                        return "2: ell | d_eta"
                    for i, m in found[0]:
                        cols += 1
                        y = -(b0 + ps * i) * pow(ps * de, -1, ell) % ell
                        ys[y] = ys.get(y, 0) + 1
    if cols < 1 or K < 2 * cols:
        return "3"
    if 1 not in ys.values():
        return "4"
    return None


if __name__ == "__main__":
    if sys.argv[1] == "brute":
        ell, n, d, rho0, K = (int(x) for x in sys.argv[2:7])
        f = 1
        while pow(ell, f, P) != 1:
            f += 1
        s = 0; v = ell ** f - 1
        while v % P == 0:
            v //= P; s += 1
        print("brute", ell, n, s, d, rho0, K, "->", brute(ell, n, s, d, rho0, K), "; fast ->", check(ell, n, s, d, rho0, K))
        sys.exit(0)
    i0, mod = int(sys.argv[1]), int(sys.argv[2])
    t0 = time.time()
    nl = ncfg = 0; bad = []; maxs = maxn = 0; Ksum = 0; by_s = {}
    for fn in sys.argv[3:]:
        for idx, ln in enumerate(open(fn)):
            if idx % mod != i0:
                continue
            head, tail = ln.split("|")
            h = head.split()
            ell, s, nold, nc = int(h[0]), int(h[1]), int(h[3]), int(h[4])
            cf = tail.split()
            nl += 1
            if len(cf) != nold - nc:
                bad.append((ell, "count")); continue
            for n, c in zip(range(nc, nold), cf):
                d, rho0, K = (int(x) for x in c.split(":"))
                r = check(ell, n, s, d, rho0, K)
                ncfg += 1; Ksum += K
                if r:
                    bad.append((ell, n, r))
            if cf:
                maxs = max(maxs, s); maxn = max(maxn, nold - 1)
                by_s[s] = by_s.get(s, 0) + len(cf)
        print(f"  {fn} done, {time.time()-t0:.0f} s", file=sys.stderr, flush=True)
    print(f"part {i0}/{mod}: lines {nl}, configurations {ncfg}, FAILED {len(bad)}, sum of K {Ksum}, largest s with a configuration {maxs}, "
          f"largest n {maxn}, configurations by s {sorted(by_s.items())}, time {time.time()-t0:.0f} s")
    if bad:
        print("first failures:", bad[:10])
