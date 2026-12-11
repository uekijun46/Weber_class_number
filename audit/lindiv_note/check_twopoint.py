#!/usr/bin/env python3
"""Checks of Lemmas 4.5, 4.8, 4.11 and Theorems 4.6, 4.9, 4.12 of paper/lindiv.tex at n = n_p(l) and n_p(l)+1:
follow the constructions in the proofs (targets exactly as in the note), find the lattice points with an own LLL + Babai
+ local search, and then check, exactly and from the definitions,
  - the intermediate bounds stated in the proofs (|D_i - t_i| <= kappa etc.; kappa is irrational, compared in mpmath with 30 digits),
  - all hypotheses of Lemma 3.3 for (alpha, alpha'),
  - S~(alpha) - S~(alpha') (from the definition of c_j) = 2 Y^((U+1-E_1)e_1)/(y_1 - Pi/2),
  - gcd(S~(alpha), S~(alpha'), Phi_{p^s}) = 1 in F_l[Y].
Nothing is imported from lindiv/."""
import sys, itertools
from fractions import Fraction as Fr
from mpmath import mp, mpf, sqrt as msqrt
from flint import nmod_poly
from common import *
mp.dps = 30

def lll(B):
    """textbook LLL (delta = 3/4) on integer row vectors, exact rational arithmetic"""
    B = [list(map(int, b)) for b in B]; n = len(B)
    def gso():
        Bs = []; mu = [[Fr(0)] * n for _ in range(n)]
        for i in range(n):
            v = [Fr(x) for x in B[i]]
            for j in range(i):
                mu[i][j] = sum(Fr(a) * b for a, b in zip(B[i], Bs[j])) / sum(b * b for b in Bs[j])
                v = [a - mu[i][j] * b for a, b in zip(v, Bs[j])]
            Bs.append(v)
        return Bs, mu
    k = 1
    while k < n:
        Bs, mu = gso()
        for j in range(k - 1, -1, -1):
            q = round(mu[k][j])
            if q:
                B[k] = [a - q * b for a, b in zip(B[k], B[j])]
                Bs, mu = gso()
        nk = sum(b * b for b in Bs[k]); nk1 = sum(b * b for b in Bs[k - 1])
        if nk >= (Fr(3, 4) - mu[k][k - 1] ** 2) * nk1: k += 1
        else:
            B[k], B[k - 1] = B[k - 1], B[k]; k = max(k - 1, 1)
    return B

def solve(Bfull, t):
    """coefficients (rationals) of t in the basis Bfull (rows; full coordinates, linearly independent): least squares, exact"""
    n = len(Bfull)
    G = [[sum(Fr(a) * b for a, b in zip(Bfull[i], Bfull[j])) for j in range(n)] for i in range(n)]
    r = [sum(Fr(a) * b for a, b in zip(Bfull[i], t)) for i in range(n)]
    A = [G[i] + [r[i]] for i in range(n)]
    for i in range(n):
        piv = next(k for k in range(i, n) if A[k][i] != 0); A[i], A[piv] = A[piv], A[i]
        A[i] = [x / A[i][i] for x in A[i]]
        for k in range(n):
            if k != i and A[k][i] != 0: A[k] = [x - A[k][i] * y for x, y in zip(A[k], A[i])]
    return [A[i][n] for i in range(n)]

def closest(Bfull, t, rad=2):
    """a lattice vector (full coordinates) close to t in the max norm: Babai rounding + search over offsets in [-rad, rad]^n"""
    n = len(Bfull); co = [round(x) for x in solve(Bfull, t)]
    best = None
    for off in itertools.product(range(-rad, rad + 1), repeat=n):
        v = [sum((co[i] + off[i]) * Bfull[i][k] for i in range(n)) for k in range(len(t))]
        dev = max(abs(a - b) for a, b in zip(v, t))
        if best is None or dev < best[0]: best = (dev, v)
    return best

def crt(r1, m1, r2, m2):
    return (r1 + m1 * ((r2 - r1) * pow(m1, -1, m2) % m2)) % (m1 * m2)

