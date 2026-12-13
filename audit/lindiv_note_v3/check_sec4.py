#!/usr/bin/env python3
"""Section 4 of the note (third draft).
 (a) constants of Sections 4.1-4.4 (exact where possible, mpmath 50 digits otherwise; floating values are not proofs);
 (b) Lemma 4.2 by exhaustive search;  (c) Lemma 4.3 (1) as an identity in A, (2) by brute force, and the finite
     check of Theorem 4.5 for small ell;  (d) conclusions of Theorems 4.4/4.5 at n = n_5(ell), n_5(ell)+1 through
     equivalence (2) and Proposition 3.3;
 (e) Lemmas 4.7, 4.11, 4.15: the construction of the proofs carried out step by step (own LLL-based search for the
     lattice points), every inequality stated in the proofs checked, the assumptions of Lemma 3.4 checked from the
     definitions, and gcd(S~(a), S~(a'), Phi_{p^s}) = 1.
"""
import sys, itertools
sys.path.insert(0, "audit/lindiv_note_v3")
from common3 import *
from flint import nmod_poly, fmpz_mat
import mpmath as mp
mp.mp.dps = 50
bad = 0


def rep(ok, msg):
    global bad
    if not ok:
        bad += 1
        print("PROBLEM:", msg)


# ---------------- (a) constants ----------------
rho = (1 + mp.sqrt(5)) / 2
k11 = mp.sqrt(24 * rho / 25)
k13 = mp.sqrt(mp.mpf(2) / 3) * (2 + mp.sqrt(3)) ** 0.25 * mp.sqrt(mp.mpf(4) / 3)
print("kappa_0(11) =", mp.nstr(k11, 12), " (2/sqrt5)sqrt(rho)sqrt(6/5) =", mp.nstr(2 / mp.sqrt(5) * mp.sqrt(rho) * mp.sqrt(mp.mpf(6) / 5), 12))
print("13*kappa_0(11) =", mp.nstr(13 * k11, 10), "< 16.21:", 13 * k11 < 16.21)
print("kappa_0(13) =", mp.nstr(k13, 12), "; 12*kappa_0(13) =", mp.nstr(12 * k13, 10), "< 15.73:", 12 * k13 < 15.73)
rep(13 * k11 < mp.mpf("16.21") and 12 * k13 < mp.mpf("15.73"), "kappa constants")
rep(191 ** 2 == 36481, "36481")
rep(1621 ** 4 == int(mp.nint(mp.mpf("16.21") ** 4 * 10 ** 8)) and 1573 ** 4 == int(mp.nint(mp.mpf("15.73") ** 4 * 10 ** 8)), "1621^4, 1573^4")
# p=7: n >= 3s+4 ; p=11: n >= 5s+6 ; p=13: n >= 5s+6 (ell >= 3)
rep(100 * 7 ** 4 < 36481 * 9 <= 100 * 7 ** 5, "p=7: 7^4 < 364.81*9 <= 7^5")
rep(10 ** 8 * 11 ** 6 < 1621 ** 4 * 3 ** 4 <= 10 ** 8 * 11 ** 7, "p=11: n>=5s+6")
rep(10 ** 8 * 13 ** 6 < 1573 ** 4 * 3 ** 4 <= 10 ** 8 * 13 ** 7, "p=13: n>=5s+6 and 10^8 13^6 < 1573^4 3^4")
# p=7 constants
t = mp.mpf(2) / 3
rep(abs((mp.mpf("2.1") - t) - mp.mpf(43) / 30) < 1e-40 and abs((mp.mpf("2.1") + t) - mp.mpf(83) / 30) < 1e-40, "43/30, 83/30")
rep(abs((mp.mpf("1.05") + t) - mp.mpf(103) / 60) < 1e-40, "103/60")
rep(abs(4 * (mp.mpf(103) / 60 + t) - mp.mpf(143) / 15) < 1e-40 and mp.mpf(143) / 15 < mp.mpf("9.54") < mp.mpf("19.1") / 2, "143/15 < 9.54 < 19.1/2")
rep(mp.mpf(43) / 60 > t, "D_1/2 > kappa")
# p=11 inequality H/2 - 3b/8 - 17k/8 = 5/16 (H - 6.5k) with b = 3k + (H-6.5k)/2
for H, k in [(mp.mpf(10), mp.mpf(1)), (mp.mpf(7.3), mp.mpf(0.9))]:
    th = (H - 6.5 * k) / 2; b = 3 * k + th
    rep(abs(H / 2 - 3 * b / 8 - 17 * k / 8 - mp.mpf(5) / 16 * (H - 6.5 * k)) < 1e-40, "5/16 identity")
    th = (H - 6 * k) / 2; b = 3 * k + th
    rep(abs(b / 4 + 9 * k / 4 - (3 * k + th / 4)) < 1e-40 and abs(H / 2 - (3 * k + th)) < 1e-40, "p=13 identities")
