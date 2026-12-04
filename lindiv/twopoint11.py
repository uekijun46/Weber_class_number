#!/usr/bin/env python3
"""p = 11: the two-point lemma (Lemma L11 of README_p11.md) and the difference identity, checked numerically.

Coordinates: a vector x in Z^5 is indexed by delta = omega^i (i = 0..4), omega of order 5 mod M = 11^(n+1).
Lambda = {D in Z^5 : sum D = 0, D_i = omega^i D_0 mod M, 11^s ell | D_0, ell | D_i}  (rank 4).
Follow the proof:
  kappa = (2/sqrt5) sqrt(phi) sqrt(6/5) c,  c = ell * 11^((3n+3+s)/4),  H = 11^N / 2,  N = n-s+1;
  T = 3 kappa + theta, theta = (H - 6.5 kappa)/2;
  D = point of Lambda nearest (Euclidean) to T*(1, -1/4, -1/4, -1/4, -1/4);
  u = (H - D_0/2, (j_i + 1/2) H + D_0/8 for i = 1..4) with j = (2*11^s - 3, 0, 0, 0)  (sum u = M);
  xt = point of the coset {x : x_i = omega^i x_0 mod M, sum x = M, x_0 = 1 mod 11^s, x_0 = 0 mod ell, x_i = x*_i mod ell}
       nearest to u.
Check: the sup distances are <= kappa (the bound used in the proof), the hypotheses of Lemma D (general p) hold for
alpha = xt_0, alpha' = xt_0 + D_0, and St(alpha) - St(alpha') = 2 Y^((U+1-E_1) e_1)/(y_1 - Pi/2) (closed formula of
Proposition F, checked against the definition in refl_p.py).
"""
import sys
from fractions import Fraction
from math import isqrt, sqrt
import numpy as np
from flint import fmpz_mat
from refl_p import params, data, formula_St
from units3 import n1_p11

p = 11


def omega_mod(M):
    """element of order 5 mod M = 11^(n+1), = 4 mod 11 (the square of the Teichmueller lift of the primitive root 2)"""
    w = pow(2, M // p, M)          # Teichmueller lift of 2: 2^(11^n) has order 10
    return w * w % M


def lattice_basis(ell, n, s):
    M = p ** (n + 1); om = omega_mod(M)
    q = p ** s
    rows4 = [[q, om * q % M, om * om * q % M, pow(om, 3, M) * q % M], [0, M, 0, 0], [0, 0, M, 0], [0, 0, 0, M]]
    rows = [[ell * a for a in r] + [-ell * sum(r)] for r in rows4]
    B = fmpz_mat(rows).lll()
    return [[int(B[i, j]) for j in range(5)] for i in range(4)]


def in_lambda(D, ell, n, s):
    M = p ** (n + 1); om = omega_mod(M)
    return (sum(D) == 0 and D[0] % (ell * p ** s) == 0 and all(d % ell == 0 for d in D)
            and all((D[i] - pow(om, i, M) * D[0]) % M == 0 for i in range(5)))


def nearest(B, t, offset=None):
    """point offset + sum c_i B_i nearest (Euclidean) to t; exact Babai + search of +-2 around it"""
    if offset is None:
        offset = [0] * 5
    tt = [Fraction(t[j]) - offset[j] for j in range(5)]
    G = [[sum(B[i][k] * B[j][k] for k in range(5)) for j in range(4)] for i in range(4)]
    rhs = [sum(B[i][k] * tt[k] for k in range(5)) for i in range(4)]
    # solve G c = rhs exactly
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
    import itertools
    for dc in itertools.product(range(-2, 3), repeat=4):
        c = [c0[i] + dc[i] for i in range(4)]
        x = [offset[k] + sum(c[i] * B[i][k] for i in range(4)) for k in range(5)]
        d2 = sum((Fraction(x[k]) - Fraction(t[k])) ** 2 for k in range(5))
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


PHI = (1 + sqrt(5)) / 2


def witness(ell, n):
    s, f = params(p, ell)
    M = p ** (n + 1); N = n - s + 1; H = Fraction(p ** N, 2)
    c = ell * p ** ((3 * n + 3 + s) / 4)
    kappa = (2 / sqrt(5)) * sqrt(PHI) * sqrt(6 / 5) * c
    if not 6.5 * kappa < H:
        raise ValueError("n below the bound of the lemma")
    theta = (float(H) - 6.5 * kappa) / 2
    T = 3 * kappa + theta
    B = lattice_basis(ell, n, s)
    tD = [Fraction(T), Fraction(-T / 4), Fraction(-T / 4), Fraction(-T / 4), Fraction(-T / 4)]
    tD[0] = -sum(tD[1:])
    D = nearest(B, tD)
    if not in_lambda(D, ell, n, s):
        raise RuntimeError("D not in Lambda")
    supD = max(abs(float(D[k] - tD[k])) for k in range(5))
    # base point: x* with x_0 = 1 mod 11^s, = 0 mod ell, x_i = omega^i x_0 mod M, sum = M
    q = p ** s
    x0 = (pow(ell, -1, q) * ell) % (q * ell)
    om = omega_mod(M)
    xs = [x0] + [pow(om, i, M) * x0 % M for i in range(1, 5)]
    k = (M - sum(xs))
    if k % M:
        raise RuntimeError("sum")
    xs[1] += k                     # sum = M exactly
    j = [None, 2 * q - 3, 0, 0, 0]
    u = [H - Fraction(D[0], 2)] + [(j[i] + Fraction(1, 2)) * H + Fraction(D[0], 8) for i in range(1, 5)]
    if sum(u) != M:
        raise RuntimeError("target sum")
    xt = nearest(B, u, offset=xs)
    supX = max(abs(float(xt[k] - u[k])) for k in range(5))
    al = xt[0]
    ok_coords = all(0 < xt[i] < M and (xt[i] - pow(om, i, M) * al) % M == 0 for i in range(5))
    ok = ok_coords and al % q == 1 and same_except_h1(ell, n, s, al, al + D[0])
    msg = (f"ell={ell} (s={s},f={f}) n={n}: H/kappa={float(H) / kappa:.2f}  sup|D-t|/kappa={supD / kappa:.3f}  "
           f"sup|x-u|/kappa={supX / kappa:.3f}  D/kappa=({', '.join(f'{d / kappa:.2f}' for d in D)})  hypotheses: {'ok' if ok else 'FAIL'}")
    if ok:
        diff = (formula_St(p, ell, n, s, al) - formula_St(p, ell, n, s, al + D[0])) % ell
        pred = predicted(ell, n, s, al)
        msg += "; difference identity: " + ("ok" if pred is not None and (diff == pred).all() else "MISMATCH")
    return ok and supD <= kappa and supX <= kappa, msg


if __name__ == "__main__":
    ells = [int(a) for a in sys.argv[1:]] or [3, 5, 7, 23, 43, 233, 241, 727, 2663, 99991]
    allok = True
    for ell in ells:
        s, f = params(p, ell)
        n1 = n1_p11(ell, s)
        for n in (n1, n1 + 1):
            ok, msg = witness(ell, n)
            allok &= ok
            print(f"{msg}  (n1={n1})", flush=True)
    print("ALL OK" if allok else "SOME FAILURE")
