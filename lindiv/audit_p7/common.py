#!/usr/bin/env python3
"""Audit-side common routines (independent of the author's programs; nothing here imports them).

params(p, ell)      -> (s, f): f = order of ell mod p, p^s || ell^f - 1
n1_p7(ell, s)       -> least n >= 3s-1 with 100*7^(n+1-3s) >= 36481*ell^2   (README_p7.md section 1)
n0_p5(ell, s)       -> least n >= 2s with 8*ell^2*5^(n+1) <= (5^(n-s+1)-4)^2 (README.md section 1)
pocklington(R, qs)  -> True iff R is PROVED prime by Pocklington's theorem using the primes qs
                       (the qs-part F0 of R-1 must satisfy F0^2 > R)
brute_c / St_brute  -> c_j and St(alpha) straight from the definition (numpy)
St_formula          -> closed formula (Proposition F in the form of README_p7.md section 2)
"""
import numpy as np
from gmpy2 import mpz, powmod, gcd as mgcd


def small_is_prime(n):
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    d = 3
    while d * d <= n:
        if n % d == 0:
            return False
        d += 2
    return True


def params(p, ell):
    f = 1
    x = ell % p
    while x != 1:
        x = x * ell % p
        f += 1
    t = pow(ell, f) - 1
    s = 0
    while t % p == 0:
        t //= p
        s += 1
    return s, f


def n1_p7(ell, s):
    n = 3 * s - 1
    while 100 * 7 ** (n + 1 - 3 * s) < 36481 * ell * ell:
        n += 1
    return n


def n0_p5(ell, s):
    n = 2 * s
    while not (8 * ell * ell * 5 ** (n + 1) <= (5 ** (n - s + 1) - 4) ** 2):
        n += 1
    return n


