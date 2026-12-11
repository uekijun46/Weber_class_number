#!/usr/bin/env python3
"""Audit (p = 13): Lemma K13, Proposition F, Lemmas L13 and D of README_p13.md, checked from the definitions.
Written by the auditor (adapted from lindiv/audit_p11/l11.py). No import of the author's programs.

St_def(alpha):  the definition  St(alpha) = sum_{m < 13^s} c(delta*alpha*gamma^m) Y^m, gamma = 14^(13^(n-s)), with
   c = sum over a = delta*alpha*gamma^m mod M (delta in mu_12), 0 < a < F/2, ell !| a, of a^{-1} in F_ell,
   F = ell M, M = 13^(n+1).  Computed directly (numpy over t for a = r + M t). Cost 12 * 13^s * ell / 2 terms, no n.
St_formula(alpha): the closed formula of Proposition F (README.md section 4, README_p7.md section 2).

usage:  l13.py consts          exact checks of the constants of Lemma K13 / L13 (rational arithmetic)
        l13.py lattice         Lemma K13 at several (ell, n): Lambda, index, tau-stability, generator beta,
                               operator norm on V (numerically), balancing by 1+zeta, random targets
        l13.py propF           Proposition F: definition vs formula
        l13.py lemmaL13 ELLS   construction of Lemma L13 at n = n_1, n_1 + 1; all hypotheses of Lemma D
                               from the definitions; the difference St(a) - St(a') from the formula and (when
                               feasible) from the definition; gcd(St(a), St(a'), Phi_{13^s}) = 1 from the definition
        l13.py random K SEED   construction at n = n_1 for K random ells of each s (s = 1..5), Lemma D hypotheses
Checks are explicit if-statements (no assert).
"""
import sys, random
from fractions import Fraction as Fr
from itertools import product
import numpy as np
import mpmath as mp
from flint import fmpz_mat, nmod_poly

mp.mp.dps = 80
P = 13
G = 14
RHO = 2 + mp.sqrt(3)
KAPPA0 = mp.sqrt(mp.mpf(2) / 3) * RHO ** (mp.mpf(1) / 4) * mp.sqrt(mp.mpf(4) / 3)


def sf(ell):
    f = 1; x = ell % P
    while x != 1:
        x = x * ell % P; f += 1
    t = ell ** f - 1; s = 0
    while t % P == 0:
        t //= P; s += 1
    return s, f


def n1(ell, s):
    e = 0
    while 10 ** 8 * P ** e < (1573 * ell) ** 4:
        e += 1
    return 5 * s - 1 + e


