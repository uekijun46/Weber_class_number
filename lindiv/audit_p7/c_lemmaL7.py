#!/usr/bin/env python3
"""(c) Lemma L7: the construction of the proof, carried out by the auditor (p = 7).

For (ell, n): lattice Lambda = {(u,w): 7^s*ell | u, ell | w, w = omega*u mod M}; Gauss reduction with respect to
Q(u,w) = u^2+uw+w^2; checks that Lambda is hexagonal with minimum a^2 = ell^2*7^(n+1+s); d = lattice point
nearest to (2.1a, -1.05a); base point (u0, w0); coset point nearest to it; then the hypotheses of Lemma D7
are tested EXACTLY from the definitions (all six delta), every intermediate claim of the proof is tested
(with exact integer comparisons where a enters only through a^2), and the difference of the closed formula
is compared with the right-hand side of Lemma D7.

usage: c_lemmaL7.py ell [n ...]      (default n = n1(ell), n1(ell)+1)
"""
import sys
from fractions import Fraction as Fr
from math import isqrt
import numpy as np
from common import params, n1_p7, d7_hypotheses, d7_rhs, signature, St_formula_np

p = 7


def B2(x, y):  # twice the bilinear form of Q
    return 2 * x[0] * y[0] + x[0] * y[1] + x[1] * y[0] + 2 * x[1] * y[1]


def Q(x):
    return x[0] * x[0] + x[0] * x[1] + x[1] * x[1]


def gauss(b1, b2):
    while True:
        if Q(b1) > Q(b2):
            b1, b2 = b2, b1
        # m = round(B(b1,b2)/Q(b1))
        num, den = B2(b1, b2), 2 * Q(b1)
        m = (2 * num + den) // (2 * den)
        if m == 0:
            return b1, b2
        b2 = (b2[0] - m * b1[0], b2[1] - m * b1[1])


def cvp(b1, b2, t):
    """closest point of Z b1 + Z b2 to t (Fractions), w.r.t. Q; searches a 5x5 window around the rounding."""
    det = b1[0] * b2[1] - b1[1] * b2[0]
    c1 = (t[0] * b2[1] - t[1] * b2[0]) / det
    c2 = (b1[0] * t[1] - b1[1] * t[0]) / det
    r1, r2 = round(c1), round(c2)
    best = None
    for i in range(r1 - 2, r1 + 3):
        for j in range(r2 - 2, r2 + 3):
            pt = (i * b1[0] + j * b2[0], i * b1[1] + j * b2[1])
            q = Q((pt[0] - t[0], pt[1] - t[1]))
            if best is None or q < best[0]:
                best = (q, pt)
    return best


def crt(r1, m1, r2, m2):
    return (r1 + m1 * ((r2 - r1) * pow(m1, -1, m2) % m2)) % (m1 * m2)