# units: epsilon_0 and 1+zeta_12
z5 = [mp.exp(2j * mp.pi * k / 5) for k in (1, 2)]
e = [abs(1 + z + z ** 4) for z in z5]
rep(abs(e[0] - rho) < 1e-40 and abs(e[1] - 1 / rho) < 1e-40, "epsilon_0")
z12 = [mp.exp(2j * mp.pi * k / 12) for k in (1, 5)]
rep(abs(abs(1 + z12[0]) / abs(1 + z12[1]) - (2 + mp.sqrt(3))) < 1e-40 and abs(abs(1 + z12[0]) * abs(1 + z12[1]) - 1) < 1e-40, "1+zeta_12")
# map z -> (lambda(zeta^i z))_{i<4} unimodular; projection length sqrt(2/3)
pw = {0: [1, 0, 0, 0], 1: [0, 1, 0, 0], 2: [0, 0, 1, 0], 3: [0, 0, 0, 1]}
for k in range(4, 8):   # zeta^4 = zeta^2 - 1
    prev2 = pw[k - 2]; prev4 = pw[k - 4]
    pw[k] = [x - y for x, y in zip(prev2, prev4)]
Mx = fmpz_mat([[pw[i + j][0] for j in range(4)] for i in range(4)])
rep(abs(Mx.det()) == 1, "lambda map unimodular")
nrm = (1, -1, 1)   # V_even = {(x,y,y-x)} is orthogonal to (1,-1,1)
rep(all(abs(mp.sqrt(1 - mp.mpf(nrm[i]) ** 2 / 3) - mp.sqrt(mp.mpf(2) / 3)) < 1e-40 for i in range(3)), "projection length")
# covering radius bound of Z^n_0 by the rounding of Step 3 (random test, n = 5 and 3)
import random
rng = random.Random(5)
for nn, bound in ((5, mp.mpf(6) / 5), (3, mp.mpf(2) / 3)):
    worst = 0
    for _ in range(20000):
        tt = [rng.uniform(-3, 3) for _ in range(nn - 1)]
        tt.append(-sum(tt))
        m = [int(mp.floor(x)) for x in tt]
        r = [x - y for x, y in zip(tt, m)]
        kk = int(round(sum(r)))
        order = sorted(range(nn), key=lambda i: -r[i])
        pt = list(m)
        for i in order[:kk]:
            pt[i] += 1
        worst = max(worst, sum((x - y) ** 2 for x, y in zip(tt, pt)))
        rep(sum(pt) == 0, "rounding gives a point of Z^n_0")
    print(f"Step 3 rounding, n={nn}: largest squared distance in 20000 random points = {worst:.4f} (bound {float(bound):.4f})")
    rep(worst <= bound + 1e-9, "covering radius bound")
