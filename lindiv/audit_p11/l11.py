#!/usr/bin/env python3
"""Audit (p = 11): Proposition F and Lemmas L11, D of README_p11.md, checked from the definitions.
No import of the author's programs.

St_def(alpha):  the definition  St(alpha) = sum_{m < 11^s} c_{j + m 11^(n-s)} Y^m  (alpha = g^j, g = 12), with
   c_j = sum_{0 < a < F/2, ell !| a, a = delta g^j mod M, delta in mu_10} a^{-1} in F_ell,  F = ell M, M = 11^(n+1).
   Computed directly: the a's in the class of delta*alpha*gamma^m (gamma = g^(11^(n-s))) are r + M t, r = that residue.
   Cost 10 * 11^s * ell / 2 terms, independent of n; so the definition can be evaluated at n = n_1.
St_formula(alpha): the closed formula of Proposition F.

usage:  l11.py propF        Proposition F: definition vs formula for random alpha at many (ell, n), incl. large n
        l11.py lemmaL11     construction of Lemma L11 at n = n_1, n_1 + 1 for several ell; all hypotheses of Lemma D
                            from the definitions; difference St(alpha) - St(alpha') from the definition (when cheap)
                            and from the formula, against 2 Y^((U+1-E_1) e_1)/(y_1 - Pi/2)
"""
import sys, random
from itertools import product
import mpmath as mp
from flint import fmpz_mat, nmod_poly

mp.mp.dps = 120
P = 11
G = 12
GOLD = (1 + mp.sqrt(5)) / 2
KAPPA0 = mp.sqrt(24 * GOLD / 25)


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
    while 10 ** 8 * P ** e < (1621 * ell) ** 4:
        e += 1
    return 5 * s - 1 + e


