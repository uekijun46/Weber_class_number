"""Auditor's own implementations (no import of short5.py, cauchy_p.py, cfg_check.py, units3.py)."""
import numpy as np
from itertools import combinations
from flint import nmod_poly

def mult_order(a, m):
    k = 1; x = a % m
    while x != 1:
        x = x * a % m; k += 1
    return k

def params(p, ell):
    f = mult_order(ell, p)
    v = ell ** f - 1
    s = 0
    while v % p == 0:
        v //= p; s += 1
    return s, f

def nold(p, ell, s):
    """n0 (p=5, README.md sec.1), n1 (p=7, README_p7.md sec.1), written from the text."""
    if p == 5:
        n = 2 * s
        while 8 * ell * ell * 5 ** (n + 1) > (5 ** (n - s + 1) - 4) ** 2:
            n += 1
        return n
    if p == 7:
        n = 3 * s - 1
        while 100 * 7 ** (n + 1 - 3 * s) < 36481 * ell * ell:
            n += 1
        return n
    raise ValueError

def prim_root(p):
    for g in range(2, p):
        if mult_order(g, p) == p - 1:
            return g
    return 1 if p == 2 else None

def E_reps(p, n, k=1):
    """E = {1, w, ..., w^(r-1)}, w = (Teichmueller lift of the least primitive root)^k, mod M=p^(n+1)."""
    M = p ** (n + 1)
    w = pow(pow(prim_root(p), p ** n, M), k, M)
    assert mult_order(w, M) == p - 1
    r = (p - 1) // 2
    E = [pow(w, j, M) for j in range(r)]
    assert len({min(e, M - e) for e in E}) == r
    return E

def Delta(p, n):
    M = p ** (n + 1)
    w = pow(prim_root(p), p ** n, M)
    return [pow(w, j, M) for j in range(p - 1)]

def inv_table(ell):
    t = np.zeros(ell, dtype=np.int64)
    for a in range(1, ell):
        t[a] = pow(a, -1, ell)
    return t

def psi_coeffs(p, ell, n, s, E=None):
    """Psi from the definition in section 0, as an array of length M over F_ell."""
    M = p ** (n + 1); ps = p ** s
    if E is None:
        E = E_reps(p, n)
    inv = inv_table(ell)
    tot = np.zeros(M, dtype=np.int64)
    for eta in E:
        b0 = pow(eta, -1, ps)
        assert 0 < b0 < ps
        co = np.zeros(M, dtype=np.int64)
        for b in range(b0, ps * ell, ps):          # python ints: no overflow in eta*b
            if b % ell:
                co[(eta * b) % M] += inv[b % ell]
        co %= ell
        for e2 in E:
            if e2 != eta:
                co = (co - np.roll(co, (e2 * ps * ell) % M)) % ell
        tot = (tot + co) % ell
    return tot

def kinds(p, ell, n, s, E=None):
    """list of (eta, A, sign, b0, o) with o = kappa + ell*sum(A) mod p^N (section 2)."""
    N = n + 1 - s; pN = p ** N; ps = p ** s
    if E is None:
        E = E_reps(p, n)
    out = []
    for eta in E:
        b0 = pow(eta, -1, ps)
        assert (eta * b0 - 1) % ps == 0
        kap = ((eta * b0 - 1) // ps) % pN
        others = [e for e in E if e != eta]
        for k in range(len(others) + 1):
            for A in combinations(others, k):
                out.append((eta, A, (-1) ** k, b0, (kap + ell * sum(A)) % pN))
    return out

def Q_coeffs(p, ell, n, s, E=None):
    N = n + 1 - s; pN = p ** N; ps = p ** s
    q = [0] * pN
    for eta, A, sg, b0, o in kinds(p, ell, n, s, E):
        for i in range(ell):
            b = b0 + ps * i
            if b % ell:
                e = (o + eta * i) % pN
                q[e] = (q[e] + sg * pow(b, -1, ell)) % ell
    return q

def cyclo_pk(p, k, ell):
    """Phi_{p^k} mod ell, k >= 1"""
    m = p ** (k - 1)
    co = [0] * ((p - 1) * m + 1)
    for j in range(p):
        co[j * m] = 1
    return nmod_poly(co, ell)

def S_coeffs(p, ell, n, chunk=4_000_000):
    """c_j (j < p^n) with S(chi) = sum_j c_j xi^j, chi(delta*(1+p)^j) = xi^j; from the definition of S."""
    M = p ** (n + 1); F = ell * M; g = 1 + p
    idx = np.full(M, -1, dtype=np.int64)
    D = Delta(p, n)
    x = 1
    for j in range(p ** n):
        for d in D:
            assert idx[d * x % M] == -1
            idx[d * x % M] = j
        x = x * g % M
    assert x == 1
    inv = inv_table(ell)
    c = np.zeros(p ** n, dtype=np.int64)
    top = (F - 1) // 2          # 0 < a < F/2, F odd
    lo = 1
    while lo <= top:
        hi = min(top, lo + chunk - 1)
        a = np.arange(lo, hi + 1, dtype=np.int64)
        m = (a % p != 0) & (a % ell != 0)
        a = a[m]
        c += np.bincount(idx[a % M], weights=inv[a % ell].astype(np.float64), minlength=p ** n).astype(np.int64)
        c %= ell
        lo = hi + 1
    return c, idx

def count_S_zeros(p, ell, n):
    c, _ = S_coeffs(p, ell, n)
    return nmod_poly([int(x) for x in c], ell).gcd(cyclo_pk(p, n, ell)).degree()

def count_Psi_zeros(p, ell, n, s, E=None):
    co = psi_coeffs(p, ell, n, s, E)
    P = nmod_poly([int(x) for x in co], ell)
    if P.degree() < 0:
        return (p - 1) * p ** n
    return P.gcd(cyclo_pk(p, n + 1, ell)).degree()
