#!/usr/bin/env python3
"""Audit (p = 11), Lemma K of README_p11.md section 3: auditor's own checks (no import of the author's programs).

1. Covering radius of A_4 = Z^5_0 is <= sqrt(6/5): exact proof by rounding + convexity (vertex enumeration).
   Also: the sup-norm factor 2/sqrt5 on R^5_0 is attained by (4,-1,-1,-1,-1).
2. For several (ell, n): a basis of Lambda written from the definition; membership of every basis vector,
   index = M^3 11^s ell^4 (determinant), stability under sigma; a generator beta of the ideal a with
   |N(beta)| = c^4 is found, Lambda = beta Z^5_0 is checked (same determinant, containment), the balancing by
   phi = 1 + zeta + zeta^4 is done and max(|s1 beta|, |s2 beta|)/c <= sqrt(golden) is checked (numerically,
   mpmath 50 digits); random targets: a lattice point within sup distance kappa_0 c is found.
"""
import sys, random
from fractions import Fraction
from itertools import product
import mpmath as mp
from flint import fmpz_mat, fmpz_poly

mp.mp.dps = 150
P = 11
GOLD = (1 + mp.sqrt(5)) / 2
KAPPA0 = mp.sqrt(24 * GOLD / 25)


def covering_A4():
    """max over vertices of P_k of f(phi) = sum_{i<k} (1-phi_i)^2 + sum_{i>=k} phi_i^2"""
    best = Fraction(0); arg = None
    for k in range(0, 5):
        verts = []
        verts.append([Fraction(1)] * k + [Fraction(0)] * (5 - k))
        for a in range(0, k):
            for b in range(k + 1, 6):
                mu = Fraction(k - a, b - a)
                verts.append([Fraction(1)] * a + [mu] * (b - a) + [Fraction(0)] * (5 - b))
        for ph in verts:
            if sum(ph) != k:
                raise RuntimeError("vertex sum")
            val = sum((1 - ph[i]) ** 2 for i in range(k)) + sum(ph[i] ** 2 for i in range(k, 5))
            if val > best:
                best, arg = val, (k, ph)
    return best, arg


def covering_A4_random(trials=200000, seed=1):
    """random t in R^5_0, nearest point of Z^5_0 by the rounding rule; max distance^2 (should be <= 6/5)"""
    rng = random.Random(seed); mx = 0.0
    for _ in range(trials):
        t = [rng.uniform(-3, 3) for _ in range(5)]
        a = sum(t) / 5; t = [x - a for x in t]
        import math
        m = [math.floor(x) for x in t]; ph = [x - y for x, y in zip(t, m)]
        k = round(sum(ph))
        order = sorted(range(5), key=lambda i: -ph[i])
        x = m[:]
        for i in order[:k]:
            x[i] += 1
        d2 = sum((ti - xi) ** 2 for ti, xi in zip(t, x))
        mx = max(mx, d2)
    return mx


def mu10(M):
    g = pow(2, M // P, M)
    return [pow(g, k, M) for k in range(10)]


def omega_of(M):
    w = [d for d in mu10(M) if pow(d, 5, M) == 1 and d % P == 4]
    if len(w) != 1:
        raise RuntimeError("omega")
    return w[0]


def sf(ell):
    f = 1; x = ell % P
    while x != 1:
        x = x * ell % P; f += 1
    t = ell ** f - 1; s = 0
    while t % P == 0:
        t //= P; s += 1
    return s, f


def basis(ell, n, s):
    """rows (D_0..D_4) spanning Lambda: D_0 = 11^s ell a, D_i = w_i D_0 + M ell b_i (i=1,2,3), D_4 = -sum"""
    M = P ** (n + 1); om = omega_of(M); q = P ** s * ell
    rows = [[q] + [pow(om, i, M) * q for i in (1, 2, 3)], [0, M * ell, 0, 0], [0, 0, M * ell, 0], [0, 0, 0, M * ell]]
    return [r + [-sum(r)] for r in rows], om, M


def in_lambda(D, ell, n, s, om, M):
    return (sum(D) == 0 and D[0] % (P ** s * ell) == 0 and all(d % ell == 0 for d in D)
            and all((D[i] - pow(om, i, M) * D[0]) % M == 0 for i in range(5)))


def det4(rows):
    return abs(fmpz_mat([r[:4] for r in rows]).det())


def to_O(D):
    """D = z.v, v = e0 - e1, z = sum_{k<4} a_k zeta^k  ->  a_k = D_0 + ... + D_k"""
    a = []; acc = 0
    for k in range(4):
        acc += D[k]; a.append(acc)
    if -acc != D[4]:
        raise RuntimeError("not in Z^5_0")
    return a


def from_O(a):
    """z = sum_k a_k zeta^k (any length) -> z.v in Z^5_0, with sigma^k v = e_k - e_{k+1}"""
    D = [0] * 5
    for k, ak in enumerate(a):
        D[k % 5] += ak; D[(k + 1) % 5] -= ak
    return D


PHI5 = fmpz_poly([1, 1, 1, 1, 1])


def norm(a):
    """exact: N(z) = det of multiplication by z on Z[zeta_5] in the basis 1, zeta, zeta^2, zeta^3"""
    cols = [mulO(list(a), [0] * k + [1]) for k in range(4)]
    return int(fmpz_mat([[cols[j][i] for j in range(4)] for i in range(4)]).det())


def emb(a, k):
    x = mp.exp(2j * mp.pi * k / 5)
    return sum(c * x ** i for i, c in enumerate(a))


def mulO(a, b):
    c = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i + j] += x * y
    # reduce mod Phi_5 to degree < 4
    for d in range(len(c) - 1, 3, -1):
        t = c[d]
        if t:
            c[d] = 0
            for i in range(1, 5):
                c[d - i] -= t
    return (c + [0] * 4)[:4]


