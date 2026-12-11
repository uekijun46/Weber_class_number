"""Shared definitions for the audit of the third draft of paper/lindiv.tex.
Everything is computed from the definitions in the note; nothing is imported from lindiv/ or audit/lindiv_note/.
No assert statements: the check scripts count and print failures."""
from math import gcd
import random
from flint import nmod_poly, fq_default_ctx


def invariants(p, ell):
    """(s, f): f = order of ell mod p, p^s || ell^f - 1."""
    f = 1
    x = ell % p
    while x != 1:
        x = x * ell % p
        f += 1
    y = pow(ell, f) - 1
    s = 0
    while y % p == 0:
        y //= p
        s += 1
    return s, f


def order_mod(ell, m):
    d = 1
    x = ell % m
    while x != 1:
        x = x * ell % m
        d += 1
    return d


def n_p(p, ell):
    """the thresholds n_5, n_7, n_11, n_13 of Section 4 (exact integer inequalities)."""
    s, f = invariants(p, ell)
    if p == 5:
        n = 2 * s
        while not (8 * ell ** 2 * 5 ** (n + 1) <= (5 ** (n - s + 1) - 4) ** 2):
            n += 1
        return n
    if p == 7:
        n = 3 * s - 1
        while not (100 * 7 ** (n + 1 - 3 * s) >= 36481 * ell ** 2):
            n += 1
        return n
    if p == 11:
        n = 5 * s - 1
        while not (10 ** 8 * 11 ** (n + 1 - 5 * s) >= 1621 ** 4 * ell ** 4):
            n += 1
        return n
    if p == 13:
        n = 5 * s - 1
        while not (10 ** 8 * 13 ** (n + 1 - 5 * s) >= 1573 ** 4 * ell ** 4):
            n += 1
        return n
    raise ValueError


def delta_group(p, n):
    """Delta = subgroup of order p-1 of (Z/p^(n+1))^x, as a sorted list."""
    M = p ** (n + 1)
    return sorted(set(pow(t, p ** n, M) for t in range(1, p)))


def phi_poly(m, ell):
    """the m-th cyclotomic polynomial for m a power of an odd prime p, over F_ell."""
    X = nmod_poly([0, 1], ell)
    # m = p^k
    p = None
    for q in range(2, m + 1):
        if m % q == 0:
            p = q
            break
    return (X ** m - 1) // (X ** (m // p) - 1)


def c_coeffs(p, ell, n):
    """c_j (0 <= j < p^n) by the definition after Lemma 3.1."""
    M = p ** (n + 1)
    F = ell * M
    g = p + 1
    D = delta_group(p, n)
    idx = {}
    gj = 1
    for j in range(p ** n):
        for d in D:
            idx[d * gj % M] = j
        gj = gj * g % M
    c = [0] * p ** n
    for a in range(1, (F + 1) // 2):   # 0 < a < F/2 (F odd)
        if a % p == 0 or a % ell == 0:
            continue
        c[idx[a % M]] = (c[idx[a % M]] + pow(a, -1, ell)) % ell
    return c


def g_log(p, n, alpha):
    """j with alpha = g^j mod M (alpha = 1 mod p)."""
    M = p ** (n + 1)
    g = p + 1
    x = 1
    for j in range(p ** n):
        if x == alpha % M:
            return j
        x = x * g % M
    raise ValueError("not in <g>")


def Stilde_def(p, ell, n, s, c, alpha):
    """tilde S(alpha) by its definition: list of p^s coefficients in F_ell."""
    j = g_log(p, n, alpha)
    return [c[(j + m * p ** (n - s)) % p ** n] for m in range(p ** s)]


def quantities(p, n, s, alpha):
    """the quantities of Proposition 3.3 for alpha, as dict delta -> (xt, x, E, e, h); y is x mod ell."""
    M = p ** (n + 1)
    N = n - s + 1
    g = p + 1
    v = ((pow(g, p ** (n - s), p ** (N + s)) - 1) // p ** N) % p ** s  # mod p^(N+s) suffices
    out = {}
    for d in delta_group(p, n):
        xt = d * alpha % M
        x = xt % p ** N
        E = xt // p ** N
        e = pow(x * v, -1, p ** s)
        h = 1 if 2 * x < p ** N else 0
        out[d] = (xt, x, E, e, h)
    return out, v


def W(ell, ps, U, Pi, y, h, e):
    """W_Pi(y,h,e) as a list of p^s coefficients (exponents of Y mod p^s)."""
    w = [0] * ps
    for u in range(U + h + 1):
        den = (y + Pi * u) % ell
        if den == 0:
            continue
        w[(e * u) % ps] = (w[(e * u) % ps] + pow(den, -1, ell)) % ell
    return w


def Stilde_formula(p, ell, n, s, alpha):
    """Proposition 3.3."""
    ps = p ** s
    N = n - s + 1
    Pi = p ** N % ell
    U = (ell * ps - 3) // 2
    q, v = quantities(p, n, s, alpha)
    tot = [0] * ps
    for d, (xt, x, E, e, h) in q.items():
        w = W(ell, ps, U, Pi, x % ell, h, e)
        sh = (-E * e) % ps
        for k in range(ps):
            tot[(k + sh) % ps] = (tot[(k + sh) % ps] + w[k]) % ell
    return tot


def poly_mod(coeffs, ell, P):
    return nmod_poly(coeffs, ell) % P


def field_with_root(ell, M, seed=1):
    """F_{ell^k}, k = order of ell mod M, and an element zeta of order M."""
    k = order_mod(ell, M)
    ctx = fq_default_ctx(ell, k)
    q = ell ** k
    rng = random.Random(seed)
    from sympy import factorint
    ps = list(factorint(M).keys())
    while True:
        a = ctx([rng.randrange(ell) for _ in range(k)])
        if a == 0:
            continue
        z = a ** ((q - 1) // M)
        if all(z ** (M // r) != 1 for r in ps):
            return ctx, z