# vertices: max over 0<=j<=k<=j'<=n of (k-j)(j'-k)/(j'-j) equals k(n-k)/n
for nn in (5, 3):
    for kk in range(nn + 1):
        mx = max([mp.mpf((kk - j) * (jp - kk)) / (jp - j) for j in range(kk + 1) for jp in range(kk, nn + 1) if jp > j] + [0])
        rep(abs(mx - mp.mpf(kk * (nn - kk)) / nn) < 1e-40, "vertex maximum")

# ---------------- (b) Lemma 4.2 ----------------
def lemma42(ell, N, s):
    P = 5 ** N
    iota = [d for d in delta_group(5, N - 1) if d % 5 == 2][0]   # iota^2 = -1 mod 5^N
    assm = ell * mp.mpf(5) ** (mp.mpf(N + s) / 2) / mp.sqrt(2) <= mp.mpf(P) / 4 - 1
    table = set()
    for x in range(1, P):
        if x % 5 == 0:
            continue
        xp = iota * x % P
        table.add((x % 5 ** s, x % ell, xp % ell, int(2 * x < P), int(2 * xp < P)))
    missing = 0
    for b in range(1, 5 ** s, 5):
        for y1 in range(ell):
            for yi in range(ell):
                for h1 in (0, 1):
                    for hi in (0, 1):
                        if (b, y1, yi, h1, hi) not in table:
                            missing += 1
    return assm, missing


for ell, N, s in [(3, 3, 1), (3, 4, 1), (7, 5, 2), (7, 6, 2), (11, 4, 1), (11, 5, 1), (13, 4, 1), (13, 5, 1), (19, 5, 1), (3, 6, 3)]:
    assm, missing = lemma42(ell, N, s)
    print(f"Lemma 4.2: ell={ell} N={N} s={s}: assumption {assm}, combinations without x: {missing}")
    if assm:
        rep(missing == 0, f"Lemma 4.2 {ell},{N},{s}")


# ---------------- (c) Lemma 4.3 and Theorem 4.5 ----------------
def V1(ell, s, U, y, h, e):
    ps = 5 ** s
    w1 = W(ell, ps, U, 1, y, h, e)
    w2 = W(ell, ps, U, 1, (1 - y) % ell, 1 - h, (-e) % ps)
    out = list(w1)
    for k in range(ps):
        out[(k - e) % ps] = (out[(k - e) % ps] + w2[k]) % ell
    return out


def polypow_mod(v, ell, ps, P):
    A = nmod_poly(v, ell) % P
    return A ** ps % P


for ell in [3, 7, 11, 13, 19, 31, 41, 43, 101, 149]:
    s, f = invariants(5, ell)
    ps = 5 ** s
    U = (ell * ps - 3) // 2
    i2 = pow(2, -1, ell)
    # (1)
    for e in [1, 2, ps - 1]:
        if e % 5 == 0:
            continue
        for y in range(ell):
            if y == i2:
                continue
            d = [(a - b) % ell for a, b in zip(V1(ell, s, U, y, 1, e), V1(ell, s, U, y, 0, e))]
            r = [0] * ps
            r[((U + 1) * e) % ps] = 2 * pow((y - i2) % ell, -1, ell) % ell
            rep(d == r, f"Lemma 4.3(1) ell={ell} e={e} y={y}")
    # (2) / finite check of Theorem 4.5
    Ps = [P for P, _ in phi_poly(ps, ell).factor()[1]]
    nonconst = all(len(set(tuple(polypow_mod(V1(ell, s, U, y, h, 1), ell, ps, P).coeffs())
                               for y in range(ell) for h in (0, 1))) > 1 for P in Ps)
    gtest = phi_poly(ps, ell)
    base = nmod_poly(V1(ell, s, U, 0, 0, 1), ell) ** ps
    for y in range(ell):
        for h in (0, 1):
            gtest = gtest.gcd(nmod_poly(V1(ell, s, U, y, h, 1), ell) ** ps - base)
    big = ell - 1 > ps * (ps - 1)
    print(f"Lemma 4.3(2)/Thm 4.5: ell={ell} (s,f)=({s},{f}) ell-1>5^s(5^s-1): {big}; map non-constant for all i: {nonconst}; gcd criterion: {gtest.degree() == 0}")
    rep(nonconst == (gtest.degree() == 0), "Theorem 4.5 gcd criterion equivalence")
    if big:
        rep(nonconst, "Lemma 4.3(2)")


