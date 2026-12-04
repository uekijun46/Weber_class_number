#!/usr/bin/env python3
"""p = 13: the two-point lemma (Lemma L13 of README_p13.md) and the difference identity, checked numerically.

Coordinates: x in Z^6 indexed by delta = omega^i (i = 0..5), omega of order 12 mod M = 13^(n+1) (omega^6 = -1).
The relation omega^4 = omega^2 - 1 (Phi_12(omega) = 0) is imposed as the integer equalities x_4 = x_2 - x_0,
x_5 = x_3 - x_1.
Lambda = {D in Z^6 : D_4 = D_2 - D_0, D_5 = D_3 - D_1, D_i = omega^i D_0 mod M, 13^s ell | D_0, ell | D_i}  (rank 4).
Follow the proof:
  kappa = kappa0 * c,  kappa0 = sqrt(2/3) (2+sqrt3)^(1/4) sqrt(4/3),  c = ell * 13^((3n+3+s)/4),  H = 13^N/2;
  T = 3 kappa + theta, theta = (H - 6 kappa)/2;
  D = point of Lambda nearest (Euclidean) to T*(1, 0, 1/2, 0, -1/2, 0);
  u = (H - D_0/2,  H/2 - H/6,  3H/2 - D_0/4,  3H/2 + H/6,  H/2 + D_0/4,  3H/2 - H/6)   (u_4 = u_2 - u_0, u_5 = u_3 - u_1);
  xt = point of the coset {x : relations, x_i = omega^i x_0 mod M, x_0 = 1 mod 13^s, x_0 = 0 mod ell, x_i = x*_i mod ell}
       nearest to u.
Check: sup distances <= kappa, the hypotheses of Lemma D for alpha = xt_0, alpha' = xt_0 + D_0 (from the definitions),
and St(alpha) - St(alpha') = 2 Y^((U+1-E_1) e_1)/(y_1 - Pi/2) (closed formula of Proposition F).
"""
import sys, itertools
from fractions import Fraction
from math import sqrt
import numpy as np
from flint import fmpz_mat
from refl_p import params, data, formula_St
from units3 import n1_p13

p = 13
DIM = 6


