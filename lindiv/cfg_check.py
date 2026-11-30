#!/usr/bin/env python3
"""Checker for the files written by cfg_gen.py; independent of cauchy_p.py and units3.py (README_cauchy.md, section 4).
For every line: ell is prime, s, f and nold agree with the definitions, 2s <= nc <= nold, and for every n in [nc, nold)
the triple (d, rho0, K) satisfies conditions 1-4 of Proposition C, checked from the definition of the families.
Also: every odd prime ell != p in [lo, hi) occurs exactly once.
The file passes only if the last line is PASS (missing = unexpected = problems = 0); the exit status is then 0, otherwise 1.
usage: cfg_check.py p lo hi file...
"""
import sys, gzip
from itertools import combinations
from sympy import isprime, primerange

def params(p, ell):
    f = 1
    while pow(ell, f, p) != 1:
        f += 1
    s = 1
    while pow(ell, f, p ** (s + 1)) == 1:
        s += 1
    return s, f

def old_bound(p, ell, s):
    if p == 5:
        n = 2 * s
        while not (5 ** (n - s + 1) > 4 and 8 * ell * ell * 5 ** (n + 1) <= (5 ** (n - s + 1) - 4) ** 2):
            n += 1
        return n
    n = 3 * s - 1
    while 100 * 7 ** (n + 1 - 3 * s) < 36481 * ell * ell:
        n += 1
    return n

def families(p, ell, n, s):
    M = p ** (n + 1); N = n + 1 - s; pN = p ** N; ps = p ** s
    g = 2 if p == 5 else 3                      # a primitive root mod p; w = Teichmueller lift mod M
    w = pow(g, p ** n, M)
    etas = [pow(w, k, M) for k in range((p - 1) // 2)]
    if len({min(e, M - e) for e in etas}) != len(etas) or any(pow(e, p - 1, M) != 1 for e in etas):
        raise RuntimeError("representatives of Delta/+-1")
    fams = []
    for eta in etas:
        b0 = pow(eta, -1, ps)
        kap = (eta * b0 - 1) // ps
        if (eta * b0 - 1) % ps:
            raise RuntimeError("b0")
        others = [e for e in etas if e != eta]
        for k in range(len(others) + 1):
            for sub in combinations(others, k):
                fams.append((eta % pN, pow(eta, -1, pN), b0, (kap + ell * sum(sub)) % pN))
    return fams, pN, ps

def check_cfg(p, ell, n, s, d, rho0, K):
    u = n + 1 - 2 * s
    if u < 1:
        return "u < 1"
    fams, pN, ps = families(p, ell, n, s)
    pu = p ** u
    if not (0 < K <= ell) or d % ell == 0:
        return "K or d"
    steps = []
    for eta, einv, b0, off in fams:
        st = einv * d % pN
        steps.append(st - pN if st > pN // 2 else st)
    base = None
    for t in range(K):
        rho = rho0 + t * d
        if not 0 <= rho < pu:
            return "row outside [0, p^u)"
        cur = []
        for (eta, einv, b0, off), st in zip(fams, steps):
            L = []
            i = einv * (rho - off) % pu
            while i < ell:
                e = (off + eta * i) % pN
                if e % pu != rho:
                    return "internal"
                L.append((i - t * st, (e // pu) % ps))
                i += pu
            cur.append(L)
        if base is None:
            base = cur
            cols = sum(len(L) for L in cur)
            if cols < 1 or K < 2 * cols:
                return "K < 2 * columns"
            poles = {}
            for (eta, einv, b0, off), st, L in zip(fams, steps, cur):
                if L and st % ell == 0:
                    return "ell divides a step"
                for i, m in L:
                    y = (-(b0 + ps * i) * pow(ps * st, -1, ell)) % ell
                    poles[y] = poles.get(y, 0) + 1
            if 1 not in poles.values():
                return "no simple pole"
        elif cur != base:
            return "rows not rigid"
    return None

if __name__ == "__main__":
    p, lo, hi = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    seen = {}; bad = []; layers_old = layers_new = ncfg = 0
    for fn in sys.argv[4:]:
        for ln in (gzip.open(fn, "rt") if fn.endswith(".gz") else open(fn)):
            t = ln.split()
            if not t:
                continue
            ell, s, f, nold, nc = (int(x) for x in t[:5])
            if ell in seen:
                bad.append(("duplicate", ell))
            seen[ell] = nc
            if not isprime(ell) or ell in (2, p) or (s, f) != params(p, ell) or nold != old_bound(p, ell, s) or not 2 * s <= nc <= nold:
                bad.append(("parameters", ell)); continue
            if len(t) - 5 != nold - nc:
                bad.append(("number of configurations", ell)); continue
            for n, c in zip(range(nc, nold), t[5:]):
                d, rho0, K = (int(x) for x in c.split(":"))
                r = check_cfg(p, ell, n, s, d, rho0, K)
                ncfg += 1
                if r:
                    bad.append((r, ell, n))
            layers_old += nold - 1; layers_new += nc - 1
    want = [q for q in primerange(max(lo, 3), hi) if q != p]
    missing = [q for q in want if q not in seen]; extra = [q for q in seen if not lo <= q < hi]
    print(f"p={p}: primes expected {len(want)}, lines {len(seen)}, missing {len(missing)}, unexpected {len(extra)}, problems {len(bad)}; "
          f"configurations checked {ncfg}; layers below the old bound {layers_old}, below n_c {layers_new}; max n_c {max(seen.values())}")
    if bad:
        print("problems:", bad[:10])
    if missing:
        print("first missing:", missing[:10])
    ok = not (missing or extra or bad)
    print("PASS" if ok else "FAIL")
    sys.exit(0 if ok else 1)