# ---------------- (d) conclusions of Theorems 4.4/4.5 ----------------
def conclusion(p, ell, n):
    s, f = invariants(p, ell)
    M = p ** (n + 1)
    Ps = [P for P, _ in phi_poly(p ** s, ell).factor()[1]]
    found = {i: False for i in range(len(Ps))}
    g = p + 1
    a = 1
    for k in range(p ** (n - s)):
        S = nmod_poly(Stilde_formula(p, ell, n, s, a), ell)
        for i, P in enumerate(Ps):
            if not found[i] and S % P != 0:
                found[i] = True
        if all(found.values()):
            return True, k
        a = a * g % M
    return False, None


for ell in [3, 7, 11, 13, 19, 29, 31]:
    n0 = n_p(5, ell)
    for n in (n0, n0 + 1):
        ok, k = conclusion(5, ell, n)
        print(f"Thm 4.4/4.5 conclusion: p=5 ell={ell} n={n} (n_5={n0}): right side of (2) holds: {ok} (k up to {k})")
        rep(ok, f"conclusion p=5 ell={ell} n={n}")


# ---------------- (e) Lemmas 4.7, 4.11, 4.15 ----------------
def lll_rows(rows):
    m = fmpz_mat(rows).lll()
    return [[int(m[i, j]) for j in range(m.ncols())] for i in range(m.nrows())]


def closest(basis, target, crit, rad=1):
    """basis rows (ints), target (mpf list); try Babai and neighbours, return the point minimizing crit."""
    B = mp.matrix(basis)
    T = mp.matrix(target)
    G = B * B.T
    c = mp.lu_solve(G, B * T)
    c0 = [int(mp.nint(x)) for x in c]
    best = None
    for dlt in itertools.product(range(-rad, rad + 1), repeat=len(basis)):
        co = [a + b for a, b in zip(c0, dlt)]
        pt = [sum(co[i] * basis[i][j] for i in range(len(basis))) for j in range(len(basis[0]))]
        val = crit(pt)
        if best is None or val < best[0]:
            best = (val, pt)
    return best


def dist_HZ(x, H):
    r = mp.fmod(x, H)
    return min(r, H - r)


def check_lemma34(p, n, s, ell, a1, a2):
    M = p ** (n + 1)
    q1, _ = quantities(p, n, s, a1)
    q2, _ = quantities(p, n, s, a2)
    Pi = p ** (n - s + 1) % ell
    ok = True
    for d in q1:
        xt, x, E, e, h = q1[d]
        xt2, x2, E2, e2, h2 = q2[d]
        ok &= (E == E2 and x % ell == x2 % ell and e == e2)
        if d not in (1, M - 1):
            ok &= (h == h2)
    ok &= (q1[1][4] == 1 and q2[1][4] == 0 and (2 * (q1[1][1] % ell) - Pi) % ell != 0)
    ok &= (a1 % p == 1 and a2 % p == 1 and 0 < a1 < M and 0 < a2 < M)
    S1 = nmod_poly(Stilde_formula(p, ell, n, s, a1), ell)
    S2 = nmod_poly(Stilde_formula(p, ell, n, s, a2), ell)
    U = (ell * p ** s - 3) // 2
    E1, e1, y1 = q1[1][2], q1[1][3], q1[1][1] % ell
    r = [0] * p ** s
    r[((U + 1 - E1) * e1) % p ** s] = 2 * pow((y1 - Pi * pow(2, -1, ell)) % ell, -1, ell) % ell
    diff_ok = ((S1 - S2) - nmod_poly(r, ell)) % (nmod_poly([0, 1], ell) ** (p ** s) - 1) == 0
    g3 = S1.gcd(S2).gcd(phi_poly(p ** s, ell)).degree() == 0
    return ok, diff_ok, g3


