#!/usr/bin/env python3
"""p = 7: the two-point lemma (Lemma L7) and the difference identity, checked numerically.

For (ell, n) with n >= n1(ell): follow the proof.  Lambda = {(u,w): w = omega*u mod 7^(n+1), ell*7^s | u, ell | w}
= ell*7^s * {(u,w): w = omega*u mod 7^(n+1-s)}.  Take d = (D1, Dw) in Lambda nearest (in the norm
Q = u^2+uw+w^2) to (2.1a, -1.05a), a = ell*7^((n+1+s)/2).  Then look for integers alpha in (m - D1, m),
m = 7^N/2, alpha = 1 mod 7^s, alpha = 0 mod ell, such that alpha' = alpha + D1 has the same data
(E, y, e for all delta; h for delta != +-1) and h_1 = 1, h'_1 = 0.  For such a pair
    St(alpha) - St(alpha') = 2 Y^((U+1-E_1) e_1) / (y_1 - Pi/2)      (a unit of A).
"""
import sys
from fractions import Fraction
import numpy as np
from refl_p import params, data, formula_St, brute_c, brute_St
from units3 import n1_p7

p = 7


def omega_mod(m):
    """element of order 3 mod 7^m congruent to 2 mod 7"""
    return pow(2, p ** (m - 1), p ** m)


def Qf(u, w):
    return u * u + u * w + w * w


def reduced_basis(m):
    b1 = (1, omega_mod(m)); b2 = (0, p ** m)
    def B(x, y):
        return Fraction(2 * x[0] * y[0] + x[0] * y[1] + x[1] * y[0] + 2 * x[1] * y[1], 2)
    while True:
        if Qf(*b1) > Qf(*b2):
            b1, b2 = b2, b1
        k = round(B(b1, b2) / Qf(*b1))
        if k == 0:
            return b1, b2
        b2 = (b2[0] - k * b1[0], b2[1] - k * b1[1])


def nearest(b1, b2, scale, target):
    """lattice point scale*(i b1 + j b2) nearest to target in Q (search around the real solution)"""
    tx, ty = target
    det = b1[0] * b2[1] - b1[1] * b2[0]
    i0 = (tx * b2[1] - ty * b2[0]) / (det * scale); j0 = (b1[0] * ty - b1[1] * tx) / (det * scale)
    best = None
    for i in range(int(i0) - 3, int(i0) + 4):
        for j in range(int(j0) - 3, int(j0) + 4):
            u = scale * (i * b1[0] + j * b2[0]); w = scale * (i * b1[1] + j * b2[1])
            q = (u - tx) ** 2 + (u - tx) * (w - ty) + (w - ty) ** 2
            if best is None or q < best[0]:
                best = (q, u, w)
    return best[1], best[2]


def same_except_h1(p, ell, n, s, al, al2):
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
    return A[0][5] == 1 and Bd[0][5] == 0      # delta = 1 first: h_1 = 1, h'_1 = 0


def predicted(p, ell, n, s, al):
    d, xt, x, E, y, h, e = data(p, ell, n, s, al)[0]
    ps = p ** s; Pi = p ** (n - s + 1) % ell
    U = (ell * ps - 3) // 2
    den = (y - Pi * pow(2, -1, ell)) % ell
    if den == 0:
        return None
    out = np.zeros(ps, dtype=np.int64)
    out[((U + 1 - E) * e) % ps] = 2 * pow(den, -1, ell) % ell
    return out


def witness(ell, n, maxfound=3):
    s, f = params(p, ell)
    M = p ** (n + 1); N = n - s + 1; pN = p ** N
    b1, b2 = reduced_basis(n + 1 - s)
    a = ell * p ** ((n + 1 + s) / 2)
    D1, Dw = nearest(b1, b2, ell * p ** s, (2.1 * a, -1.05 * a))
    Dw2 = -D1 - Dw
    om = omega_mod(n + 1)
    if (Dw - om * D1) % M or D1 % (ell * p ** s) or Dw % ell:
        raise RuntimeError("d not in Lambda")
    info = dict(a=a, D1=D1 / a, Dw=Dw / a, Dw2=Dw2 / a, ratio=pN / a)
    found = []
    step = ell * p ** s
    # alpha = 1 mod 7^s, alpha = 0 mod ell
    base = (pow(ell, -1, p ** s) * ell) % step          # = 1 mod 7^s, = 0 mod ell
    lo = max(1, (pN + 1) // 2 - D1)
    x = lo + ((base - lo) % step)
    tested = 0
    while 2 * x < pN and len(found) < maxfound and tested < 200000:
        tested += 1
        if same_except_h1(p, ell, n, s, x, x + D1):
            found.append(x)
        x += step
    return info, found, D1


if __name__ == "__main__":
    for ell in (3, 5, 13, 29, 97, 197, 19):
        s, f = params(p, ell)
        n1 = n1_p7(ell, s)
        for n in (n1, n1 + 1):
            info, found, D1 = witness(ell, n)
            msg = f"ell={ell} (s={s},f={f}) n={n} (n1={n1}): 7^N/a={info['ratio']:.1f} d/a=({info['D1']:.2f},{info['Dw']:.2f},{info['Dw2']:.2f}) base points found: {len(found)}"
            if found:
                al = found[0]
                diff = (formula_St(p, ell, n, s, al) - formula_St(p, ell, n, s, al + D1)) % ell
                pred = predicted(p, ell, n, s, al)
                msg += "; difference identity: " + ("ok" if pred is not None and (diff == pred).all() else "MISMATCH")
            print(msg, flush=True)