def mu12(M):
    g = pow(2, M // P, M)
    out = [pow(g, k, M) for k in range(12)]
    if len(set(out)) != 12 or any(pow(a, 12, M) != 1 for a in out):
        raise RuntimeError("mu12")
    return out


def omega_of(M, res=2):
    w = [d for d in mu12(M) if d % P == res]
    if len(w) != 1 or pow(w[0], 6, M) != M - 1:
        raise RuntimeError("omega")
    return w[0]


# ---------------- definitions ----------------

def St_def(ell, n, s, alpha):
    M = P ** (n + 1); F = ell * M; D = P ** s
    gamma = pow(G, P ** (n - s), M)
    inv = np.zeros(ell, dtype=np.int64)
    for a in range(1, ell):
        inv[a] = pow(a, -1, ell)
    Mm = M % ell
    vec = [0] * D
    beta = alpha % M
    Dl = mu12(M)
    tmax = (ell + 1) // 2 + 1
    tt = np.arange(tmax, dtype=np.int64)
    for m in range(D):
        acc = 0
        for d in Dl:
            r = d * beta % M
            cnt = -(-(F - 2 * r) // (2 * M))      # number of t >= 0 with 2(r + M t) < F
            res = (r % ell + Mm * tt[:cnt]) % ell
            acc += int(inv[res].sum())
        vec[m] = acc % ell
        beta = beta * gamma % M
    return vec


def St_def_slow(ell, n, s, alpha):
    """plain loop version for small cases (cross-check of St_def)"""
    M = P ** (n + 1); F = ell * M; D = P ** s
    gamma = pow(G, P ** (n - s), M)
    vec = [0] * D
    beta = alpha % M
    for m in range(D):
        acc = 0
        for d in mu12(M):
            a = d * beta % M
            while 2 * a < F:
                if a % ell:
                    acc += pow(a, -1, ell)
                a += M
        vec[m] = acc % ell
        beta = beta * gamma % M
    return vec


def data(ell, n, s, alpha):
    M = P ** (n + 1); N = n - s + 1; pN = P ** N; D = P ** s
    v = ((pow(G, P ** (n - s), P ** (N + s)) - 1) // pN) % D
    out = []
    for d in mu12(M):
        xt = d * alpha % M
        x = xt % pN
        out.append((d, xt // pN, x % ell, 1 if 2 * x < pN else 0, pow(x * v, -1, D)))
    return out


def St_formula(ell, n, s, alpha):
    N = n - s + 1; pN = P ** N; D = P ** s
    Pi = pN % ell; U = (ell * D - 3) // 2
    inv = [0] + [pow(a, -1, ell) for a in range(1, ell)]
    vec = [0] * D
    for (d, E, y, h, e) in data(ell, n, s, alpha):
        for u in range(U + h + 1):
            den = (y + Pi * u) % ell
            if den:
                vec[(e * u - E * e) % D] += inv[den]
    return [x % ell for x in vec]


def rand_alpha(rng, n):
    M = P ** (n + 1)
    while True:
        a = rng.randrange(1, M)
        if a % P == 1:
            return a


def propF():
    rng = random.Random(13)
    # (ell, n): (s,f) of ell is printed
    cases = [(3, 1), (3, 2), (3, 5), (3, 12), (5, 1), (5, 3), (5, 9), (7, 2), (7, 14), (17, 3), (17, 11), (29, 2),
             (29, 6), (53, 1), (53, 7), (79, 4), (103, 3), (103, 10), (157, 5), (19, 3), (19, 8), (23, 3), (23, 20),
             (191, 3), (191, 6), (239, 7), (677, 3), (677, 5), (1601, 4), (2003, 9)]
    allok = True
    for ell, n in cases:
        s, f = sf(ell)
        if n < 2 * s - 1:
            continue
        cost = 12 * P ** s * ell // 2
        k = 20 if cost < 3e5 else 3
        ok = 0
        for i in range(k):
            a = rand_alpha(rng, n)
            sd = St_def(ell, n, s, a)
            if i == 0 and cost < 1e5 and sd != St_def_slow(ell, n, s, a):
                print("St_def != St_def_slow", ell, n); allok = False
            if sd == St_formula(ell, n, s, a):
                ok += 1
        allok &= ok == k
        print(f"propF ell={ell} n={n} (s,f)=({s},{f}): {ok}/{k} agree", flush=True)
    for ell, n in [(19, 2), (23, 2), (191, 2), (239, 3), (239, 5)]:
        s, f = sf(ell)
        if n >= 2 * s - 1 or n < s:
            continue
        bad = sum(St_def(ell, n, s, a) != St_formula(ell, n, s, a) for a in (rand_alpha(rng, n) for _ in range(10)))
        print(f"outside hypothesis n>=2s-1: ell={ell} n={n} s={s}: {bad}/10 disagree", flush=True)
    print("propF all agree:", allok)


# ---------------- lattice ----------------

def tau(x):
    return [x[1], x[2], x[3], x[4], x[5], -x[0]]


def ext(x4):
    """(x0..x3) -> point of Gamma"""
    return [x4[0], x4[1], x4[2], x4[3], x4[2] - x4[0], x4[3] - x4[1]]


def in_Lambda(D, ell, n, s, om):
    M = P ** (n + 1)
    return (D[4] == D[2] - D[0] and D[5] == D[3] - D[1] and D[0] % (P ** s * ell) == 0
            and all(d % ell == 0 for d in D) and all((D[i] - pow(om, i, M) * D[0]) % M == 0 for i in range(6)))


def lam_basis(ell, n, s, om):
    M = P ** (n + 1); q = P ** s * ell
    rows4 = [[q] + [pow(om, i, M) * q for i in (1, 2, 3)], [0, M * ell, 0, 0], [0, 0, M * ell, 0], [0, 0, 0, M * ell]]
    rows = [ext(r) for r in rows4]
    B = fmpz_mat(rows).lll()
    return [[int(B[i, j]) for j in range(6)] for i in range(4)], rows4


def closest_sup(B, t, off, rad=2):
    tt = [t[j] - off[j] for j in range(6)]
    Gm = mp.matrix([[sum(B[i][k] * B[j][k] for k in range(6)) for j in range(4)] for i in range(4)])
    rhs = mp.matrix([sum(B[i][k] * tt[k] for k in range(6)) for i in range(4)])
    co = mp.lu_solve(Gm, rhs)
    base = [int(mp.nint(co[i])) for i in range(4)]
    best = None
    for dd in product(range(-rad, rad + 1), repeat=4):
        cc = [base[i] + dd[i] for i in range(4)]
        X = [off[j] + sum(cc[i] * B[i][j] for i in range(4)) for j in range(6)]
        sup = max(abs(X[j] - t[j]) for j in range(6))
        if best is None or sup < best[1]:
            best = (X, sup)
    return best


# O = Z[zeta_12] with basis 1, z, z^2, z^3, z^4 = z^2 - 1
def omul(a, b):
    c = [0] * 7
    for i in range(4):
        for j in range(4):
            c[i + j] += a[i] * b[j]
    for k in (6, 5, 4):           # z^k = z^(k-2) - z^(k-4)
        c[k - 2] += c[k]; c[k - 4] -= c[k]; c[k] = 0
    return c[:4]


def onorm(a):
    rows = []
    e = [1, 0, 0, 0]
    for k in range(4):
        rows.append(omul(a, e))
        e = omul(e, [0, 1, 0, 0])
    return int(fmpz_mat(rows).det())


def iota(a):
    """O -> Gamma, z -> (lambda(zeta^i z))_{i<6}"""
    out = []
    w = list(a)
    for i in range(6):
        out.append(w[0]); w = omul(w, [0, 1, 0, 0])
    return out


def emb(a, k):
    z = mp.exp(1j * mp.pi * k / 6)
    return sum(a[i] * z ** i for i in range(4))


def iota_inv(D):
    # D_i = lambda(zeta^i z): solve 4x4 integer system with the Hankel matrix (det +-1)
    A = fmpz_mat([[iota([1 if j == k else 0 for j in range(4)])[i] for k in range(4)] for i in range(4)])
    sol = A.solve(fmpz_mat([[D[i]] for i in range(4)]))
    return [int(sol[i, 0]) for i in range(4)]


def consts():
    print("== exact constants ==")
    # tau on V and tau^4 = tau^2 - 1: symbolic check on a basis of Gamma
    basis = [ext(r) for r in ([1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1])]
    ok = True
    for x in basis:
        y = tau(x)
        ok &= (y[4] == y[2] - y[0] and y[5] == y[3] - y[1])
        t2 = tau(tau(x)); t4 = tau(tau(t2))
        ok &= all(t4[i] == t2[i] - x[i] for i in range(6))
    print("tau preserves Gamma, tau^4 = tau^2 - 1 on Gamma:", ok)
    A = [[iota([1 if j == k else 0 for j in range(4)])[i] for k in range(4)] for i in range(4)]
    print("matrix O -> (D0..D3):", A, "det", int(fmpz_mat(A).det()))
    lam = []
    e = [1, 0, 0, 0]
    for k in range(7):
        lam.append(e[0]); e = omul(e, [0, 1, 0, 0])
    print("lambda(zeta^k), k=0..6:", lam)
    # iota commutes with tau
    okc = all(iota(omul([0, 1, 0, 0], a)) == tau(iota(a)) for a in ([1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1], [3, -1, 4, 2]))
    print("iota(zeta z) = tau(iota z):", okc)
    # Gram matrix of Gamma
    Gm = [[sum(a * b for a, b in zip(x, y)) for y in basis] for x in basis]
    print("Gram of Gamma in basis e(x0..x3):", Gm)
    print("even part basis (1,0,-1),(0,1,1) Gram [[2,-1],[-1,2]] = A2; odd part the same")
    # squared lengths of projections of e_i to V: V^perp = span(n_e, n_o), n_e = (1,0,-1,0,1,0), n_o = (0,1,0,-1,0,1)
    ne = [1, 0, -1, 0, 1, 0]; no = [0, 1, 0, -1, 0, 1]
    pl = [Fr(1) - Fr(ne[i] ** 2, 3) - Fr(no[i] ** 2, 3) for i in range(6)]
    print("|P_V e_i|^2:", [str(x) for x in pl])
    # covering radius of A2 via the rounding argument (as in README_p11 section 3) for Z^3_0, which is isometric to
    # {(a,b,b-a)} by flipping the sign of the middle coordinate
    worst = Fr(0)
    for k in range(3):
        verts = []
        # vertices of {1>=r1>=r2>=r3>=0, sum = k}
        for a_ in range(4):
            for b_ in range(a_ + 1, 4):
                if a_ <= k <= b_ and b_ > a_:
                    mu = Fr(k - a_, b_ - a_)
                    verts.append([Fr(1)] * a_ + [mu] * (b_ - a_) + [Fr(0)] * (3 - b_))
            if a_ == k:
                verts.append([Fr(1)] * a_ + [Fr(0)] * (3 - a_))
        for r in verts:
            f = sum((1 - r[i]) ** 2 for i in range(k)) + sum(r[i] ** 2 for i in range(k, 3))
            worst = max(worst, f)
    print("A2 rounding: max squared error over vertices =", worst)
    # unit 1+zeta
    u = [1, 1, 0, 0]
    print("N(1+zeta) =", onorm(u), " inverse:", end=" ")
    # find inverse of 1+zeta: (1+z)^-1 = ? search small
    inv = None
    for c in product(range(-2, 3), repeat=4):
        if omul(u, list(c)) == [1, 0, 0, 0]:
            inv = c
    print(inv)
    print("|s1(1+z)| =", mp.nstr(abs(emb(u, 1)), 15), "=2cos(pi/12)", mp.nstr(2 * mp.cos(mp.pi / 12), 15),
          " |s5(1+z)| =", mp.nstr(abs(emb(u, 5)), 15), "=2cos(5pi/12)", mp.nstr(2 * mp.cos(5 * mp.pi / 12), 15),
          " ratio", mp.nstr(abs(emb(u, 1)) / abs(emb(u, 5)), 15), "2+sqrt3", mp.nstr(RHO, 15))
    # kappa0 and 12 kappa0 < 15.73 exactly:  (12 kappa0)^4 = 12^4 * (8/9)^2 * (2+sqrt3);  need (2+sqrt3) < Q
    Q = Fr(1573, 100) ** 4 / (Fr(12) ** 4 * Fr(64, 81))
    q = Q - 2
    print("kappa0 =", mp.nstr(KAPPA0, 20), " 12 kappa0 =", mp.nstr(12 * KAPPA0, 20))
    print("12 kappa0 < 15.73 (exact): Q - 2 =", float(q), "> 0 and (Q-2)^2 > 3:", q > 0 and q * q > 3)
    # Horie-Horie comparison and n+1-5s >= 7
    print("(15.73/6)^4 =", mp.nstr((mp.mpf('15.73') / 6) ** 4, 8), " log13 of it", mp.nstr(mp.log((mp.mpf('15.73') / 6) ** 4, 13), 6))
    print("4 log13(15.73*3) =", mp.nstr(4 * mp.log(mp.mpf('15.73') * 3, 13), 10),
          " exact: 10^8 13^6 < 1573^4 3^4:", 10 ** 8 * 13 ** 6 < 1573 ** 4 * 3 ** 4)
    print("2^12 mod 169 =", pow(2, 12, 169))
    # density of Corollary B13: classes mod 169
    cl = [a for a in range(169) if a % 13 and pow(a, 12, 169) != 1 and pow(a, 2, 13) != 1]
    print("Cor B13 classes mod 169:", len(cl), "/ 156")


def lattice():
    rng = random.Random(1313)
    cases = [(3, 11), (3, 20), (5, 12), (7, 12), (19, 18), (23, 9), (29, 14), (239, 32), (677, 20),
             (5431, 32), (5051, 37), (99991, 25), (999983, 26), (220861, 48)]
    worstr = 0
    for ell, n in cases:
        s, f = sf(ell)
        M = P ** (n + 1)
        rep = {}
        for res in (2, 6, 7, 11):
            om = omega_of(M, res)
            B, rows4 = lam_basis(ell, n, s, om)
            okb = all(in_Lambda(ext(r), ell, n, s, om) for r in rows4)
            okt = all(in_Lambda(tau(b), ell, n, s, om) for b in B)
            det = int(fmpz_mat(rows4).det())
            c4 = M ** 3 * P ** s * ell ** 4
            rep[res] = (okb, okt, abs(det) == c4)
        om = omega_of(M, 2)
        B, rows4 = lam_basis(ell, n, s, om)
        c4 = M ** 3 * P ** s * ell ** 4
        c = mp.mpf(ell) * mp.power(P, mp.mpf(3 * n + 3 + s) / 4)
        # generator beta: search small combinations of LLL vectors
        beta = None
        for co in product(range(-1, 2), repeat=4):
            D = [sum(co[i] * B[i][j] for i in range(4)) for j in range(6)]
            if not any(D):
                continue
            z = iota_inv(D)
            if iota(z) != D:
                raise RuntimeError("iota_inv")
            if abs(onorm(z)) == c4:
                beta = z; break
        if beta is None:
            print(f"ell={ell} n={n}: no generator found among small combos"); continue
        # Lambda = beta Gamma exactly: iota(beta zeta^k) in Lambda and det = c^4
        gens = [iota(omul(beta, [1 if j == k else 0 for j in range(4)])) for k in range(4)]
        okg = all(in_Lambda(g, ell, n, s, om) for g in gens) and abs(int(fmpz_mat([g[:4] for g in gens]).det())) == c4
        # balance by u = 1+zeta (or its inverse)
        u = [1, 1, 0, 0]; ui = [0, 0, 1, -1]
        if omul(u, ui) != [1, 0, 0, 0]:
            raise RuntimeError("unit inverse")
        b = list(beta)
        for _ in range(400):
            r = abs(emb(b, 1)) / abs(emb(b, 5))
            if r > mp.sqrt(RHO):
                b = omul(b, ui)
            elif r < 1 / mp.sqrt(RHO):
                b = omul(b, u)
            else:
                break
        r = abs(emb(b, 1)) / abs(emb(b, 5))
        mx = max(abs(emb(b, 1)), abs(emb(b, 5)))
        # operator norm of multiplication by b on V, computed as a 6x6 matrix acting on V (numerically)
        Bm = np.zeros((6, 6))
        T = np.zeros((6, 6))
        for j in range(6):
            e = [0] * 6; e[j] = 1
            T[:, j] = tau(e)
        Tk = np.eye(6)
        for k in range(4):
            Bm += float(b[k]) * Tk
            Tk = T @ Tk
        Vb = np.array([ext(r_) for r_ in ([1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1])], dtype=float).T
        Qv, _ = np.linalg.qr(Vb)
        opn = np.linalg.svd(Qv.T @ Bm @ Qv, compute_uv=False)
        # random targets
        kap = KAPPA0 * c
        worst = 0
        for _ in range(30):
            a4 = [rng.uniform(-1, 1) * float(c) * 5 for _ in range(4)]
            t = ext(a4)
            X, sup = closest_sup(B, t, [0] * 6)
            worst = max(worst, float(sup / c))
        worstr = max(worstr, worst)
        print(f"ell={ell} n={n} (s,f)=({s},{f}) basis/tau/index by omega mod 13: {rep}  generator ok {okg}  "
              f"balanced ratio {mp.nstr(r, 5)}  max|sigma b|/c {mp.nstr(mx / c, 6)} (<= rho^(1/4)={mp.nstr(RHO ** 0.25, 6)})  "
              f"svd on V / c {[round(float(x / c), 5) for x in opn]} vs |s1|,|s5| /c "
              f"{mp.nstr(abs(emb(b, 1)) / c, 5)},{mp.nstr(abs(emb(b, 5)) / c, 5)}  random targets worst sup/c {worst:.4f} (kappa0={mp.nstr(KAPPA0, 6)})",
              flush=True)
    # covering radius of Gamma numerically (random points, rounding in each A2)
    w = 0
    rr = random.Random(5)
    for _ in range(100000):
        x = [rr.uniform(-3, 3) for _ in range(4)]
        t = ext(x)
        best = None
        base = [int(np.floor(v)) for v in x]
        for d in product(range(0, 2), repeat=4):
            g = ext([base[i] + d[i] for i in range(4)])
            dist = sum((g[i] - t[i]) ** 2 for i in range(6))
            if best is None or dist < best:
                best = dist
        w = max(w, best)
    print(f"Gamma: max over 1e5 random points of squared distance to nearest of 16 candidates: {w:.5f} (4/3 = 1.33333)")


# ---------------- Lemma L13 ----------------

def construct(ell, n, res=2):
    s, f = sf(ell)
    M = P ** (n + 1); N = n - s + 1; pN = P ** N
    H = mp.mpf(pN) / 2
    c = mp.mpf(ell) * mp.power(P, mp.mpf(3 * n + 3 + s) / 4)
    kap = KAPPA0 * c
    rep = {'H>6kappa': H > 6 * kap, 'n>=2s-1': n >= 2 * s - 1}
    theta = (H - 6 * kap) / 2; T = 3 * kap + theta
    om = omega_of(M, res)
    B, _ = lam_basis(ell, n, s, om)
    t = [T, 0, T / 2, 0, -T / 2, 0]
    Dv, sup = closest_sup(B, t, [0] * 6)
    rep['D_sup/kappa'] = round(float(sup / kap), 3)
    rep['D_in_Lambda'] = in_Lambda(Dv, ell, n, s, om)
    rep['D_bounds'] = (2 * kap + theta <= Dv[0] <= 4 * kap + theta and all(abs(Dv[i]) <= kap for i in (1, 3, 5))
                       and T / 2 - kap <= Dv[2] <= T / 2 + kap and -T / 2 - kap <= Dv[4] <= -T / 2 + kap
                       and Dv[2] > 0 and Dv[4] < 0)
    q = P ** s
    x0 = next(x for x in range(0, q * ell, ell) if x % q == 1)
    xs = [x0] + [pow(om, i, M) * x0 % M for i in (1, 2, 3)]
    xs = ext(xs)
    D0 = mp.mpf(Dv[0])
    u = [H - D0 / 2, H / 2 - H / 6, 3 * H / 2 - D0 / 4, 3 * H / 2 + H / 6, H / 2 + D0 / 4, 3 * H / 2 - H / 6]
    if abs(u[4] - (u[2] - u[0])) > 1e-40 * H or abs(u[5] - (u[3] - u[1])) > 1e-40 * H:
        raise RuntimeError("u not in V")
    X, sup2 = closest_sup(B, u, xs)
    rep['base_sup/kappa'] = round(float(sup2 / kap), 3)
    rep['X_in_C'] = (X[4] == X[2] - X[0] and X[5] == X[3] - X[1] and all((X[i] - pow(om, i, M) * X[0]) % M == 0 for i in range(6))
                     and X[0] % q == 1 and X[0] % ell == 0 and all((X[i] - xs[i]) % ell == 0 for i in range(6)))
    # positions: interval index of X_i and X_i + D_i (in units of H; strictly inside)
    want = [None, 0, 1, 1, 0, 1]
    okpos = 0 < X[0] < H and H < X[0] + Dv[0] < 2 * H
    for i in range(1, 6):
        lo, hi = want[i] * H, (want[i] + 1) * H
        okpos &= lo < X[i] < hi and lo < X[i] + Dv[i] < hi
    rep['positions'] = okpos
    # X_i = omega^i alpha mod M and omega^i alpha' mod M = X_i + D_i
    a1 = X[0]; a2 = X[0] + Dv[0]
    rep['residues'] = all(X[i] == pow(om, i, M) * a1 % M and X[i] + Dv[i] == pow(om, i, M) * a2 % M for i in range(6))
    return s, f, a1, a2, rep


def check_lemmaD(ell, n, s, a1, a2):
    M = P ** (n + 1); N = n - s + 1; pN = P ** N
    Pi = pN % ell
    d1 = {d: (E, y, h, e) for (d, E, y, h, e) in data(ell, n, s, a1)}
    d2 = {d: (E, y, h, e) for (d, E, y, h, e) in data(ell, n, s, a2)}
    one, mone = 1, M - 1
    rep = {}
    rep['range'] = 0 < a1 < M and 0 < a2 < M and a1 % P == 1 and a2 % P == 1
    rep['E,y,e equal (all 12 delta)'] = all(d1[d][0] == d2[d][0] and d1[d][1] == d2[d][1] and d1[d][3] == d2[d][3] for d in d1)
    rep['h equal off +-1'] = all(d1[d][2] == d2[d][2] for d in d1 if d not in (one, mone))
    rep['h1=1,h1p=0'] = d1[one][2] == 1 and d2[one][2] == 0
    rep['y1!=Pi/2'] = (2 * d1[one][1] - Pi) % ell != 0
    return rep, d1[one]


def rhs_lemmaD(ell, s, n, E1, y1, e1):
    D = P ** s; U = (ell * D - 3) // 2; Pi = P ** (n - s + 1) % ell
    vec = [0] * D
    vec[((U + 1 - E1) * e1) % D] = 2 * pow((y1 - Pi * pow(2, -1, ell)) % ell, -1, ell) % ell
    return vec


def phi_poly(r, ell):
    D = P ** r
    c = [0] * D
    for k in range(P):
        c[k * D // P] = 1
    return nmod_poly(c, ell)


def lemmaL13(ells, defmax=6e7):
    for ell in ells:
        s, f = sf(ell)
        top = n1(ell, s)
        for n in (top, top + 1):
            s, f, a1, a2, rep = construct(ell, n)
            repD, (E1, y1, h1, e1) = check_lemmaD(ell, n, s, a1, a2)
            rhs = rhs_lemmaD(ell, s, n, E1, y1, e1)
            res = {}
            if ell * P ** s < 4e6:
                fd = [(x - y) % ell for x, y in zip(St_formula(ell, n, s, a1), St_formula(ell, n, s, a2))]
                res['formula diff=RHS'] = fd == rhs
            cost = 12 * P ** s * ell // 2
            if cost < defmax:
                S1 = St_def(ell, n, s, a1); S2 = St_def(ell, n, s, a2)
                dd = [(x - y) % ell for x, y in zip(S1, S2)]
                res['definition diff=RHS'] = dd == rhs
                g = nmod_poly(S1, ell).gcd(nmod_poly(S2, ell)).gcd(phi_poly(s, ell))
                res['gcd(S1,S2,Phi)=1 (definition)'] = g.degree() == 0
            allok = all(v for k, v in rep.items() if isinstance(v, bool)) and all(repD.values()) and all(res.values())
            print(f"ell={ell} (s,f)=({s},{f}) n1={top} n={n}: ALLOK={allok} {rep} {repD} {res}", flush=True)


def random_check(K, seed):
    import cert13
    rng = random.Random(seed)
    pr = [int(q) for q in cert13.sieve(10 ** 6) if q not in (2, 13)]
    bys = {}
    for q in pr:
        bys.setdefault(sf(q)[0], []).append(q)
    worst = 0; nok = 0; tot = 0
    for s in sorted(bys):
        pick = bys[s] if len(bys[s]) <= K else rng.sample(bys[s], K)
        for ell in pick:
            top = n1(ell, s)
            for res in (2, 7):
                _, f, a1, a2, rep = construct(ell, top, res)
                repD, _ = check_lemmaD(ell, top, s, a1, a2)
                ok = all(v for k, v in rep.items() if isinstance(v, bool)) and all(repD.values())
                tot += 1; nok += ok
                worst = max(worst, rep['D_sup/kappa'], rep['base_sup/kappa'])
                if not ok:
                    print("FAIL", ell, s, top, res, rep, repD, flush=True)
        print(f"s={s}: {len(pick)} ells done (omega = 2 and 7 mod 13)", flush=True)
    print(f"random: {nok}/{tot} constructions OK, worst sup error / kappa {worst:.3f}")


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == 'consts':
        consts()
    elif cmd == 'lattice':
        lattice()
    elif cmd == 'propF':
        propF()
    elif cmd == 'lemmaL13':
        lemmaL13([int(x) for x in sys.argv[2].split(',')], float(sys.argv[3]) if len(sys.argv) > 3 else 6e7)
    elif cmd == 'random':
        random_check(int(sys.argv[2]), int(sys.argv[3]))