def mu10(M):
    g = pow(2, M // P, M)
    out = [pow(g, k, M) for k in range(10)]
    if len(set(out)) != 10:
        raise RuntimeError("mu10")
    return out


def St_def(ell, n, s, alpha):
    M = P ** (n + 1); F = ell * M; D = P ** s
    gamma = pow(G, P ** (n - s), M)
    inv = [0] + [pow(a, -1, ell) for a in range(1, ell)]
    vec = [0] * D
    beta = alpha % M
    Dl = mu10(M)
    for m in range(D):
        acc = 0
        for d in Dl:
            a = d * beta % M
            while 2 * a < F:
                r = a % ell
                if r:
                    acc += inv[r]
                a += M
        vec[m] = acc % ell
        beta = beta * gamma % M
    return vec


def data(ell, n, s, alpha):
    """per delta in mu_10: (delta, E, y, h, e) as in Proposition F"""
    M = P ** (n + 1); N = n - s + 1; pN = P ** N; D = P ** s
    v = ((pow(G, P ** (n - s), P ** (N + s)) - 1) // pN) % D
    out = []
    for d in mu10(M):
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
                k = (e * u - E * e) % D
                vec[k] += inv[den]
    return [x % ell for x in vec]


def rand_alpha(rng, n):
    M = P ** (n + 1)
    while True:
        a = rng.randrange(1, M)
        if a % P == 1:
            return a


def propF():
    rng = random.Random(11)
    cases = [(3, 3), (3, 4), (3, 8), (3, 16), (5, 1), (5, 2), (5, 7), (5, 15), (7, 1), (7, 3), (7, 20), (13, 2), (13, 9),
             (23, 1), (23, 2), (23, 12), (43, 5), (43, 18), (89, 4), (233, 3), (233, 20), (727, 3), (727, 10),
             (2663, 5), (2663, 25), (1999, 6), (10007, 19)]
    allok = True
    for ell, n in cases:
        s, f = sf(ell)
        if n < 2 * s - 1:
            continue
        cost = 10 * P ** s * ell // 2
        k = 20 if cost < 2e5 else 3
        ok = 0
        for _ in range(k):
            a = rand_alpha(rng, n)
            if St_def(ell, n, s, a) == St_formula(ell, n, s, a):
                ok += 1
        allok &= ok == k
        print(f"propF ell={ell} n={n} (s,f)=({s},{f}): {ok}/{k} agree", flush=True)
    # outside the hypothesis n >= 2s-1 (s = 2, n = 2): expected to fail sometimes
    for ell, n in [(3, 2), (233, 2), (727, 2)]:
        s, f = sf(ell)
        bad = sum(St_def(ell, n, s, a) != St_formula(ell, n, s, a) for a in (rand_alpha(rng, n) for _ in range(20)))
        print(f"outside hypothesis: ell={ell} n={n} s={s}: {bad}/20 disagree", flush=True)
    print("propF all agree:", allok)


# ---------------- Lemma L11 ----------------

def omega_of(M):
    w = [d for d in mu10(M) if pow(d, 5, M) == 1 and d % P == 4]
    return w[0]


def lam_basis(ell, n, s):
    M = P ** (n + 1); om = omega_of(M); q = P ** s * ell
    rows = [[q] + [pow(om, i, M) * q for i in (1, 2, 3)], [0, M * ell, 0, 0], [0, 0, M * ell, 0], [0, 0, 0, M * ell]]
    rows = [r + [-sum(r)] for r in rows]
    B = fmpz_mat(rows).lll()
    return [[int(B[i, j]) for j in range(5)] for i in range(4)], om, M


def closest_sup(B, t, off):
    """point off + sum c_i B_i with small sup distance to t (Babai + search +-2); returns (point, sup)"""
    tt = [t[j] - off[j] for j in range(5)]
    Gm = mp.matrix([[sum(B[i][k] * B[j][k] for k in range(5)) for j in range(4)] for i in range(4)])
    rhs = mp.matrix([sum(B[i][k] * tt[k] for k in range(5)) for i in range(4)])
    co = mp.lu_solve(Gm, rhs)
    base = [int(mp.nint(co[i])) for i in range(4)]
    best = None
    for dd in product(range(-2, 3), repeat=4):
        cc = [base[i] + dd[i] for i in range(4)]
        X = [off[j] + sum(cc[i] * B[i][j] for i in range(4)) for j in range(5)]
        sup = max(abs(X[j] - t[j]) for j in range(5))
        if best is None or sup < best[1]:
            best = (X, sup)
    return best


def construct(ell, n):
    s, f = sf(ell)
    M = P ** (n + 1); N = n - s + 1; pN = P ** N
    H = mp.mpf(pN) / 2
    c = mp.mpf(ell) * mp.power(P, mp.mpf(3 * n + 3 + s) / 4)
    kap = KAPPA0 * c
    rep = {'s': s, 'H>6.5kappa': H > 6.5 * kap, 'n>=2s-1': n >= 2 * s - 1}
    theta = (H - 6.5 * kap) / 2; T = 3 * kap + theta
    B, om, _ = lam_basis(ell, n, s)
    t = [T, -T / 4, -T / 4, -T / 4, -T / 4]
    Dv, sup = closest_sup(B, t, [0] * 5)
    rep['D_sup/kappa'] = float(sup / kap)
    rep['D_bounds'] = (2 * kap + theta <= Dv[0] <= 4 * kap + theta) and all(abs(Dv[i]) <= T / 4 + kap for i in range(1, 5))
    # base point coset
    q = P ** s
    x0 = next(x for x in range(0, q * ell, ell) if x % q == 1)        # x0 = 1 mod 11^s, 0 mod ell
    xs = [x0] + [pow(om, i, M) * x0 % M for i in (1, 2, 3, 4)]
    tot = sum(xs)
    if tot % M:
        raise RuntimeError("sum")
    xs[1] += M - tot
    D0 = Dv[0]
    j = [None, 2 * q - 3, 0, 0, 0]
    u = [H - mp.mpf(D0) / 2] + [(j[i] + mp.mpf(1) / 2) * H + mp.mpf(D0) / 8 for i in (1, 2, 3, 4)]
    if abs(sum(u) - M) > 1e-50 * M:
        raise RuntimeError("sum u")
    X, sup2 = closest_sup(B, u, xs)
    rep['base_sup/kappa'] = float(sup2 / kap)
    # membership of X in the coset C
    rep['X_in_C'] = (sum(X) == M and all((X[i] - pow(om, i, M) * X[0]) % M == 0 for i in range(5)) and X[0] % q == 1
                     and X[0] % ell == 0 and all((X[i] - xs[i]) % ell == 0 for i in range(1, 5)))
    rep['D_in_Lambda'] = (sum(Dv) == 0 and Dv[0] % (q * ell) == 0 and all(d % ell == 0 for d in Dv)
                          and all((Dv[i] - pow(om, i, M) * Dv[0]) % M == 0 for i in range(5)))
    a1 = X[0]; a2 = X[0] + Dv[0]
    return s, a1, a2, rep


def check_lemmaD(ell, n, s, a1, a2):
    """all hypotheses of Lemma D, from the definitions; returns dict"""
    M = P ** (n + 1); N = n - s + 1; pN = P ** N
    Pi = pN % ell
    d1 = {d: (E, y, h, e) for (d, E, y, h, e) in data(ell, n, s, a1)}
    d2 = {d: (E, y, h, e) for (d, E, y, h, e) in data(ell, n, s, a2)}
    one, mone = 1, M - 1
    rep = {}
    rep['range'] = 0 < a1 < M and 0 < a2 < M and a1 % P == 1 and a2 % P == 1
    rep['E,y,e equal'] = all(d1[d][0] == d2[d][0] and d1[d][1] == d2[d][1] and d1[d][3] == d2[d][3] for d in d1)
    rep['h equal off +-1'] = all(d1[d][2] == d2[d][2] for d in d1 if d not in (one, mone))
    rep['h_1=1,h1prime=0'] = d1[one][2] == 1 and d2[one][2] == 0
    rep['y_1 != Pi/2'] = (2 * d1[one][1] - Pi) % ell != 0
    rep['y_1'] = d1[one][1]; rep['E_1'] = d1[one][0]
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


def lemmaL11():
    ells = [3, 5, 7, 13, 23, 43, 89, 233, 241, 727, 1999, 2663, 45989, 99991, 999983]
    for ell in ells:
        s, f = sf(ell)
        top = n1(ell, s)
        for n in (top, top + 1):
            s, a1, a2, rep = construct(ell, n)
            repD, (E1, y1, h1, e1) = check_lemmaD(ell, n, s, a1, a2)
            rhs = rhs_lemmaD(ell, s, n, E1, y1, e1)
            cost = 10 * P ** s * ell // 2
            res = {}
            if ell * P ** s < 3e6:
                fd = [(x - y) % ell for x, y in zip(St_formula(ell, n, s, a1), St_formula(ell, n, s, a2))]
                res['formula diff = RHS'] = fd == rhs
            if cost < 2.5e6:
                S1 = St_def(ell, n, s, a1); S2 = St_def(ell, n, s, a2)
                dd = [(x - y) % ell for x, y in zip(S1, S2)]
                res['definition diff = RHS'] = dd == rhs
                # direct conclusion: for every irreducible factor of Phi_{11^s}, S1 or S2 is nonzero mod it
                Phi = phi_poly(s, ell)
                g = nmod_poly(S1, ell).gcd(nmod_poly(S2, ell)).gcd(Phi)
                res['gcd(S1,S2,Phi)=1'] = g.degree() == 0
            print(f"ell={ell} (s,f)=({s},{f}) n1={top} n={n}: {rep} {repD} {res}", flush=True)


if __name__ == "__main__":
    {'propF': propF, 'lemmaL11': lemmaL11}[sys.argv[1]]()