def run(ell, n):
    s, f = params(p, ell)
    N = n - s + 1
    M = p ** (n + 1)
    pN = p ** N           # = 2H
    ps = p ** s
    a2 = ell * ell * p ** (n + 1 + s)
    ineq = 100 * p ** (n + 1 - 3 * s) >= 36481 * ell * ell if n + 1 - 3 * s >= 0 else False
    w = pow(2, p ** n, M)
    if (w * w + w + 1) % M or w % 7 != 2:
        raise RuntimeError("omega")
    prob = []
    # lattice
    b1 = (ps * ell, crt(w * ps * ell % M, M, 0, ell))
    b2 = (0, ell * M)
    if abs(b1[0] * b2[1] - b1[1] * b2[0]) != a2:
        prob.append("det != a^2")
    r1, r2 = gauss(b1, b2)
    if not (Q(r1) == a2 and Q(r2) == a2 and abs(B2(r1, r2)) == a2):
        prob.append(f"not hexagonal with minimum a^2: Q={Q(r1)},{Q(r2)} a2={a2}")
    for b in (r1, r2):
        if b[0] % (ps * ell) or b[1] % ell or (b[1] - w * b[0]) % M:
            prob.append("reduced basis not in Lambda")
    # rational approximation of a (relative error < 1e-30), used only to choose points
    a = Fr(isqrt(a2 * 10 ** 60), 10 ** 30)
    kappa = 2 * a / 3
    q, d = cvp(r1, r2, (Fr(21, 10) * a, -Fr(105, 100) * a))
    D1, Dw = d
    Dw2 = -D1 - Dw
    if q > Fr(a2, 3) * (1 + Fr(1, 10 ** 20)):
        prob.append("d not within covering radius")
    # exact bounds claimed in the proof
    if not (D1 > 0 and 900 * D1 * D1 >= 1849 * a2 and 900 * D1 * D1 <= 6889 * a2):
        prob.append("bound on D_1 fails")
    if not (3600 * Dw * Dw <= 10609 * a2 and 3600 * Dw2 * Dw2 <= 10609 * a2):
        prob.append("bound on D_omega / D_omega^2 fails")
    if D1 % (ps * ell) or Dw % (ps * ell) or Dw2 % (ps * ell) or (Dw - w * D1) % M or (Dw2 - w * w * D1) % M:
        prob.append("congruences of d fail")
    H = Fr(pN, 2)
    if not D1 < H:
        prob.append("D_1 >= H")
    u0 = H - Fr(D1, 2)

    def dist(x):  # distance to H*Z
        r = x % H
        return min(r, H - r)
    w0 = None
    cnt = 0
    for k in range(1, 2000):
        cand = H + H * Fr(k, 2000)
        if dist(cand) > abs(Dw) + kappa * (1 + Fr(1, 10 ** 15)) and dist(u0 + cand) > abs(Dw2) + kappa * (1 + Fr(1, 10 ** 15)):
            cnt += 1
            if w0 is None:
                w0 = cand
    if w0 is None:
        return dict(ell=ell, n=n, s=s, f=f, ineq=ineq, ok=False, why="no base point w0 on the grid", prob=prob)
    # coset C
    u_star = crt(1 % ps, ps, 0, ell)
    c0 = (u_star, crt(w * u_star % M, M, 0, ell))
    q2, pt = cvp(r1, r2, (u0 - c0[0], w0 - c0[1]))
    P = (pt[0] + c0[0], pt[1] + c0[1])
    if q2 > Fr(a2, 3) * (1 + Fr(1, 10 ** 20)):
        prob.append("coset point not within covering radius")
    x1, xw = P
    # claims of the proof
    if not (H - D1 < x1 < H):
        prob.append("x1 not in (H-D1, H)")
    if not (H < xw < 2 * H and dist(Fr(xw)) > abs(Dw)):
        prob.append("x_omega claim fails")
    if not (H < x1 + xw < 3 * H and dist(Fr(x1 + xw)) > abs(Dw2)):
        prob.append("x1+x_omega claim fails")
    al, al2 = x1, x1 + D1
    if not (0 < al < M and 0 < al2 < M):
        return dict(ell=ell, n=n, s=s, f=f, ineq=ineq, ok=False, why="alpha out of range", prob=prob)
    if w * al % M != xw or w * w * al % M != M - x1 - xw:
        prob.append("x~_omega / x~_omega^2 are not the true residues")
    A = signature(p, ell, n, s, al)
    Bq = signature(p, ell, n, s, al2)
    for dlt, DD in ((w, Dw), (w * w % M, Dw2)):
        if Bq[dlt][0] != A[dlt][0] + DD:
            prob.append("x~'_delta != x~_delta + D_delta")
    if A[1][2] != 0 or Bq[1][2] != 0 or A[1][3] != 0:
        prob.append("E_1 or y_1 not 0")
    ok, why = d7_hypotheses(p, ell, n, s, al, al2)
    res = dict(ell=ell, n=n, s=s, f=f, ineq=ineq, ok=ok, why=why, prob=prob,
               d_over_a=(float(D1 / a), float(Dw / a), float(Dw2 / a)), H_over_a=float(H / a), grid_ok=cnt)
    if ok and ell * ps <= 60_000_000:
        diff = (St_formula_np(p, ell, n, s, al) - St_formula_np(p, ell, n, s, al2)) % ell
        res["formula_diff_equals_rhs"] = bool(np.array_equal(diff, d7_rhs(p, ell, n, s, al)))
    return res


if __name__ == "__main__":
    ell = int(sys.argv[1])
    s, f = params(p, ell)
    n1 = n1_p7(ell, s)
    ns = [int(x) for x in sys.argv[2:]] or [n1, n1 + 1]
    for n in ns:
        r = run(ell, n)
        print(f"ell={ell} (s,f)=({r['s']},{r['f']}) n1={n1} n={n} inequality:{r['ineq']} pair:{r['ok']} {r.get('why','')} "
              f"problems={r['prob']} d/a={tuple(round(x,4) for x in r.get('d_over_a',()))} H/a={round(r.get('H_over_a',0),4)} "
              f"w0_grid_points_ok={r.get('grid_ok')} formula_diff=rhs:{r.get('formula_diff_equals_rhs')}", flush=True)