def pocklington(R, qs):
    """Pocklington: R-1 = F0*C, F0 = product of the full powers of the primes in qs dividing R-1.
    If F0^2 > R and for every prime q | F0 there is a with a^(R-1) = 1 and gcd(a^((R-1)/q)-1, R) = 1,
    then R is prime.  The qs must be primes (caller's responsibility)."""
    R = mpz(R)
    if R < 3 or R % 2 == 0:
        return False
    F0 = mpz(1)
    C = R - 1
    used = []
    for q in qs:
        if C % q == 0:
            used.append(q)
            while C % q == 0:
                C //= q
                F0 *= q
    if F0 * F0 <= R:
        return False
    for q in used:
        ok = False
        for a in range(2, 200):
            if powmod(a, R - 1, R) != 1:
                return False  # R is composite
            if mgcd(powmod(a, (R - 1) // q, R) - 1, R) == 1:
                ok = True
                break
        if not ok:
            return False
    return True


def delta_group(p, M, n):
    """mu_{p-1} in (Z/M)^*, M = p^(n+1): Teichmueller lifts t^(p^n)."""
    return [pow(t, p ** n, M) for t in range(1, p)]


def brute_c(p, ell, n, chunk=4_000_000):
    """c_j = sum of a^(-1) mod ell over 0 < a < F/2, (a, p*ell) = 1, a = delta*g^j mod M (delta in mu_{p-1}).
    j runs mod p^n.  F = ell*p^(n+1), g = p+1."""
    M = p ** (n + 1)
    F = ell * M
    g = p + 1
    pn = p ** n
    idx = np.full(M, -1, dtype=np.int64)
    pw = np.empty(pn, dtype=np.int64)
    x = 1
    for j in range(pn):
        pw[j] = x
        x = x * g % M
    ar = np.arange(pn, dtype=np.int64)
    for d in delta_group(p, M, n):
        idx[(d * pw) % M] = ar
    if int((idx >= 0).sum()) != (p - 1) * pn:
        raise RuntimeError("index table wrong")
    inv = np.zeros(ell, dtype=np.float64)
    for t in range(1, ell):
        inv[t] = pow(t, -1, ell)
    c = np.zeros(pn, dtype=np.float64)
    top = (F - 1) // 2  # a <= top  <=> a < F/2 (F odd)
    lo = 1
    while lo <= top:
        hi = min(top, lo + chunk - 1)
        a = np.arange(lo, hi + 1, dtype=np.int64)
        a = a[(a % p != 0) & (a % ell != 0)]
        c += np.bincount(idx[a % M], weights=inv[a % ell], minlength=pn)
        lo = hi + 1
    return (c.astype(np.int64) % ell), idx


def St_brute(p, ell, n, s, c, idx, alpha):
    """St(alpha) = sum_{m<p^s} c_{j+m p^(n-s)} Y^m, alpha = g^j mod M, as a vector of length p^s."""
    M = p ** (n + 1)
    if alpha % p != 1:
        raise ValueError("alpha must be 1 mod p")
    j = int(idx[alpha % M])
    if pow(p + 1, j, M) != alpha % M:
        raise RuntimeError("alpha is not g^j")
    pn = p ** n
    st = p ** (n - s)
    return np.array([c[(j + m * st) % pn] for m in range(p ** s)], dtype=np.int64)


def quantities(p, ell, n, s, xt):
    """For a residue xt = delta*alpha mod M in (0, M): (x, E, y, h, e)."""
    N = n - s + 1
    pN = p ** N
    ps = p ** s
    M = p ** (n + 1)
    g = p + 1
    v = ((pow(g, p ** (n - s), M * p) - 1) // pN) % ps
    x = xt % pN
    E = xt // pN
    y = x % ell
    h = 1 if 2 * x < pN else 0
    e = pow(x * v, -1, ps)
    return x, E, y, h, e


def St_formula(p, ell, n, s, alpha):
    """Closed formula: sum over delta in mu_{p-1} of Y^(-E e) W_Pi(y, h, e), written from the README text."""
    N = n - s + 1
    pN = p ** N
    ps = p ** s
    M = p ** (n + 1)
    Pi = pN % ell
    U = (ell * ps - 3) // 2
    inv = [0] + [pow(t, -1, ell) for t in range(1, ell)]
    res = [0] * ps
    for d in delta_group(p, M, n):
        xt = d * alpha % M
        x, E, y, h, e = quantities(p, ell, n, s, xt)
        for u in range(U + h + 1):
            den = (y + Pi * u) % ell
            if den:
                k = (e * (u - E)) % ps
                res[k] = (res[k] + inv[den]) % ell
    return np.array(res, dtype=np.int64)


def St_formula_np(p, ell, n, s, alpha):
    """Same closed formula, vectorised (for larger ell)."""
    N = n - s + 1
    pN = p ** N
    ps = p ** s
    M = p ** (n + 1)
    Pi = pN % ell
    U = (ell * ps - 3) // 2
    inv = np.zeros(ell, dtype=np.float64)
    inv[1:] = [pow(t, -1, ell) for t in range(1, ell)]
    res = np.zeros(ps, dtype=np.float64)
    for d in delta_group(p, M, n):
        xt = d * alpha % M
        x, E, y, h, e = quantities(p, ell, n, s, xt)
        u = np.arange(U + h + 1, dtype=np.int64)
        den = (y + Pi * u) % ell
        k = (e * ((u - E) % ps)) % ps
        res += np.bincount(k, weights=inv[den], minlength=ps)
    return res.astype(np.int64) % ell


def signature(p, ell, n, s, alpha):
    """All data entering Lemma D7 for alpha: dict delta -> (xt, x, E, y, h, e), delta over mu_{p-1}."""
    M = p ** (n + 1)
    out = {}
    for d in delta_group(p, M, n):
        xt = d * alpha % M
        out[d] = (xt,) + quantities(p, ell, n, s, xt)
    return out


def d7_hypotheses(p, ell, n, s, al, al2):
    """Exact check of ALL hypotheses of Lemma D7 for (al, al2) (h_1 = 1 for al, 0 for al2).
    Returns (ok, reason)."""
    M = p ** (n + 1)
    if al % p != 1 or al2 % p != 1 or not (0 < al < M and 0 < al2 < M):
        return False, "not 1 mod p / out of range"
    A = signature(p, ell, n, s, al)
    B = signature(p, ell, n, s, al2)
    Pi = p ** (n - s + 1) % ell
    for d in A:
        xt, x, E, y, h, e = A[d]
        xt2, x2, E2, y2, h2, e2 = B[d]
        if (E, y, e) != (E2, y2, e2):
            return False, f"E/y/e differ at delta={d}"
        if d not in (1, M - 1) and h != h2:
            return False, f"h differs at delta={d}"
    if A[1][4] != 1 or B[1][4] != 0:
        return False, "h_1 pattern"
    if (2 * A[1][3] - Pi) % ell == 0:
        return False, "y_1 = Pi/2"
    return True, ""


def d7_rhs(p, ell, n, s, al):
    """Right-hand side of Lemma D7: 2 Y^((U+1-E_1) e_1) / (y_1 - Pi/2) as a vector of length p^s."""
    ps = p ** s
    Pi = p ** (n - s + 1) % ell
    U = (ell * ps - 3) // 2
    xt, x, E, y, h, e = signature(p, ell, n, s, al)[1]
    half = pow(2, -1, ell)
    val = 2 * pow((y - Pi * half) % ell, -1, ell) % ell
    r = np.zeros(ps, dtype=np.int64)
    r[((U + 1 - E) * e) % ps] = val
    return r