def lemma47(ell, n):
    p = 7
    s, f = invariants(p, ell)
    M = p ** (n + 1); N = n - s + 1
    a = ell * mp.mpf(7) ** (mp.mpf(n + 1 + s) / 2)
    H = mp.mpf(7) ** N / 2; kap = 2 * a / 3
    om = [d for d in delta_group(p, n) if order_mod(d, M) == 3][0]
    L = 7 ** s * ell
    basis = lll_rows([[L, om * L % (M * ell)], [0, M * ell]])
    Q = lambda u, w: u * u + u * w + w * w
    t0 = [mp.mpf("2.1") * a, mp.mpf("-1.05") * a]
    val, D = closest(basis, t0, lambda pt: Q(pt[0] - t0[0], pt[1] - t0[1]))
    rep(val <= a * a / 3, "p=7: D within a/sqrt3")
    D1, Dw = D; Dw2 = -D1 - Dw
    rep(mp.mpf(43) / 30 * a <= D1 <= mp.mpf(83) / 30 * a and abs(Dw) <= mp.mpf(103) / 60 * a and abs(Dw2) <= mp.mpf(103) / 60 * a, "p=7 D bounds")
    rep(D1 % L == 0 and Dw % L == 0 and Dw2 % L == 0 and (Dw - om * D1) % M == 0 and (Dw2 - om * om * D1) % M == 0, "p=7 D congruences")
    u0 = H - mp.mpf(D1) / 2
    w0 = None
    for k in range(1, 4000):
        w = H + H * k / 4000
        if dist_HZ(w, H) > abs(Dw) + kap and dist_HZ(u0 + w, H) > abs(Dw2) + kap:
            w0 = w; break
    rep(w0 is not None, "p=7 w0 exists")
    # coset: u = 1 mod 7^s, u = 0 mod ell, w = om u mod M, w = 0 mod ell
    ub = next(x for x in range(L) if x % 7 ** s == 1 and x % ell == 0)
    wb = (om * ub % M) * ell * pow(ell, -1, M) % (M * ell)   # = om*ub mod M, = 0 mod ell
    val, Dp = closest(basis, [u0 - ub, w0 - wb], lambda pt: Q(pt[0] + ub - u0, pt[1] + wb - w0))
    rep(val <= a * a / 3, "p=7: coset point within a/sqrt3")
    x1 = ub + Dp[0]; xw = wb + Dp[1]
    rep(H - D1 < x1 < H and H < xw < 2 * H and dist_HZ(xw, H) > abs(Dw) and dist_HZ(x1 + xw, H) > abs(Dw2), "p=7 positions")
    al = x1; al2 = x1 + D1
    rep(H < al2 < 2 * H, "p=7 second integer")
    rep((xw - om * al) % M == 0 and 0 < xw < M, "p=7 xw is x~_omega")
    xw2 = M - x1 - xw
    rep((xw2 - om * om * al) % M == 0 and 0 < xw2 < M, "p=7 x~_omega^2")
    rep((xw + Dw - om * al2) % M == 0 and mp.floor(xw / H) == mp.floor((xw + Dw) / H) and (xw2 + Dw2 - om * om * al2) % M == 0
        and mp.floor(xw2 / H) == mp.floor((xw2 + Dw2) / H), "p=7 x~'_delta = x~_delta + D_delta")
    return check_lemma34(p, n, s, ell, al, al2)


