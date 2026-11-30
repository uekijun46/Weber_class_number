#!/usr/bin/env python3
"""Experiment (2026-11-30, not audited): explicit configurations for the Cauchy-matrix argument, p = 5.
NOTES_short_form.md, section 5 and 7.  For (ell, n) a configuration is (v, v2, rho0, K):
v = (d, d'), v2 = (d2, d2') a basis of {(x, y): x = iota*y mod 5^N}; rows rho0 + t*d + k*d2 (0 <= t < K, k = 0, 1).
find(ell, n) searches (Euclid sequence of (5^N, iota) for v, v2; arcs between the cut points; a lattice point
in the resulting rectangle) and then VERIFIES the configuration from the definition of the four families
(row_terms): along the rows every family keeps its number of terms and its powers of theta', and the indices
i move by d (families A, B) or d' (families C, D).  Needs K >= 2 * (number of columns) and a term of A or B.
usage: cauchy5b.py lo hi [v]     (all primes ell in [lo, hi); prints n_c(ell) and statistics)
"""
import sys
from units3 import params, n0_p5

def setup(ell, n):
    s, f = params(5, ell)
    N = n + 1 - s; u = N - s
    M = 5 ** (n + 1); pN = 5 ** N; pu = 5 ** u; ps = 5 ** s
    iM = pow(2, 5 ** n, M); iota = iM % pN
    b0 = pow(iM, -1, ps); kappa = ((iM * b0 - 1) // ps) % pN
    return dict(ell=ell, s=s, f=f, N=N, u=u, pN=pN, pu=pu, ps=ps, iota=iota, kappa=kappa,
                lamB=iota * ell % pN, iinv=pow(iota, -1, pu))

def row_terms(S, rho):
    ell, pN, pu, iota, kappa, lamB, iinv = (S[k] for k in ("ell", "pN", "pu", "iota", "kappa", "lamB", "iinv"))
    out = {}
    for fam, i0, ex in (("A", rho, lambda i: i), ("B", (rho - lamB) % pu, lambda i: i + lamB),
                        ("C", iinv * (rho - kappa) % pu, lambda i: kappa + iota * i),
                        ("D", iinv * (rho - kappa - ell) % pu, lambda i: kappa + ell + iota * i)):
        L = []
        for i in range(i0, ell, pu):
            e = ex(i) % pN
            assert e % pu == rho
            L.append((i, (e // pu) % S["ps"]))
        out[fam] = L
    return out

def euclid(m, a):
    seq = [(m, 0), (a, 1)]
    while seq[-1][0]:
        q = seq[-2][0] // seq[-1][0]
        seq.append((seq[-2][0] - q * seq[-1][0], seq[-2][1] - q * seq[-1][1]))
    return seq[:-1]

def lattice_point(S, R1, R2, I1, I2):
    """a point (rho, i) with rho = kappa + iota*i mod 5^u, R1 <= rho <= R2, I1 <= i <= I2, or None"""
    pu, iota, kappa = S["pu"], S["iota"] % S["pu"], S["kappa"] % S["pu"]
    if R1 > R2 or I1 > I2:
        return None
    g = min(euclid(pu, iota), key=lambda v: v[0] * v[0] + v[1] * v[1])
    a, b = g; nn = a * a + b * b
    cx = (R1 + R2) // 2 - kappa; cy = (I1 + I2) // 2
    k1 = (cx * a + cy * b) // nn; k2 = (-cx * b + cy * a) // nn
    for e1 in (-1, 0, 1, 2):
        for e2 in (-1, 0, 1, 2):
            x = kappa + (k1 + e1) * a - (k2 + e2) * b; y = (k1 + e1) * b + (k2 + e2) * a
            if R1 <= x <= R2 and I1 <= y <= I2:
                return x, y
    return None

def find(ell, n):
    S = setup(ell, n)
    if S["u"] < 1:
        return None
    pu, pN = S["pu"], S["pN"]
    lp = ell % pu; lam = S["lamB"] % pu; cD = S["iinv"] * ell % pu
    cnt = lambda x: (ell - x + pu - 1) // pu if x < ell else 0
    arcs = lambda cuts: [(c, d) for c, d in zip(sorted(set(cuts)), sorted(set(cuts))[1:] + [pu]) if d > c]
    seq = euclid(pN, S["iota"])
    cands = []
    for k in range(1, len(seq)):
        cands += [(seq[k], seq[k - 1]), (seq[k - 1], seq[k])]
    for (R1, R2) in arcs([0, lp, lam, (lam + lp) % pu]):
        cA, cB = cnt(R1), cnt((R1 - lam) % pu)
        if cA + cB == 0:
            continue
        for (I1, I2) in arcs([0, lp, cD, (cD + lp) % pu]):
            cols = cA + cB + cnt(I1) + cnt((I1 - cD) % pu)
            K = 2 * cols; two = cols > cA + cB
            for (d, dp), (d2, d2p) in cands:
                if d % ell == 0 or dp % ell == 0 or abs(d) >= pu or abs(dp) >= pu:
                    continue
                ks = (0, 1) if two else (0,)
                xr = [t * d + k * d2 for t in (0, K - 1) for k in ks]
                xi = [t * dp + k * d2p for t in (0, K - 1) for k in ks]
                pt = lattice_point(S, R1 - min(xr), R2 - 1 - max(xr), I1 - min(xi), I2 - 1 - max(xi))
                if pt is None:
                    continue
                cfg = (d, dp, d2, d2p, pt[0], K, two)
                if verify(S, cfg):
                    return cfg
    return None

def verify(S, cfg):
    d, dp, d2, d2p, rho0, K, two = cfg
    ell, pu, pN = S["ell"], S["pu"], S["pN"]
    if (d - S["iota"] * dp) % pN or (d2 - S["iota"] * d2p) % pN or abs(d * d2p - dp * d2) != pN:
        return False
    if d % ell == 0 or dp % ell == 0 or K > ell:
        return False
    base = None
    for k in ((0, 1) if two else (0,)):
        for t in range(K):
            rho = rho0 + t * d + k * d2
            if not 0 <= rho < pu:
                return False
            T = row_terms(S, rho)
            norm = {fam: [(i - (t * (d if fam in "AB" else dp) + k * (d2 if fam in "AB" else d2p)), m) for i, m in T[fam]] for fam in T}
            if base is None:
                base = norm
                cols = sum(len(v) for v in norm.values())
                if len(norm["A"]) + len(norm["B"]) == 0 or K < 2 * cols or (not two and len(norm["C"]) + len(norm["D"])):
                    return False
            elif norm != base:
                return False
    return True

def n_c(ell):
    s, f = params(5, ell); n0 = n0_p5(ell, s)
    n = n0
    while n - 1 >= 2 * s and find(ell, n - 1) is not None:
        n -= 1
    return s, f, n0, n

if __name__ == "__main__":
    from sympy import primerange
    lo, hi = int(sys.argv[1]), int(sys.argv[2]); verbose = len(sys.argv) > 3
    tot_old = tot_new = cnt_ = 0
    for ell in primerange(max(lo, 3), hi):
        if ell == 5:
            continue
        s, f, n0, nc = n_c(ell)
        cnt_ += 1; tot_old += n0 - 1; tot_new += nc - 1
        if verbose:
            print(ell, s, f, "n0 =", n0, "n_c =", nc)
    print(f"primes in [{lo},{hi}): {cnt_}; layers to certify with n0: {tot_old}; with n_c: {tot_new}; ratio {tot_new / max(tot_old, 1):.3f}")