def setup(p, l, n, s):
    M = p ** (n + 1); N = n - s + 1; H = Fr(p ** N, 2); ps = p ** s
    D = delta_group(p, M)
    if p == 7:
        om = next(d for d in D if pow(d, 3, M) == 1 and d != 1); k = 3
        full = lambda v: [v[0], v[1], -v[0] - v[1]]; nf = 2
    elif p == 11:
        om = next(d for d in D if pow(d, 5, M) == 1 and d != 1); k = 5
        full = lambda v: [v[0], v[1], v[2], v[3], -sum(v)]; nf = 4
    else:
        om = next(d for d in D if all(pow(d, e, M) != 1 for e in (4, 6))); k = 6
        full = lambda v: [v[0], v[1], v[2], v[3], v[2] - v[0], v[3] - v[1]]; nf = 4
    # basis of Lambda in the free coordinates: (p^s l, c_1, ...), M l e_i
    rows = [[ps * l] + [crt(pow(om, i, M) * ps * l % M, M, 0, l) for i in range(1, nf)]]
    for i in range(1, nf):
        e = [0] * nf; e[i] = M * l; rows.append(e)
    Bf = lll([full(r) for r in rows])
    return M, N, H, ps, om, k, full, nf, Bf

def in_lambda(p, l, n, s, D, om, M):
    ps = p ** s
    return D[0] % (ps * l) == 0 and all(D[i] % l == 0 and (D[i] - pow(om, i, M) * D[0]) % M == 0 for i in range(len(D)))