def lemma411(ell, n):
    p = 11
    s, f = invariants(p, ell)
    M = p ** (n + 1); N = n - s + 1
    a = ell * mp.mpf(11) ** (mp.mpf(3 * n + 3 + s) / 4)
    kap = k11 * a; H = mp.mpf(11) ** N / 2
    rep(H > 6.5 * kap, "p=11 H > 6.5 kappa")
    th = (H - 6.5 * kap) / 2; b = 3 * kap + th
    om = [d for d in delta_group(p, n) if order_mod(d, M) == 5][0]
    L = 11 ** s * ell
    full = lambda v: v + [-sum(v)]
    gens = [full([L] + [pow(om, i, M) * L % (M * ell) for i in (1, 2, 3)])] + \
           [full([0] + [M * ell if j == i else 0 for j in (1, 2, 3)]) for i in (1, 2, 3)]
    basis = lll_rows(gens)
    tt = [b, -b / 4, -b / 4, -b / 4, -b / 4]
    val, D = closest(basis, tt, lambda pt: max(abs(pt[i] - tt[i]) for i in range(5)))
    rep(val <= kap, f"p=11: D within kappa (ratio {mp.nstr(val / kap, 3)})")
    rep(2 * kap + th <= D[0] <= 4 * kap + th < H and all(abs(D[i]) <= b / 4 + kap for i in range(1, 5)), "p=11 D bounds")
    rep(all(D[i] % L == 0 for i in range(5)) and all((D[i] - pow(om, i, M) * D[0]) % M == 0 for i in range(5)), "p=11 D in Lambda, divisibility")
    x0 = next(x for x in range(L) if x % 11 ** s == 1 and x % ell == 0)
    xs = [x0] + [pow(om, i, M) * x0 % M for i in (1, 2, 3, 4)]
    rep(sum(xs) % M == 0, "sum x* = 0 mod M")
    xs[1] += M - sum(xs)
    js = [None, 2 * 11 ** s - 3, 0, 0, 0]
    u = [H - mp.mpf(D[0]) / 2] + [(js[i] + mp.mpf(1) / 2) * H + mp.mpf(D[0]) / 8 for i in (1, 2, 3, 4)]
    rep(abs(sum(u) - M) < 1e-20, "sum u = M")
    tgt = [u[i] - xs[i] for i in range(5)]
    val, Dp = closest(basis, tgt, lambda pt: max(abs(pt[i] - tgt[i]) for i in range(5)))
    rep(val <= kap, f"p=11: coset point within kappa (ratio {mp.nstr(val / kap, 3)})")
    xt = [xs[i] + Dp[i] for i in range(5)]
    al = xt[0]; al2 = al + D[0]
    rep(H - D[0] < al < H and H < al2 < 2 * H, "p=11 first/second integer")
    for i in (1, 2, 3, 4):
        I0 = js[i] * H; I1 = (js[i] + 1) * H
        rep(I0 < xt[i] < I1 and min(xt[i] - I0, I1 - xt[i]) >= H / 2 - mp.mpf(D[0]) / 8 - kap and I0 < xt[i] + D[i] < I1, f"p=11 position {i}")
        rep((xt[i] - pow(om, i, M) * al) % M == 0 and (xt[i] + D[i] - pow(om, i, M) * al2) % M == 0, f"p=11 residues {i}")
    rep(H / 2 - mp.mpf(D[0]) / 8 - kap - max(abs(D[i]) for i in (1, 2, 3, 4)) >= mp.mpf(5) / 16 * (H - 6.5 * kap) - 1e-20, "p=11 5/16 bound")
    return check_lemma34(p, n, s, ell, al, al2)


