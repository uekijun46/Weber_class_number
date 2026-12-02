#!/usr/bin/env python3
"""Fast search for configurations (d, rho0, K) of Proposition C (README_cauchy.md), p = 5 and 7.

Same objects as cauchy_p.py; the difference is the test of a candidate.  cauchy_p.verify builds all K rows.
Here the rigidity of the rows (condition 2) is tested in closed form, one comparison per kind:
  for a kind (eta, off) put i0 = eta^-1 (rho0 - off) mod p^u, st = centered(eta^-1 d mod p^N), W = (K-1)|st|.
  The terms of the kind in row rho0 + t d are the i in [0, ell) with i = i0 + t st mod p^u.  They are the terms
  of row rho0 moved by t st for every 0 <= t < K if no integer j = i0 mod p^u starts on one side of 0 or of ell
  and ends on the other side, i.e. (st > 0)  i0 < p^u - W and (i0 - ell) mod p^u < p^u - W,
                               (st < 0)  i0 >= W      and (i0 - ell) mod p^u >= W.
(The powers of theta' do not change along the rows: e moves by d and rho0 + t d < p^u.)
This test is sufficient for condition 2, and it is stronger than condition 2: find() asks (K-1)|st| < p^u for
every kind, also for the kinds without a term in the rows.  When p^s > ell this excludes configurations that exist
(audit_cert_p7: for p = 7, ell = 3376853, s = 8 the search finds nothing, but (d, rho0, K) = (1, rho0, 2) works for
n = 24, ..., 41).  So "no configuration found" only means that n_c is larger than necessary.  Nothing is trusted from here:
every configuration written is checked again from the definition by cfg_check.py / cert_check.py.

The search is deterministic (own linear congruential generator, seed from (p, ell, n)), so that a file can be
regenerated bit for bit.
usage: cfg_find.py p lo hi [v]      (statistics; for certificates use cert_gen.py)
"""
import sys
from itertools import combinations

MASK = (1 << 64) - 1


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
    if p == 7:
        n = 3 * s - 1
        while 100 * 7 ** (n + 1 - 3 * s) < 36481 * ell * ell:
            n += 1
        return n
    raise ValueError("p")


def subset_sums(etas):
    """for each eta: the sums of the subsets of the other representatives, with signs"""
    out = []
    for eta in etas:
        others = [e for e in etas if e != eta]
        L = []
        for k in range(len(others) + 1):
            for sub in combinations(others, k):
                L.append(sum(sub))
        out.append(L)
    return out