def run(p, l, n):
    s, f = sf(p, l)
    M, N, H, ps, om, k, full, nf, Bf = setup(p, l, n, s)
    pN = p ** N
    if p == 7:
        a = mpf(l) * mpf(7) ** (mpf(n + 1 + s) / 2); kap = 2 * a / 3
        hyp_ok = pN >= 19.1 * a
        aa = Fr(int(a * 10**6), 10**6)
        t = [Fr(21, 10) * aa, -Fr(105, 100) * aa, -Fr(105, 100) * aa]
    else:
        c = mpf(l) * mpf(p) ** (mpf(3 * n + 3 + s) / 4)
        if p == 11:
            k0 = msqrt(24 * (1 + msqrt(5)) / 2 / 25); kap = k0 * c; hyp_ok = pN >= mpf('16.21') * c
            th = (mpf(H.numerator) / H.denominator - mpf('6.5') * kap) / 2
        else:
            k0 = msqrt(mpf(2) / 3) * (2 + msqrt(3)) ** mpf('0.25') * msqrt(mpf(4) / 3); kap = k0 * c; hyp_ok = pN >= mpf('15.73') * c
            th = (mpf(H.numerator) / H.denominator - 6 * kap) / 2
        T = 3 * kap + th; Tq = Fr(int(T), 1)
        t = [Tq, -Tq / 4, -Tq / 4, -Tq / 4, -Tq / 4] if p == 11 else [Tq, 0, Tq / 2, 0, -Tq / 2, 0]
    if not hyp_ok: return "hypothesis of the two-point lemma fails"
    devD, D = closest(Bf, t)
    if not in_lambda(p, l, n, s, D, om, M): return "D not in Lambda"
    msgs = []
    Hm = mpf(H.numerator) / H.denominator
    if not mpf(int(devD)) <= kap + 1: msgs.append("D farther than kappa from its target")
    # base point
    x0 = crt(1 % ps, ps, 0, l)
    if p == 7:
        xs = [x0, crt(om * x0 % M, M, 0, l)]; xs = full(xs)          # third coordinate -x0-x1 (the coset in the free coordinates)
        if not (Fr(43, 30) * aa - 1 <= D[0] <= Fr(83, 30) * aa + 1 and abs(D[1]) <= Fr(103, 60) * aa + 1 and abs(D[2]) <= Fr(103, 60) * aa + 1):
            msgs.append("bounds on D")
        u0 = H - Fr(D[0], 2)
        # w0 in (H, 2H): scan a grid for the admissible point with the largest margin
        best = None
        for i in range(1, 2000):
            w0 = H + H * i / 2000
            dist = lambda z: min(z % H, H - z % H)
            m1 = dist(w0) - abs(D[1]); m2 = dist(u0 + w0) - abs(D[2])
            mm = min(m1, m2)
            if best is None or mm > best[0]: best = (mm, w0)
        if not mpf(int(best[0])) > kap: msgs.append("no admissible w0 on the grid")
        u = [u0, best[1], -u0 - best[1]]
    elif p == 11:
        xs = [x0] + [pow(om, i, M) * x0 % M for i in range(1, 5)]
        xs[1] += M - sum(xs)
        if sum(xs) != M or (xs[1] - om * x0) % M: msgs.append("x*")
        if not (2 * kap + th - 1 <= D[0] <= 4 * kap + th + 1 and all(abs(D[i]) <= T / 4 + kap + 1 for i in range(1, 5)) and D[0] < Hm): msgs.append("bounds on D")
        js = [None, 2 * ps - 3, 0, 0, 0]
        u = [H - Fr(D[0], 2)] + [(js[i] + Fr(1, 2)) * H + Fr(D[0], 8) for i in range(1, 5)]
        if sum(u) != M: msgs.append("sum of targets")
    else:
        xs = [x0] + [pow(om, i, M) * x0 % M for i in range(1, 4)]; xs += [xs[2] - xs[0], xs[3] - xs[1]]
        if not (D[2] > 0 > D[4] and all(abs(D[i]) <= kap + 1 for i in (1, 3, 5)) and D[0] <= Hm / 2 + kap + 1 and D[0] < Hm): msgs.append("bounds on D")
        u = [H - Fr(D[0], 2), H / 3, 3 * H / 2 - Fr(D[0], 4), 5 * H / 3, H / 2 + Fr(D[0], 4), 4 * H / 3]
        if u[4] != u[2] - u[0] or u[5] != u[3] - u[1]: msgs.append("target not in x* + V")
    dev, lam = closest(Bf, [a_ - b_ for a_, b_ in zip(u, xs)])
    xt = [a_ + b_ for a_, b_ in zip(xs, lam)]
    if not mpf(int(dev)) <= kap + 1: msgs.append("base point farther than kappa from its target")
    al = xt[0]; al2 = al + D[0]
    if not (0 < al < M and 0 < al2 < M and al % p == 1 and al2 % p == 1): msgs.append("alpha range")
    # hypotheses of Lemma 3.3, exactly, from the definitions
    q = quantities(p, l, n, s, al); q2 = quantities(p, l, n, s, al2)
    Pi = pN % l; U = (l * ps - 3) // 2
    for d in q:
        E, y, h, e = q[d]; E2, y2, h2, e2 = q2[d]
        if (E, y, e) != (E2, y2, e2): msgs.append("E, y or e differs at some delta"); break
        if d not in (1, M - 1) and h != h2: msgs.append("h differs at some delta != +-1"); break
    if not (q[1][2] == 1 and q2[1][2] == 0 and (2 * q[1][1] - Pi) % l != 0): msgs.append("h_1, h'_1 or y_1")
    # the positions claimed in the proofs: omega^i alpha mod M = x~_i
    for i in range(len(xt)):
        if p == 7 and i == 2: want = (M - xt[0] - xt[1])
        else: want = xt[i]
        if pow(om, i, M) * al % M != want: msgs.append("omega^i alpha mod M != x~_i"); break
    S1 = brute_St_single(p, l, n, s, al); S0 = brute_St_single(p, l, n, s, al2)
    E1, y1, _, e1 = q[1]
    rhs = [0] * ps; rhs[((U + 1 - E1) * e1) % ps] = 2 * pow((y1 - Pi * pow(2, -1, l)) % l, -1, l) % l
    if [(x - y) % l for x, y in zip(S1, S0)] != rhs: msgs.append("difference != formula of Lemma 3.3")
    # also the closed formula
    if formula_St(p, l, n, s, al)[0] != S1 or formula_St(p, l, n, s, al2)[0] != S0: msgs.append("Proposition 3.2 mismatch")
    phi = nmod_poly([1] * p, l)
    phis = nmod_poly([0], l)
    cf = [0] * ((p - 1) * ps // p + 1)
    for i in range(p): cf[i * ps // p] = 1
    phis = nmod_poly(cf, l)                                   # Phi_{p^s}(Y) = Phi_p(Y^(p^(s-1)))
    gg = phis.gcd(nmod_poly(S1, l)).gcd(nmod_poly(S0, l))
    if gg.degree() != 0: msgs.append("gcd(S~, S~', Phi) != 1")
    return f"(s,f)=({s},{f}) n={n}: dev(D)/kappa={float(mpf(int(devD))/kap):.2f} dev(x)/kappa={float(mpf(int(dev))/kap):.2f} " + ("OK" if not msgs else "PROBLEMS: " + "; ".join(msgs))

if __name__ == "__main__":
    tests = {7: [3, 5, 13, 29, 43, 97, 19], 11: [3, 5, 7, 23, 43, 241], 13: [3, 5, 7, 17, 53, 79, 677]}
    probs = 0
    for p in tests:
        for l in tests[p]:
            s, f = sf(p, l); n1 = n_large(p, l, s)
            for n in (n1, n1 + 1):
                r = run(p, l, n); probs += "OK" not in r
                print(f"p={p} l={l} n_p={n1} {r}", flush=True)
    print("problems:", probs)