def check_ell_n(ell, n, rng, ntarget=300):
    s, f = sf(ell)
    rows, om, M = basis(ell, n, s)
    out = {}
    out['members'] = all(in_lambda(r, ell, n, s, om, M) for r in rows)
    idx = det4(rows)
    out['index_ok'] = idx == M ** 3 * P ** s * ell ** 4
    out['sigma_stable'] = all(in_lambda([r[4], r[0], r[1], r[2], r[3]], ell, n, s, om, M) for r in rows)
    B = fmpz_mat(rows).lll()
    B = [[int(B[i, j]) for j in range(5)] for i in range(4)]
    c4 = M ** 3 * P ** s * ell ** 4
    beta = None
    for co in product(range(-1, 2), repeat=4):
        if not any(co):
            continue
        D = [sum(co[i] * B[i][j] for i in range(4)) for j in range(5)]
        a = to_O(D)
        if abs(norm(a)) == c4:
            beta = a; break
    out['beta_found'] = beta is not None
    if beta is None:
        return s, out
    # Lambda = beta Z^5_0 : the images of beta * zeta^k v (k<4) lie in Lambda and have determinant c^4
    gens = [from_O(mulO(beta, [0] * k + [1])) for k in range(4)]
    out['beta_gens_in_Lambda'] = all(in_lambda(g, ell, n, s, om, M) for g in gens)
    out['beta_det'] = det4(gens) == c4
    # balancing
    c = mp.mpf(ell) * mp.power(P, mp.mpf(3 * n + 3 + s) / 4)
    unit = [0, 0, -1, -1]       # 1 + zeta + zeta^4 = -zeta^2 - zeta^3
    inv_unit = [-1, 0, -1, -1]  # zeta + zeta^4 = phi - 1 = phi^{-1}
    for k in (1, 2, 3, 4):
        if abs(emb(mulO(unit, inv_unit), k) - 1) > 1e-30:
            raise RuntimeError("inverse unit")
    if abs(emb(unit, 1) - GOLD) > 1e-30 or abs(abs(emb(unit, 2)) - 1 / GOLD) > 1e-30:
        raise RuntimeError("unit")
    b = beta
    ratio = abs(emb(b, 1)) / abs(emb(b, 2))
    m = int(mp.nint(-mp.log(ratio) / (2 * mp.log(GOLD))))
    out['m'] = m
    for _ in range(abs(m)):
        b = mulO(b, unit if m > 0 else inv_unit)
    r1, r2 = abs(emb(b, 1)), abs(emb(b, 2))
    out['balanced_ratio'] = float(r1 / r2)
    out['opnorm_over_c'] = float(max(r1, r2) / c)
    out['opnorm_ok'] = max(r1, r2) <= mp.sqrt(GOLD) * c * (1 + mp.mpf(10) ** -30)
    out['norm_same'] = abs(norm(b)) == c4
    # random targets: find a point of Lambda within sup distance kappa0 c
    kap = KAPPA0 * c
    G = [[sum(B[i][k] * B[j][k] for k in range(5)) for j in range(4)] for i in range(4)]
    Gm = mp.matrix(G)
    worst = mp.mpf(0)
    okall = True
    for _ in range(ntarget):
        t = [mp.mpf(rng.uniform(-1, 1)) * M ** 2 for _ in range(5)]
        a_ = sum(t) / 5; t = [x - a_ for x in t]
        rhs = mp.matrix([sum(B[i][k] * t[k] for k in range(5)) for i in range(4)])
        co = mp.lu_solve(Gm, rhs)
        base = [int(mp.nint(co[i])) for i in range(4)]
        best = None
        for dd in product(range(-1, 2), repeat=4):
            cc = [base[i] + dd[i] for i in range(4)]
            D = [sum(cc[i] * B[i][j] for i in range(4)) for j in range(5)]
            sup = max(abs(D[j] - t[j]) for j in range(5))
            if best is None or sup < best:
                best = sup
        worst = max(worst, best / c)
        if best > kap:
            okall = False
    out['targets_within_kappa'] = okall
    out['worst_sup_over_c'] = float(worst)
    return s, out


if __name__ == "__main__":
    best, arg = covering_A4()
    print("A_4 rounding bound: max squared error over vertices =", best, "at", arg, "; 6/5 =", Fraction(6, 5), best == Fraction(6, 5))
    print("random check of the rounding rule, max d^2 =", covering_A4_random())
    x = [4, -1, -1, -1, -1]
    print("sup factor attained by (4,-1,-1,-1,-1):", 4 / mp.sqrt(sum(t * t for t in x)), "= 2/sqrt5 =", 2 / mp.sqrt(5))
    print("kappa0 =", KAPPA0, " 13 kappa0 =", 13 * KAPPA0, " < 16.21:", 13 * KAPPA0 < mp.mpf('16.21'))
    rng = random.Random(7)
    cases = [(3, 3), (3, 16), (5, 5), (5, 12), (7, 13), (23, 2), (23, 15), (43, 17), (233, 9), (727, 22), (2663, 14),
             (2663, 28), (45989, 19), (45989, 42), (99991, 30), (999983, 31)]
    for ell, n in cases:
        s, out = check_ell_n(ell, n, rng, ntarget=100)
        print(ell, n, "s=%d" % s, out, flush=True)
