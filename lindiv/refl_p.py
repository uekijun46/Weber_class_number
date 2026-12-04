#!/usr/bin/env python3
"""General odd prime p: the reflection / Stickelberger side (used for p = 7; also valid for p = 5).

M = p^(n+1), F = ell*M, N = n-s+1, g = 1+p, Delta = mu_(p-1) in (Z/M)^*.
c_j = sum of 1/a over 0 < a < F/2, (a, p*ell) = 1, a = delta*g^j mod M for some delta in Delta (j mod p^n).
For alpha = g^j mod M:   St(alpha) = sum_{m < p^s} c_{j + m p^(n-s)} Y^m   in A = F_ell[Z/p^s].
(St(g^j) = Y^(-floor(j/p^(n-s))) S_{j mod p^(n-s)}, so St vanishes mod P_i for all alpha iff all S_k do.)

Closed formula (n >= 2s-1):
  St(alpha) = sum_{delta in Delta} Y^(-E_d e_d) W_Pi(y_d, h_d, e_d),
  xt_d = delta*alpha mod M in (0,M),  x_d = xt_d mod p^N,  E_d = xt_d // p^N,
  y_d = x_d mod ell,  h_d = [x_d < p^N/2],  e_d = 1/(x_d v) mod p^s,  v = (g^(p^(n-s)) - 1)/p^N,
  W_Pi(y,h,e) = sum_{u=0}^{U+h} [y + Pi u != 0] Y^(e u)/(y + Pi u),  U = (ell p^s - 3)/2,  Pi = p^N mod ell.
"""
import sys
import numpy as np


def params(p, ell):
    f = 1
    while pow(ell, f, p) != 1:
        f += 1
    s = 1
    while (pow(ell, f, p ** (s + 1)) - 1) % p ** (s + 1) == 0:
        s += 1
    return s, f


_inv = {}


def inv_table(ell):
    if ell not in _inv:
        t = np.zeros(ell, dtype=np.int64)
        for a in range(1, ell):
            t[a] = pow(a, -1, ell)
        _inv[ell] = t
    return _inv[ell]


def W(p, ell, s, Pi, y, h, e):
    ps = p ** s
    inv = inv_table(ell)
    top = (ell * ps - 3) // 2 + h
    out = np.zeros(ps, dtype=np.int64)
    for c in range(min(ps, top + 1)):
        u = np.arange(c, top + 1, ps, dtype=np.int64)
        out[(e * c) % ps] = (out[(e * c) % ps] + int(inv[(y + Pi * u) % ell].sum())) % ell
    return out


def shift(vec, k):
    return np.roll(vec, k % len(vec))


def delta_set(p, n):
    M = p ** (n + 1)
    return [pow(a, p ** n, M) for a in range(1, p)]


def brute_c(p, ell, n):
    M = p ** (n + 1); F = ell * M; g = 1 + p
    idx = np.zeros(M, dtype=np.int64)
    gj = 1
    Delta = delta_set(p, n)
    for j in range(p ** n):
        for d in Delta:
            idx[d * gj % M] = j
        gj = gj * g % M
    inv = inv_table(ell)
    c = np.zeros(p ** n, dtype=np.int64)
    a = np.arange(1, F // 2 + 1, dtype=np.int64)
    a = a[(a % p != 0) & (a % ell != 0)]
    np.add.at(c, idx[a % M], inv[a % ell])
    return c % ell


def brute_St(p, n, s, c, j):
    q = p ** (n - s); pn = p ** n
    return np.array([c[(j + m * q) % pn] for m in range(p ** s)], dtype=np.int64)


def data(p, ell, n, s, alpha):
    """list of (delta, xt, x, E, y, h, e) for delta in Delta"""
    M = p ** (n + 1); N = n - s + 1; pN = p ** N; ps = p ** s; g = 1 + p
    v = ((pow(g, p ** (n - s), M) - 1) // pN) % ps
    out = []
    for d in delta_set(p, n):
        xt = d * alpha % M
        x, E = xt % pN, xt // pN
        out.append((d, xt, x, E, x % ell, 1 if 2 * x < pN else 0, pow(x * v, -1, ps)))
    return out


def formula_St(p, ell, n, s, alpha):
    if n < 2 * s - 1:
        raise ValueError("needs n >= 2s-1")
    ps = p ** s; Pi = p ** (n - s + 1) % ell
    tot = np.zeros(ps, dtype=np.int64)
    for (d, xt, x, E, y, h, e) in data(p, ell, n, s, alpha):
        tot = (tot + shift(W(p, ell, s, Pi, y, h, e), -E * e)) % ell
    return tot


if __name__ == "__main__":
    p = int(sys.argv[1])
    cases = {7: [(3, 2), (3, 3), (3, 4), (5, 2), (5, 3), (13, 2), (13, 3), (29, 2), (29, 3), (97, 3), (97, 4), (197, 3), (19, 5)],
             5: [(3, 3), (11, 3), (7, 3), (7, 4), (101, 3)],
             11: [(3, 3), (3, 4), (5, 2), (5, 3), (7, 2), (13, 4), (23, 2), (23, 3), (43, 2), (43, 3),
                  (233, 3), (241, 3), (727, 3)],
             13: [(3, 2), (3, 3), (5, 2), (5, 3), (7, 3), (17, 2), (17, 3), (29, 2), (53, 2), (79, 3),
                  (19, 3), (23, 3), (191, 3), (677, 3), (103, 2)]}[p]
    import random
    rng = random.Random(1)
    for ell, n in cases:
        s, f = params(p, ell)
        c = brute_c(p, ell, n)
        g = 1 + p; M = p ** (n + 1)
        js = range(p ** n) if p ** n <= 400 else rng.sample(range(p ** n), 300)
        ok = all((formula_St(p, ell, n, s, pow(g, j, M)) == brute_St(p, n, s, c, j)).all() for j in js)
        print(f"p={p} ell={ell} (s={s}, f={f}) n={n}: {len(list(js))} values of alpha:", "match" if ok else "MISMATCH", flush=True)
