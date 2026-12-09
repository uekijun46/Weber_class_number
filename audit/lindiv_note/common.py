"""Common routines for the audit of paper/lindiv.tex (written from the definitions in the note; nothing is imported from lindiv/)."""
import numpy as np

def sf(p, l):
    f = 1
    while pow(l, f, p) != 1: f += 1
    s = 1
    while pow(l, f, p ** (s + 1)) == 1: s += 1
    return s, f

def n_large(p, l, s):
    """n_p(l) as defined in Section 4 of the note"""
    if p == 5:
        n = 2 * s
        while not (8 * l * l * 5 ** (n + 1) <= (5 ** (n - s + 1) - 4) ** 2): n += 1
        return n
    if p == 7:
        n = 3 * s - 1
        while not 100 * 7 ** (n + 1 - 3 * s) >= 36481 * l * l: n += 1
        return n
    cst = {11: 1621, 13: 1573}[p]
    n = 5 * s - 1
    while not 10 ** 8 * p ** (n + 1 - 5 * s) >= cst ** 4 * l ** 4: n += 1
    return n

def delta_group(p, M):
    """Delta = mu_{p-1} in (Z/M)^x, as a sorted list"""
    return sorted({pow(a, M // p, M) for a in range(1, p)})

def brute_c(p, l, n):
    """c_j (0 <= j < p^n) in F_l, from the definition after Lemma 3.1:
       c_j = sum of a^(-1) over 0 < a < F/2, l not| a, a = delta g^j mod M (delta in Delta), g = p+1."""
    M = p ** (n + 1); F = l * M; g = p + 1; pn = p ** n
    # table: (g^j)^(p-1) mod M -> j   (a = delta g^j  =>  a^(p-1) = g^((p-1) j))
    T = np.full(M, -1, dtype=np.int64)
    x = 1; gp = pow(g, p - 1, M)
    for j in range(pn):
        T[x] = j; x = x * gp % M
    a = np.arange(1, (F - 1) // 2 + 1, dtype=np.int64)
    a = a[(a % p != 0) & (a % l != 0)]
    am = a % M
    # a^(p-1) mod M with Python-int-safe arithmetic (M < 2^31 assumed)
    if M >= 2 ** 31: raise RuntimeError("M too large for brute_c")
    acc = np.ones_like(am)
    e = p - 1; base = am.copy()
    while e:
        if e & 1: acc = acc * base % M
        base = base * base % M; e >>= 1
    j = T[acc]
    if (j < 0).any(): raise RuntimeError("table")
    inv = np.array([0] + [pow(r, -1, l) for r in range(1, l)], dtype=np.int64)
    c = np.bincount(j, weights=None, minlength=pn) * 0
    c = np.zeros(pn, dtype=np.int64)
    np.add.at(c, j, inv[a % l])
    return c % l

def brute_St_single(p, l, n, s, alpha):
    """S~(alpha) in A = F_l[Y]/(Y^(p^s)-1), directly from the definition of c_j, for one alpha = 1 mod p
       (sum over a < F/2 with a = delta alpha gamma^m mod M, gamma = g^(p^(n-s)), m < p^s); cost independent of M."""
    M = p ** (n + 1); F = l * M; g = p + 1; ps = p ** s
    gamma = pow(g, p ** (n - s), M)
    out = [0] * ps
    for delta in delta_group(p, M):
        b = delta * alpha % M
        for m in range(ps):
            r = b * pow(gamma, m, M) % M
            a = r
            while 2 * a < F:
                if a % l: out[m] = (out[m] + pow(a, -1, l)) % l
                a += M
    return out

def formula_St(p, l, n, s, alpha):
    """S~(alpha) by Proposition 3.2 (closed formula)"""
    M = p ** (n + 1); N = n - s + 1; pN = p ** N; ps = p ** s; g = p + 1
    if n < 2 * s - 1: raise RuntimeError("n < 2s-1")
    gam = pow(g, p ** (n - s), M)
    if (gam - 1) % pN: raise RuntimeError("gamma")
    v = (gam - 1) // pN % ps
    Pi = pN % l; U = (l * ps - 3) // 2
    out = [0] * ps
    for delta in delta_group(p, M):
        xt = delta * alpha % M; x = xt % pN; E = xt // pN
        y = x % l; h = 1 if 2 * x < pN else 0; e = pow(x * v, -1, ps)
        for u in range(U + h + 1):
            den = (y + Pi * u) % l
            if den:
                k = (e * (u - E)) % ps
                out[k] = (out[k] + pow(den, -1, l)) % l
    return out, dict(v=v, Pi=Pi, U=U)

def quantities(p, l, n, s, alpha):
    """(E, y, h, e) of Proposition 3.2 for every delta in Delta (dict delta -> tuple)"""
    M = p ** (n + 1); N = n - s + 1; pN = p ** N; ps = p ** s; g = p + 1
    v = (pow(g, p ** (n - s), M) - 1) // pN % ps
    q = {}
    for delta in delta_group(p, M):
        xt = delta * alpha % M; x = xt % pN
        q[delta] = (xt // pN, x % l, 1 if 2 * x < pN else 0, pow(x * v, -1, ps))
    return q
