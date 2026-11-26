#!/usr/bin/env python3
"""p = 5, general (s, f): the reflection / Stickelberger side for large n.

Notation: M = 5^(n+1), F = ell*M, N = n-s+1, g = 6, Delta = mu_4 = {1, iota, -1, -iota}.
S_k = sum_m c_{k+m 5^(n-s)} Y^m  in the group ring A = F_ell[Z/5^s]  (k < 5^(n-s)),
c_j = sum of 1/a over 0 < a < F/2, (a, 5 ell) = 1, a = delta g^j mod M for some delta.
ell does not divide h_n/h_{n-1} if for every irreducible factor P_i of Phi_{5^s} mod ell
some S_k is nonzero mod P_i.

Closed formula (n >= 2s-1), proved in README, checked here against the definition:
  S_k = sum_{delta in Delta} Y^(-E_d e_d) * W_P(y_d, h_d, e_d),
  x_d = delta*alpha mod 5^N, E_d = (delta*alpha mod M) // 5^N, alpha = g^k mod M,
  y_d = x_d mod ell, h_d = [x_d < 5^N/2], e_d = 1/(x_d v) mod 5^s, v = (g^(5^(n-s)) - 1)/5^N,
  W_P(y,h,e) = sum_{u=0}^{U+h} [y+Pu != 0 mod ell] Y^(e u) / (y + P u),  U = (ell 5^s - 3)/2,
  P = 5^N mod ell.
"""
import sys
import numpy as np
from flint import nmod_poly

p = 5


def params(ell):
    f = 1
    while pow(ell, f, p) != 1:
        f += 1
    s = 1
    while (pow(ell, f, p ** (s + 1)) - 1) % p ** (s + 1) == 0:
        s += 1
    return s, f


_inv_cache = {}


def inv_table(ell):
    if ell not in _inv_cache:
        t = np.zeros(ell, dtype=np.int64)
        for a in range(1, ell):
            t[a] = pow(a, -1, ell)
        _inv_cache[ell] = t
    return _inv_cache[ell]


def W(ell, s, P, y, h, e):
    """W_P(y,h,e) as a vector of length 5^s (coefficient of Y^c at index c)."""
    ps = p ** s
    inv = inv_table(ell)
    top = (ell * ps - 3) // 2 + h          # last u
    out = np.zeros(ps, dtype=np.int64)
    for c in range(ps):                    # u = c, c+ps, ...
        if c > top:
            continue
        u = np.arange(c, top + 1, ps, dtype=np.int64)
        r = (y + P * u) % ell
        out[(e * c) % ps] = (out[(e * c) % ps] + int(inv[r].sum())) % ell
    return out


def shift(vec, k):
    """multiply by Y^k"""
    return np.roll(vec, k % len(vec))


def brute_S(ell, n, s):
    """all S_k from the definition; returns array [5^(n-s), 5^s]"""
    M = p ** (n + 1); F = ell * M; g = 1 + p
    Delta = [pow(a, p ** n, M) for a in range(1, p)]
    idx = {}
    gj = 1
    for j in range(p ** n):
        for d in Delta:
            idx[d * gj % M] = j
        gj = gj * g % M
    c = [0] * (p ** n)
    for a in range(1, F // 2 + 1):
        if a % p and a % ell:
            j = idx[a % M]
            c[j] = (c[j] + pow(a, -1, ell)) % ell
    q = p ** (n - s)
    return np.array([[c[k + m * q] for m in range(p ** s)] for k in range(q)], dtype=np.int64)


def formula_S(ell, n, s, k):
    M = p ** (n + 1); g = 1 + p; N = n - s + 1; pN = p ** N; ps = p ** s
    if n < 2 * s - 1:
        raise ValueError("formula needs n >= 2s-1")
    v = ((pow(g, p ** (n - s), M) - 1) // pN) % ps
    al = pow(g, k, M)
    P = pN % ell
    tot = np.zeros(ps, dtype=np.int64)
    for a in range(1, p):
        d = pow(a, p ** n, M)
        b = d * al % M
        x, E = b % pN, b // pN
        e = pow(x * v, -1, ps)
        tot = (tot + shift(W(ell, s, P, x % ell, 1 if 2 * x < pN else 0, e), -E * e)) % ell
    return tot


# ---------- the pairing delta <-> -delta and the normalisation P = 1 ----------

def V1(ell, s, y, h, e):
    """V(y,h) for P = 1 and zeta = Y^e:  W_1(y,h,e) + Y^(-e) W_1(1-y,1-h,-e)"""
    ps = p ** s
    return (W(ell, s, 1, y % ell, h, e % ps) + shift(W(ell, s, 1, (1 - y) % ell, 1 - h, (-e) % ps), -e)) % ell


def n0(ell, s):
    """least n >= 2s with  ell*5^((n+1)/2)/sqrt(2) <= 5^(n-s+1)/4 - 1"""
    n = 2 * s
    while not (p ** (n - s + 1) > 4 and 8 * ell * ell * p ** (n + 1) <= (p ** (n - s + 1) - 4) ** 2):
        n += 1
    return n


def to_poly(vec, ell):
    return nmod_poly([int(c) for c in vec], ell)


def phi(ell, s):
    ps = p ** s
    a = [0] * (ps + 1); a[0] = ell - 1; a[ps] = 1
    b = [0] * (ps // p + 1); b[0] = ell - 1; b[ps // p] = 1
    return nmod_poly(a, ell) // nmod_poly(b, ell)


def powmod_poly(f, e, mod):
    r = nmod_poly([1], mod.modulus()); f = f % mod
    while e:
        if e & 1:
            r = r * f % mod
        f = f * f % mod
        e >>= 1
    return r


def nonconstant(ell, s, e=1, ys=None):
    """Explicit test: V(.,.)^(5^s) (zeta = Y^e, P = 1) is not constant modulo ANY irreducible
    factor of Phi_{5^s} mod ell.  Returns True if shown."""
    Phi = phi(ell, s); ps = p ** s
    rem = Phi
    ref = powmod_poly(to_poly(V1(ell, s, 0, 0, e), ell), ps, Phi)
    for y in (ys if ys is not None else range(ell)):
        for h in (0, 1):
            if (y, h) == (0, 0):
                continue
            z = powmod_poly(to_poly(V1(ell, s, y, h, e), ell), ps, Phi)
            rem = rem.gcd((z - ref) % Phi)
            if rem.degree() == 0:
                return True
    return False


def automatic(ell, s):
    return ell - 1 > p ** s * (p ** s - 1)


if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "compare":
        for ell, n in [(11, 2), (11, 3), (31, 3), (19, 2), (19, 3), (3, 2), (3, 3), (3, 4),
                       (7, 3), (7, 4), (7, 5), (43, 3), (43, 4), (149, 3), (101, 3), (101, 4)]:
            s, f = params(ell)
            B = brute_S(ell, n, s)
            ok = all((formula_S(ell, n, s, k) == B[k]).all() for k in range(p ** (n - s)))
            print(f"ell={ell} (s={s}, f={f}) n={n}: {p**(n-s)} values of k:", "match" if ok else "MISMATCH", flush=True)
