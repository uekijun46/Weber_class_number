#!/usr/bin/env python3
"""Experiment (2026-11-30, not audited): configurations for the Cauchy-matrix argument, p = 5 and 7.
NOTES_short_form.md, section 7.  Psi(T) = T * Q(T^(p^s)) up to a unit, Q a sum of families (eta, sigma):
  eta in {1, w, ..., w^(r-1)} (representatives of Delta/+-1, r = (p-1)/2), sigma = ell * (sum of a subset of the other eta'),
  term for 0 <= i < ell:   sign * T1^e / (b0(eta) + p^s i),   e = kappa(eta) + sigma + eta*i  mod p^N.
A configuration for (ell, n) is (d, rho0, K): rows rho0 + t*d (0 <= t < K) in [0, p^u).  verify() checks, from this
definition, that (1) along the rows each family keeps its terms: indices i move by d_eta = eta^-1 d (centered mod p^N),
powers of theta' fixed; (2) K >= 2 * (number of columns); (3) ell does not divide d or any d_eta that occurs;
(4) some pole (value in F_ell) belongs to exactly one column.  Then F(x) = sum_columns eps*theta'^m / (lambda_col x - y_col)
is a nonzero rational function with fewer than K/2 poles vanishing at >= K/2 points of F_ell: impossible; so Psi(zeta) != 0.
usage: cauchy_p.py p lo hi [v]
"""
import sys, random
from itertools import combinations
from units3 import params, bound

def setup(p, ell, n):
    s, f = params(p, ell)
    N = n + 1 - s; u = N - s
    M = p ** (n + 1); pN = p ** N; pu = p ** u; ps = p ** s
    w = pow(2 if p == 5 else next(g for g in range(2, p) if pow(g, (p - 1) // 2, p) != 1 and all(pow(g, (p - 1) // q, p) != 1 for q in (2, 3, 5, 7) if (p - 1) % q == 0)), p ** n, M)
    r = (p - 1) // 2
    etas = [pow(w, k, M) for k in range(r)]
    fams = []
    for eta in etas:
        b0 = pow(eta, -1, ps); kap = ((eta * b0 - 1) // ps) % pN
        others = [e for e in etas if e != eta]
        for k in range(len(others) + 1):
            for sub in combinations(others, k):
                fams.append(dict(eta=eta % pN, einv=pow(eta, -1, pN), b0=b0, off=(kap + ell * sum(sub)) % pN, sign=(-1) ** k))
    return dict(p=p, ell=ell, s=s, f=f, N=N, u=u, pN=pN, pu=pu, ps=ps, fams=fams)

def row_terms(S, rho):
    ell, pN, pu, ps = S["ell"], S["pN"], S["pu"], S["ps"]
    out = []
    for F in S["fams"]:
        i0 = F["einv"] * (rho - F["off"]) % pu
        L = []
        for i in range(i0, ell, pu):
            e = (F["off"] + F["eta"] * i) % pN
            assert e % pu == rho
            L.append((i, (e // pu) % ps))
        out.append(L)
    return out

def centered(x, m):
    x %= m
    return x - m if x > m // 2 else x

def verify(S, cfg):
    d, rho0, K = cfg
    ell, pN, pu, ps = S["ell"], S["pN"], S["pu"], S["ps"]
    if K > ell or d % ell == 0:
        return False
    steps = [centered(F["einv"] * d, pN) for F in S["fams"]]
    base = None
    for t in range(K):
        rho = rho0 + t * d
        if not 0 <= rho < pu:
            return False
        T = row_terms(S, rho)
        norm = [[(i - t * st, m) for i, m in L] for L, st in zip(T, steps)]
        if base is None:
            base = norm
            cols = sum(len(L) for L in norm)
            if cols == 0 or K < 2 * cols:
                return False
            keys = {}
            for L, st, F in zip(norm, steps, S["fams"]):
                if L and st % ell == 0:
                    return False
                for i, m in L:
                    y = (-(F["b0"] + ps * i) * d * pow(st, -1, ell)) % ell      # pole in the coordinate x - x0
                    keys[y] = keys.get(y, 0) + 1
            if 1 not in keys.values():
                return False
        elif norm != base:
            return False
    return True

def euclid(m, a):
    seq = [(m, 0), (a, 1)]
    while seq[-1][0]:
        q = seq[-2][0] // seq[-1][0]
        seq.append((seq[-2][0] - q * seq[-1][0], seq[-2][1] - q * seq[-1][1]))
    return seq[:-1]

def find(p, ell, n, tries=60):
    S = setup(p, ell, n)
    if S["u"] < 1:
        return None
    pu = S["pu"]; rng = random.Random(ell * 1000 + n)
    eta1 = S["fams"][-1]["eta"] if p == 5 else next(F["eta"] for F in S["fams"] if F["eta"] != 1)
    ds = sorted({abs(v[0]) for v in euclid(S["pN"], eta1) if 0 < abs(v[0]) < pu})
    cmax = len(S["fams"]) * (ell // pu + 1)
    for d in ds:
        if d % ell == 0 or 2 * d > pu:
            continue
        for it in range(tries):
            rho0 = rng.randrange(min(pu, ell)) if it % 2 == 0 else rng.randrange(pu)     # rows with a term of the first family
            cols = sum(len(L) for L in row_terms(S, rho0))
            K = 2 * cols
            if cols == 0 or rho0 + (K - 1) * d >= pu:
                continue
            if verify(S, (d, rho0, K)):
                return (d, rho0, K)
    return None

def n_c(p, ell):
    s, f = params(p, ell); n0 = bound(p, ell, s)
    n = n0
    while n - 1 >= 2 * s and find(p, ell, n - 1) is not None:
        n -= 1
    return s, f, n0, n

if __name__ == "__main__":
    from sympy import primerange
    p, lo, hi = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]); verbose = len(sys.argv) > 4
    a = b = c = 0
    for ell in primerange(max(lo, 3), hi):
        if ell == p:
            continue
        s, f, n0, nc = n_c(p, ell)
        c += 1; a += n0 - 1; b += nc - 1
        if verbose:
            print(ell, s, f, "old bound =", n0, "n_c =", nc)
    print(f"p={p}: primes in [{lo},{hi}): {c}; layers to certify with the old bound: {a}; with n_c: {b}; ratio {b / max(a, 1):.3f}")