def kinds(p, ell, n, s):
    """list of (eta mod p^N, eta^-1 mod p^N, b0, offsets) for eta in E"""
    M = p ** (n + 1); N = n + 1 - s; pN = p ** N; ps = p ** s
    w = pow(2 if p == 5 else 3, p ** n, M)
    etas = [pow(w, k, M) for k in range((p - 1) // 2)]
    out = []
    for eta, sums in zip(etas, subset_sums(etas)):
        b0 = pow(eta, -1, ps)
        kap = (eta * b0 - 1) // ps
        out.append((eta % pN, pow(eta, -1, pN), b0, [(kap + ell * x) % pN for x in sums]))
    return out, pN, ps


def euclid(m, a):
    r0, r1 = m, a
    out = []
    while r1:
        out.append(r1)
        r0, r1 = r1, r0 % r1
    return out


def test(ell, pu, ps, ks, steps, d, rho0):
    """closed-form test of (d, rho0, K = 2 * columns); returns K or 0"""
    cols = 0
    data = []
    for (eta, einv, b0, offs), st in zip(ks, steps):
        for off in offs:
            i0 = einv * (rho0 - off) % pu
            c = (ell - 1 - i0) // pu + 1 if i0 < ell else 0
            cols += c
            data.append((i0, c, st, b0))
    if cols == 0:
        return 0
    K = 2 * cols
    if K > ell or rho0 + (K - 1) * d >= pu:
        return 0
    for i0, c, st, b0 in data:
        W = (K - 1) * abs(st)
        if W >= pu:
            return 0
        b = (i0 - ell) % pu
        if st > 0:
            if i0 >= pu - W or b >= pu - W:
                return 0
        elif i0 < W or b < W:
            return 0
        if c and st % ell == 0:
            return 0
    seen = {}
    for i0, c, st, b0 in data:
        if c:
            inv = pow(ps * st, -1, ell)
            for k in range(c):
                y = -(b0 + ps * (i0 + k * pu)) * inv % ell
                seen[y] = seen.get(y, 0) + 1
    return K if 1 in seen.values() else 0


def test_exact(ell, pu, ps, pN, ks, d, rho0):
    """conditions 1-4 of Proposition C for (d, rho0, K = 2 * columns), from the rows themselves; returns K or 0.
    Unlike test(), nothing is asked of a kind that has no term in the rows."""
    if d % ell == 0:
        return 0
    flat = []
    for eta, einv, b0, offs in ks:
        st = einv * d % pN
        if st > pN // 2:
            st -= pN
        for off in offs:
            flat.append((eta, einv, b0, off, st))

    def row(t):
        rho = rho0 + t * d
        out = []
        for eta, einv, b0, off, st in flat:
            L = []
            i = einv * (rho - off) % pu
            while i < ell:
                L.append((i - t * st, ((off + eta * i) % pN // pu) % ps))
                i += pu
            out.append(L)
        return out

    if not 0 <= rho0 < pu:
        return 0
    base = row(0)
    cols = sum(len(L) for L in base)
    K = 2 * cols
    if cols < 1 or K > ell or rho0 + (K - 1) * d >= pu:
        return 0
    seen = {}
    for (eta, einv, b0, off, st), L in zip(flat, base):
        if L and st % ell == 0:
            return 0
        for i, m in L:
            y = -(b0 + ps * i) * pow(ps * st, -1, ell) % ell
            seen[y] = seen.get(y, 0) + 1
    if 1 not in seen.values():
        return 0
    for t in range(1, K):
        if row(t) != base:
            return 0
    return K


SEARCH = 2      # 1: the search of the first version; 2: also find_sparse.
# Made with version 1: the certificates of out5c (p = 5, 10^6..10^7), out5d (p = 5, 10^7..10^8), out7c (p = 7, 10^6..10^7).
# Made with version 2: out7d (p = 7, 10^7..10^8).


def find_sparse(ell, pu, ps, pN, ks, x, tries=40):
    """rows rho0, rho0 + 1, ... (d = 1) through a term of a kind with eta = 1, when p^u > ell.  Then most rows have at
    most one term, and a row with exactly one term gives a configuration with K = 2 if the next row has the shifted
    term and nothing else (audit_cert_p7, B3).  Tested with test_exact."""
    if pu <= ell or ell < 8:
        return None
    eta, einv, b0, offs = ks[0]
    if eta != 1:
        raise RuntimeError("the first representative must be 1")
    for it in range(tries):
        x = (x * 6364136223846793005 + 1442695040888963407) & MASK
        rho0 = (offs[it % len(offs)] + (x >> 20) % (ell - 4)) % pu
        K = test_exact(ell, pu, ps, pN, ks, 1, rho0)
        if K:
            return (1, rho0, K)
    return None


def find(p, ell, n, s, tries=24):
    u = n + 1 - 2 * s
    if u < 1:
        return None
    ks, pN, ps = kinds(p, ell, n, s)
    pu = p ** u
    nk = sum(len(k[3]) for k in ks)
    kmin = 2 * max(1, nk * (ell // pu))
    x = (p * 1000003 + ell * 1009 + n) & MASK
    cands = sorted({r for r in euclid(pN, ks[1][0]) if 0 < r < pu})
    flat = [(eta, off) for (eta, einv, b0, offs) in ks for off in offs]
    span = min(ell, pu)
    for d in cands:
        if d % ell == 0:
            continue
        steps = []
        for eta, einv, b0, offs in ks:
            st = einv * d % pN
            steps.append(st - pN if st > pN // 2 else st)
        if (kmin - 1) * max(d, max(abs(st) for st in steps)) >= pu:
            continue
        for it in range(tries):
            x = (x * 6364136223846793005 + 1442695040888963407) & MASK
            v = x >> 20
            if it % 2 == 0:                       # a row that contains a term of one kind
                eta, off = flat[(it // 2) % nk]
                rho0 = (off + eta * (v % span)) % pu
            else:
                rho0 = v % pu
            K = test(ell, pu, ps, ks, steps, d, rho0)
            if K:
                return (d, rho0, K)
    if SEARCH >= 2:
        return find_sparse(ell, pu, ps, pN, ks, x)
    return None


def configurations(p, ell):
    """(s, f, nold, nc, [configurations for n = nc, ..., nold - 1])"""
    s, f = params(p, ell)
    nold = old_bound(p, ell, s)
    cfgs = []
    n = nold - 1
    while n >= 2 * s:
        c = find(p, ell, n, s)
        if c is None:
            break
        cfgs.append(c)
        n -= 1
    return s, f, nold, n + 1, cfgs[::-1]


if __name__ == "__main__":
    from sympy import primerange
    p, lo, hi = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]); verbose = len(sys.argv) > 4
    a = b = c = 0
    for ell in primerange(max(lo, 3), hi):
        if ell == p:
            continue
        s, f, nold, nc, cfgs = configurations(p, ell)
        c += 1; a += nold - 1; b += nc - 1
        if verbose:
            print(ell, s, f, nold, nc, " ".join(f"{d}:{r}:{K}" for d, r, K in cfgs))
    print(f"p={p}: primes in [{lo},{hi}): {c}; layers below the old bound: {a}; below n_c: {b}; ratio {b / max(a, 1):.3f}")