def omega_mod(M):
    """generator of mu_12 mod M: Teichmueller lift of the primitive root 2"""
    return pow(2, M // p, M)


def ext(r):
    """(D0, D1, D2, D3) -> (D0, ..., D5) with D4 = D2 - D0, D5 = D3 - D1"""
    return list(r) + [r[2] - r[0], r[3] - r[1]]


def lattice_basis(ell, n, s):
    M = p ** (n + 1); om = omega_mod(M); q = p ** s
    rows4 = [[q, om * q % M, om * om * q % M, pow(om, 3, M) * q % M], [0, M, 0, 0], [0, 0, M, 0], [0, 0, 0, M]]
    rows = [ext([ell * a for a in r]) for r in rows4]
    B = fmpz_mat(rows).lll()
    return [[int(B[i, j]) for j in range(DIM)] for i in range(4)]


def in_lambda(D, ell, n, s):
    M = p ** (n + 1); om = omega_mod(M)
    return (D[4] == D[2] - D[0] and D[5] == D[3] - D[1] and D[0] % (ell * p ** s) == 0
            and all(d % ell == 0 for d in D) and all((D[i] - pow(om, i, M) * D[0]) % M == 0 for i in range(DIM)))


def nearest(B, t, offset=None):
    if offset is None:
        offset = [0] * DIM
    tt = [Fraction(t[j]) - offset[j] for j in range(DIM)]
    G = [[sum(B[i][k] * B[j][k] for k in range(DIM)) for j in range(4)] for i in range(4)]
    rhs = [sum(B[i][k] * tt[k] for k in range(DIM)) for i in range(4)]
    A = [[Fraction(G[i][j]) for j in range(4)] + [rhs[i]] for i in range(4)]
    for col in range(4):
        piv = next(r for r in range(col, 4) if A[r][col] != 0)
        A[col], A[piv] = A[piv], A[col]
        for r in range(4):
            if r != col and A[r][col] != 0:
                fac = A[r][col] / A[col][col]
                A[r] = [a - fac * b for a, b in zip(A[r], A[col])]
    c0 = [round(A[i][4] / A[i][i]) for i in range(4)]
    best = None
    for dc in itertools.product(range(-2, 3), repeat=4):
        c = [c0[i] + dc[i] for i in range(4)]
        x = [offset[k] + sum(c[i] * B[i][k] for i in range(4)) for k in range(DIM)]
        d2 = sum((Fraction(x[k]) - Fraction(t[k])) ** 2 for k in range(DIM))
        if best is None or d2 < best[0]:
            best = (d2, x)
    return best[1]


def same_except_h1(ell, n, s, al, al2):
    A = data(p, ell, n, s, al); Bd = data(p, ell, n, s, al2)
    M = p ** (n + 1)
    for (d, xt, x, E, y, h, e), (d2, xt2, x2, E2, y2, h2, e2) in zip(A, Bd):
        if (E, y, e) != (E2, y2, e2):
            return False
        if d in (1, M - 1):
            if h == h2:
                return False
        elif h != h2:
            return False
    return A[0][0] == 1 and A[0][5] == 1 and Bd[0][5] == 0


def predicted(ell, n, s, al):
    d, xt, x, E, y, h, e = data(p, ell, n, s, al)[0]
    ps = p ** s; Pi = p ** (n - s + 1) % ell
    U = (ell * ps - 3) // 2
    den = (y - Pi * pow(2, -1, ell)) % ell
    if den == 0:
        return None
    out = np.zeros(ps, dtype=np.int64)
    out[((U + 1 - E) * e) % ps] = 2 * pow(den, -1, ell) % ell
    return out


KAPPA0 = sqrt(2 / 3) * (2 + sqrt(3)) ** 0.25 * sqrt(4 / 3)


def witness(ell, n):
    s, f = params(p, ell)
    M = p ** (n + 1); N = n - s + 1; H = Fraction(p ** N, 2)
    c = ell * p ** ((3 * n + 3 + s) / 4)
    kappa = KAPPA0 * c
    if not 6 * kappa < H:
        raise ValueError("n below the bound of the lemma")
    theta = (float(H) - 6 * kappa) / 2
    T = 3 * kappa + theta
    B = lattice_basis(ell, n, s)
    tD = [Fraction(T), Fraction(0), Fraction(T / 2), Fraction(0), Fraction(-T / 2), Fraction(0)]
    D = nearest(B, tD)
    if not in_lambda(D, ell, n, s):
        raise RuntimeError("D not in Lambda")
    supD = max(abs(float(D[k] - tD[k])) for k in range(DIM))
    q = p ** s
    x0 = (pow(ell, -1, q) * ell) % (q * ell)
    om = omega_mod(M)
    xs = ext([x0] + [pow(om, i, M) * x0 % M for i in range(1, 4)])
    u = [H - Fraction(D[0], 2), H / 2 - H / 6, 3 * H / 2 - Fraction(D[0], 4), 3 * H / 2 + H / 6]
    u = u + [u[2] - u[0], u[3] - u[1]]
    xt = nearest(B, u, offset=xs)
    supX = max(abs(float(xt[k] - u[k])) for k in range(DIM))
    al = xt[0]
    ok_coords = all(0 < xt[i] < M and (xt[i] - pow(om, i, M) * al) % M == 0 for i in range(DIM))
    ok = ok_coords and al % q == 1 and same_except_h1(ell, n, s, al, al + D[0])
    msg = (f"ell={ell} (s={s},f={f}) n={n}: H/kappa={float(H) / kappa:.2f}  sup|D-t|/kappa={supD / kappa:.3f}  "
           f"sup|x-u|/kappa={supX / kappa:.3f}  D/kappa=({', '.join(f'{d / kappa:.2f}' for d in D)})  hypotheses: {'ok' if ok else 'FAIL'}")
    if ok:
        diff = (formula_St(p, ell, n, s, al) - formula_St(p, ell, n, s, al + D[0])) % ell
        pred = predicted(ell, n, s, al)
        msg += "; difference identity: " + ("ok" if pred is not None and (diff == pred).all() else "MISMATCH")
    return ok and supD <= kappa and supX <= kappa, msg


if __name__ == "__main__":
    ells = [int(a) for a in sys.argv[1:]] or [3, 5, 7, 17, 53, 103, 19, 23, 677, 239]
    allok = True
    for ell in ells:
        s, f = params(p, ell)
        n1 = n1_p13(ell, s)
        for n in (n1, n1 + 1):
            ok, msg = witness(ell, n)
            allok &= ok
            print(f"{msg}  (n1={n1})", flush=True)
    print("ALL OK" if allok else "SOME FAILURE")