def lemma415(ell, n):
    p = 13
    s, f = invariants(p, ell)
    M = p ** (n + 1); N = n - s + 1
    a = ell * mp.mpf(13) ** (mp.mpf(3 * n + 3 + s) / 4)
    kap = k13 * a; H = mp.mpf(13) ** N / 2
    rep(H > 6 * kap, "p=13 H > 6 kappa")
    th = (H - 6 * kap) / 2; b = 3 * kap + th
    om = [d for d in delta_group(p, n) if order_mod(d, M) == 12][0]
    rep(pow(om, 6, M) == M - 1 and (pow(om, 4, M) - pow(om, 2, M) + 1) % M == 0, "omega^6=-1, omega^4=omega^2-1")
    L = 13 ** s * ell
    full = lambda v: v + [v[2] - v[0], v[3] - v[1]]
    gens = [full([L] + [pow(om, i, M) * L % (M * ell) for i in (1, 2, 3)])] + \
           [full([0] + [M * ell if j == i else 0 for j in (1, 2, 3)]) for i in (1, 2, 3)]
    basis = lll_rows(gens)
    tt = [b, 0, b / 2, 0, -b / 2, 0]
    val, D = closest(basis, tt, lambda pt: max(abs(pt[i] - tt[i]) for i in range(6)))
    rep(val <= kap, f"p=13: D within kappa (ratio {mp.nstr(val / kap, 3)})")
    rep(D[2] > 0 > D[4] and all(abs(D[i]) <= kap for i in (1, 3, 5)) and 2 * kap < D[0] <= H / 2 + kap < H, "p=13 D bounds")
    rep(all(D[i] % ell == 0 for i in range(6)) and D[0] % L == 0 and all((D[i] - pow(om, i, M) * D[0]) % M == 0 for i in range(6)), "p=13 D in Lambda")
    x0 = next(x for x in range(L) if x % 13 ** s == 1 and x % ell == 0)
    xs = [x0] + [pow(om, i, M) * x0 % M for i in (1, 2, 3)]
    xs = xs + [xs[2] - xs[0], xs[3] - xs[1]]
    D0 = mp.mpf(D[0])
    u = [H - D0 / 2, H / 3, 3 * H / 2 - D0 / 4, 5 * H / 3, H / 2 + D0 / 4, 4 * H / 3]
    rep(abs(u[4] - (u[2] - u[0])) < 1e-20 and abs(u[5] - (u[3] - u[1])) < 1e-20, "u in V")
    tgt = [u[i] - xs[i] for i in range(6)]
    val, Dp = closest(basis, tgt, lambda pt: max(abs(pt[i] - tgt[i]) for i in range(6)))
    rep(val <= kap, f"p=13: coset point within kappa (ratio {mp.nstr(val / kap, 3)})")
    xt = [xs[i] + Dp[i] for i in range(6)]
    al = xt[0]; al2 = al + D[0]
    rep(H - D[0] < al < H and H < al2 < 2 * H, "p=13 first/second integer")
    for i in range(1, 6):
        rep(0 < xt[i] < M and (xt[i] - pow(om, i, M) * al) % M == 0 and (xt[i] + D[i] - pow(om, i, M) * al2) % M == 0
            and mp.floor(xt[i] / H) == mp.floor((xt[i] + D[i]) / H) and mp.frac(xt[i] / H) != 0 and mp.frac((xt[i] + D[i]) / H) != 0, f"p=13 position/residue {i}")
    rep(xt[2] > H and xt[2] + D[2] < 2 * H and xt[4] < H and xt[4] + D[4] > 0, "p=13 four inequalities")
    return check_lemma34(p, n, s, ell, al, al2)


runs = [(lemma47, 7, [3, 5, 13, 29, 43, 19, 31, 97]), (lemma411, 11, [3, 5, 7, 23, 43, 241]),
        (lemma415, 13, [3, 5, 7, 17, 53, 79, 677])]
for fn, p, ells in runs:
    for ell in ells:
        n0 = n_p(p, ell)
        for n in (n0, n0 + 1):
            ok, dok, g3 = fn(ell, n)
            s, f = invariants(p, ell)
            print(f"p={p} ell={ell} (s,f)=({s},{f}) n={n} (n_p={n0}): Lemma 3.4 assumptions {ok}, difference formula {dok}, gcd(S~,S~',Phi)=1 {g3}", flush=True)
            rep(ok and dok and g3, f"two-point construction p={p} ell={ell} n={n}")
print(f"problems: {bad}")
