#!/usr/bin/env python3
"""Audit of p = 5, 10^7 <= ell < 10^8 (docs/audit_cert_p5_1e8.md): the auditor's own implementation of every check.

Nothing of the author's programs (cert_gen.py, cert_check.py, cfg_check.py, cfg_find.py, units*.py, small_ell.py,
refl5g.py) and nothing of the earlier audits (audit_p7/, audit_cert/, audit_big/, audit_1e7/) is imported.
Libraries used: numpy (sieve, tables), gmpy2 (modular arithmetic), python-flint (polynomials over F_ell).
Written from the statements in lindiv/README.md (sections 1, 2, 6) and lindiv/README_cauchy.md (sections 0-3, 7).
All checks are explicit "if" tests returning a value; no assert.
"""
import numpy as np
from math import isqrt
from gmpy2 import mpz, powmod, invert, gcd as mgcd
from flint import nmod_poly

P = 5


# ---------------------------------------------------------------- primes
def primes_in(lo, hi):
    """all primes q with lo <= q < hi (segmented sieve of Eratosthenes, numpy)"""
    lo = max(lo, 2)
    if hi <= lo:
        return np.zeros(0, dtype=np.int64)
    lim = isqrt(hi - 1) + 1
    base = np.ones(lim + 1, dtype=bool); base[:2] = False
    for i in range(2, isqrt(lim) + 1):
        if base[i]:
            base[i * i::i] = False
    small = np.nonzero(base)[0]
    seg = np.ones(hi - lo, dtype=bool)
    for q in small:
        q = int(q)
        start = max(q * q, ((lo + q - 1) // q) * q)
        if start < hi:
            seg[start - lo::q] = False
    return np.nonzero(seg)[0].astype(np.int64) + lo


# ---------------------------------------------------------------- parameters (README.md, section 1)
def s_f(ell):
    """f = order of ell mod 5; 5^s || ell^f - 1"""
    f = 1
    while pow(ell, f, 5) != 1:
        f += 1
        if f > 4:
            raise ValueError("ell divisible by 5")
    x = ell ** f - 1
    s = 0
    while x % 5 == 0:
        x //= 5; s += 1
    return s, f


def n0(ell, s):
    """least integer n >= 2s with 8 ell^2 5^(n+1) <= (5^(n-s+1) - 4)^2"""
    n = 2 * s
    while True:
        a = 5 ** (n - s + 1) - 4
        if a > 0 and 8 * ell * ell * 5 ** (n + 1) <= a * a:
            return n
        n += 1


def needs_thm1prime(ell, s):
    """hypothesis of Theorem 1 is ell - 1 > 5^s (5^s - 1); True if it FAILS"""
    return ell - 1 <= 5 ** s * (5 ** s - 1)


# ---------------------------------------------------------------- Pocklington
def is_prime_small(n):
    """deterministic trial division (used only for ell < 10^8 as a second opinion on the sieve; slow)"""
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    q = 3
    while q * q <= n:
        if n % q == 0:
            return False
        q += 2
    return True


def pocklington(R, ell, e):
    """R - 1 = F m with F = 2 ell 5^e (2, ell, 5 distinct primes; ell must be known to be prime), F^2 > R.
    For each prime q | F we look for a base a with a^(R-1) = 1 and gcd(a^((R-1)/q) - 1, R) = 1 (mod R).
    Then every prime divisor of R is = 1 mod F > sqrt(R), so R is prime.  Returns True only in that case."""
    R = mpz(R)
    F = 2 * ell * 5 ** e
    if R < 3 or (R - 1) % F != 0 or F * F <= R:
        return False
    for q in (2, ell, 5):
        found = False
        for a in range(2, 1000):                 # (bases below 60 were not enough for R = 1940471933593751: 2..60 are all squares mod R)
            if powmod(a, R - 1, R) != 1:
                return False                      # R is composite
            if mgcd(powmod(a, (R - 1) // q, R) - 1, R) == 1:
                found = True
                break
        if not found:
            return False
    return True


# ---------------------------------------------------------------- Proposition C (README_cauchy.md, sections 0, 2, 3)
def kinds(ell, n, s):
    """the 4 kinds (eta, A) for p = 5:  E = {1, w}, w = 2^(5^n) mod M, M = 5^(n+1), N = n+1-s.
    Returns the list of (eta mod 5^N, b0(eta), offset o(eta, A)) and 5^N.
    b0(eta) in (0, 5^s), b0 = eta^(-1) mod 5^s;  kappa(eta) = (eta b0 - 1)/5^s mod 5^N;
    o(eta, A) = kappa(eta) + ell * sum_{eta' in A} eta'  mod 5^N."""
    M = 5 ** (n + 1); N = n + 1 - s; pN = 5 ** N; ps = 5 ** s
    w = pow(2, 5 ** n, M)
    if pow(w, 4, M) != 1 or pow(w, 2, M) == 1:
        raise RuntimeError("w is not of order 4")
    E = [1, w]
    out = []
    for eta in E:
        b0 = pow(eta, -1, ps)
        if not 0 < b0 < ps or (eta * b0 - 1) % ps:
            raise RuntimeError("b0")
        kappa = ((eta * b0 - 1) // ps) % pN
        other = [x for x in E if x != eta]
        for A in ([], other):
            out.append((eta % pN, b0, (kappa + ell * sum(A)) % pN))
    return out, pN


def row_terms(eta, o, rho, ell, pu, pN):
    """the terms of the kind (eta, o) in the row rho: all i in [0, ell) with (o + eta i) mod 5^N = rho mod 5^u;
    returned as a sorted list of (i, power), power = floor(e / 5^u), e = (o + eta i) mod 5^N."""
    i = (pow(eta, -1, pu) * (rho - o)) % pu
    L = []
    while i < ell:
        e = (o + eta * i) % pN
        if e % pu != rho:
            raise RuntimeError("row")
        L.append((i, e // pu))
        i += pu
    return L


def check_configuration(ell, n, s, d, rho0, K):
    """conditions 1-4 of Proposition C for the layer n; returns None if all hold, else a string"""
    u = n + 1 - 2 * s
    if u < 1:
        return "u < 1"
    pu = 5 ** u; ps = 5 ** s
    kd, pN = kinds(ell, n, s)
    # condition 1
    if not (1 <= K <= ell):
        return "1: K"
    if d % ell == 0:
        return "1: ell | d"
    if not (0 <= rho0 < pu and 0 <= rho0 + (K - 1) * d < pu):
        return "1: rows outside [0, 5^u)"
    cols = []          # (kind index, i, power) of the row rho0
    for idx, (eta, b0, o) in enumerate(kd):
        deta = (pow(eta, -1, pN) * d) % pN
        if 2 * deta > pN:
            deta -= pN                            # least absolute residue of eta^(-1) d mod 5^N
        base = row_terms(eta, o, rho0, ell, pu, pN)
        if base and deta % ell == 0:
            return "2: ell | d_eta for a kind with a term"
        for t in range(1, K):
            cur = row_terms(eta, o, rho0 + t * d, ell, pu, pN)
            if cur != sorted((i + t * deta, m) for i, m in base):
                return "2: rows not translates"
        for i, m in base:
            cols.append((idx, i, m, b0, deta))
    c = len(cols)
    if c < 1 or K < 2 * c:
        return "3: K < 2c or c = 0"
    ys = {}
    for idx, i, m, b0, deta in cols:
        y = (-(b0 + ps * i) * pow(ps * deta, -1, ell)) % ell
        ys[y] = ys.get(y, 0) + 1
    if 1 not in ys.values():
        return "4: no column with a y of its own"
    return None


def row_terms_brute(eta, o, rho, ell, pu, pN):
    """the same set as row_terms, by running over ALL i in [0, ell) (for self-tests)"""
    i = np.arange(ell, dtype=object) if ell * pN > 2 ** 62 else np.arange(ell, dtype=np.int64)
    e = (o + eta * i) % pN
    sel = np.nonzero(e % pu == rho)[0]
    return [(int(k), int(e[k] // pu)) for k in sel]


# ---------------------------------------------------------------- Lemma U (README.md, section 2)
def zeta_base(R, top):
    """rule of the certificates: x = 2, 3, ...: first with z = x^((R-1)/5^top) of exact order 5^top"""
    R = mpz(R)
    x = 2
    while True:
        z = powmod(x, (R - 1) // 5 ** top, R)
        if powmod(z, 5 ** (top - 1), R) != 1:
            if powmod(z, 5 ** top, R) != 1:
                raise RuntimeError("order")
            return z
        x += 1
        if x > 10000:
            raise RuntimeError("no zeta")


def unit_values(R, ell, s, n, zeta):
    """w_j = (tau^j eta_n mod r)^((R-1)/ell), 0 <= j < 5^r, r = min(n, s):
    eta_j = prod_{delta in mu_4} (1 - zeta^(6 delta t_j)) / (1 - zeta^(delta t_j)),  t_j = 6^(5^(n-r) j) mod 5^(n+1).
    zeta must have exact order 5^(n+1) in F_R."""
    R = mpz(R)
    M = 5 ** (n + 1)
    r = min(n, s)
    if powmod(zeta, M, R) != 1 or powmod(zeta, M // 5, R) == 1:
        raise RuntimeError("order of zeta")
    i4 = pow(2, 5 ** n, M)                         # element of order 4 of (Z/M)^*
    mu4 = [1, i4, i4 * i4 % M, i4 * i4 * i4 % M]
    if mu4[2] != M - 1 or len(set(mu4)) != 4:
        raise RuntimeError("mu_4")
    step = pow(6, 5 ** (n - r), M)
    ex = (R - 1) // ell
    out = []
    t = 1
    for j in range(5 ** r):
        num = mpz(1); den = mpz(1)
        for dl in mu4:
            e = dl * t % M
            den = den * (1 - powmod(zeta, e, R)) % R
            num = num * (1 - powmod(zeta, 6 * e % M, R)) % R
        if den == 0 or num == 0:
            raise RuntimeError("zero")
        out.append(powmod(num * invert(den, R) % R, ex, R))
        t = t * step % M
    if t != 1:
        raise RuntimeError("tau does not have order 5^r")
    return out


_PHI = {}


def phi_poly(ell, r):
    """Phi_{5^r} mod ell = (X^(5^r) - 1)/(X^(5^(r-1)) - 1)"""
    key = (ell, r)
    if key not in _PHI:
        pr = 5 ** r
        big = nmod_poly([ell - 1] + [0] * (pr - 1) + [1], ell)
        low = nmod_poly([ell - 1] + [0] * (pr // 5 - 1) + [1], ell)
        q, rem = divmod(big, low)
        if not rem.is_zero() or q.degree() != pr - pr // 5:
            raise RuntimeError("Phi")
        if len(_PHI) > 64:
            _PHI.clear()
        _PHI[key] = q
    return _PHI[key]


_FACT = {}


def phi_factors(ell, r, f):
    """the irreducible factors of Phi_{5^r} mod ell, r <= s.  FLINT's factorisation is not trusted: we check that
    every factor has degree f = order of ell mod 5^r and that the product is Phi_{5^r}.  Since every irreducible
    factor of Phi_{5^r} mod ell has degree exactly the order of ell mod 5^r, a divisor of that degree is irreducible."""
    key = (ell, r)
    if key not in _FACT:
        pr = 5 ** r
        od = 1
        while pow(ell, od, pr) != 1:
            od += 1
        if od != f:
            raise RuntimeError("order of ell mod 5^r is not f (r > s?)")
        phi = phi_poly(ell, r)
        c, facs = phi.factor()
        prod = nmod_poly([1], ell)
        out = []
        for Pi, m in facs:
            if m != 1 or Pi.degree() != f or int(Pi[f]) != 1:
                raise RuntimeError("factor")
            prod = prod * Pi
            out.append(Pi)
        if prod != phi or len(out) * f != pr - pr // 5:
            raise RuntimeError("factors do not multiply to Phi")
        # table: X^j mod P_i for j < 5^r, as lists of f coefficients
        tabs = []
        for Pi in out:
            low = [int(Pi[k]) for k in range(f)]
            cur = [1] + [0] * (f - 1)
            tab = []
            for j in range(pr):
                tab.append(cur)
                top = cur[f - 1]
                nxt = [0] + cur[:f - 1]
                if top:
                    nxt = [(a - top * b) % ell for a, b in zip(nxt, low)]
                cur = nxt
            if cur != [1] + [0] * (f - 1):          # X^(5^r) = 1 mod P_i
                raise RuntimeError("X^(5^r) != 1 mod P")
            tabs.append(tab)
        if len(_FACT) > 64:
            _FACT.clear()
        _FACT[key] = tabs
    return _FACT[key]


def unit_test_components(R, ell, s, f, n, w):
    """gcd(sum d_j X^j, Phi_{5^r}) = 1, decided without discrete logarithms:
    the gcd is 1  iff  D = sum d_j X^j is nonzero modulo every irreducible factor P of Phi_{5^r};
    D mod P = sum_k (sum_j c_jk d_j) X^k with X^j mod P = sum_k c_jk X^k, and
    sum_j c_jk d_j = log_omega prod_j w_j^(c_jk).  So D mod P != 0 iff prod_j w_j^(c_jk) != 1 for some k < f.
    Returns True iff the gcd condition holds (this is an equivalence, not only a sufficient test)."""
    R = mpz(R)
    r = min(n, s)
    for tab in phi_factors(ell, r, f):
        nonzero = False
        for k in range(f):
            v = mpz(1)
            for wj, cj in zip(w, tab):
                if cj[k]:
                    v = v * powmod(wj, cj[k], R) % R
            if v != 1:
                nonzero = True
                break
        if not nonzero:
            return False
    return True


class Dlog:
    """discrete logarithms to the base omega in the subgroup of order ell of F_R^* (baby step - giant step)"""

    def __init__(self, R, ell, expected, cap=3_000_000):
        self.R = R = mpz(R); self.ell = ell
        if (R - 1) % ell:
            raise RuntimeError("ell does not divide R - 1")
        x = 2
        while True:
            om = powmod(x, (R - 1) // ell, R)
            if om != 1:
                break
            x += 1
        self.om = om
        self.m = m = max(1, min(ell, cap, isqrt(ell * max(1, expected)) + 1))
        tab = {}
        v = mpz(1)
        for i in range(m):
            tab[int(v)] = i
            v = v * om % R
        self.tab = tab
        self.step = invert(powmod(om, m, R), R)
        self.maxg = ell // m + 2

    def log(self, y):
        R = self.R; tab = self.tab; step = self.step
        y = mpz(y)
        for g in range(self.maxg):
            t = tab.get(int(y))
            if t is not None:
                return (g * self.m + t) % self.ell
            y = y * step % R
        raise RuntimeError("no logarithm: element not of order dividing ell")


def unit_test_literal(R, ell, s, n, w, dl):
    """Lemma U as stated: d_j = log_omega w_j, gcd(sum_j d_j X^j, Phi_{5^r}) = 1 in F_ell[X]"""
    r = min(n, s)
    d = [dl.log(x) for x in w]
    D = nmod_poly(d, ell)
    if D.is_zero():
        return False
    return D.gcd(phi_poly(ell, r)).degree() == 0


# ---------------------------------------------------------------- Theorem 1' (README.md, section 6)
def harmonic_table(ell):
    """Hs[k] = sum_{x < k} inv(x mod ell) mod-free (int64), k = 0..2 ell, inv(0) := 0; inverses from a primitive root"""
    m = ell - 1; qs = []
    q = 2; mm = m
    while q * q <= mm:
        if mm % q == 0:
            qs.append(q)
            while mm % q == 0:
                mm //= q
        q += 1
    if mm > 1:
        qs.append(mm)
    g = 2
    while any(pow(g, m // q, ell) == 1 for q in qs):
        g += 1
    pw = np.empty(m, dtype=np.int64)
    pw[0] = 1
    have = 1
    while have < m:
        k = min(have, m - have)
        pw[have:have + k] = pw[:k] * pow(g, have, ell) % ell
        have += k
    inv = np.zeros(ell, dtype=np.int64)
    # g^k * g^(m-k) = 1
    inv[pw[1:]] = pw[:0:-1]
    inv[1] = 1
    # spot check of the table (every 997th entry and the ends) -- the full check costs memory
    idx = np.unique(np.concatenate((np.arange(1, ell, 997, dtype=np.int64), np.array([1, 2, ell - 2, ell - 1], dtype=np.int64))))
    if not bool(np.all(idx * inv[idx] % ell == 1)) or int(np.count_nonzero(inv)) != m:
        raise RuntimeError("inverse table")
    del pw
    Hs = np.empty(2 * ell + 1, dtype=np.int64)
    Hs[0] = 0
    np.cumsum(inv, out=Hs[1:ell + 1])
    Hs[ell + 1:] = Hs[1:ell + 1] + Hs[ell]
    return Hs


def W1(Hs, ell, s, y, h, e):
    """coefficients (length 5^s) of W_1(y, h, e) = sum_{0 <= u <= U + h, y + u != 0 mod ell} Y^(e u)/(y + u),
    U = (ell 5^s - 3)/2, in F_ell[Y]/(Y^(5^s) - 1).  For u = c + 5^s t (0 <= c < 5^s, 0 <= t <= T_c):
    1/(y + c + 5^s t) = 5^(-s) / (x_c + t), x_c = (y + c) 5^(-s) mod ell; T_c + 1 <= ell, so the sum over t is
    5^(-s) (Hs[x_c + T_c + 1] - Hs[x_c]) (the term with x = 0 mod ell is the omitted one)."""
    ps = 5 ** s
    top = (ell * ps - 3) // 2 + h
    c = np.arange(ps, dtype=np.int64)
    if top < ps - 1:
        raise RuntimeError("range")
    T = (top - c) // ps                      # last t for the class c
    if int(T.max()) + 1 > ell:
        raise RuntimeError("more than one period")
    psi = pow(ps, -1, ell)
    x = (y + c) % ell * psi % ell
    val = (Hs[x + T + 1] - Hs[x]) % ell * psi % ell
    out = np.zeros(ps, dtype=np.int64)
    out[c * (e % ps) % ps] = val             # e is a unit mod 5^s: a permutation
    return out


def V1(Hs, ell, s, y, h):
    """V_1(y, h; 1) = W_1(y, h, 1) + Y^(-1) W_1(1 - y, 1 - h, -1)"""
    a = W1(Hs, ell, s, y % ell, h, 1)
    b = W1(Hs, ell, s, (1 - y) % ell, 1 - h, -1)
    return (a + np.roll(b, -1)) % ell        # multiplication by Y^(-1): coefficient k+1 -> k


def W1_def(ell, s, y, h, e):
    """W_1 from the definition, term by term (self-test only)"""
    ps = 5 ** s
    out = [0] * ps
    for u in range((ell * ps - 3) // 2 + h + 1):
        if (y + u) % ell:
            k = e * u % ps
            out[k] = (out[k] + pow(y + u, -1, ell)) % ell
    return out


def thm1prime(ell, s, maxpairs=24):
    """True iff the pairs tried prove: for every irreducible factor P of Phi_{5^s} mod ell the map
    (y, h) -> V_1(y, h; 1)^(5^s) mod P is not constant.  (gcd of Phi_{5^s} with the differences to (y,h) = (0,0).)
    Also checks Lemma D on the first pair: V_1(0,1;1) - V_1(0,0;1) = 2 Y^(-(U+2)) / (0 - 1/2)."""
    ps = 5 ** s
    Hs = harmonic_table(ell)
    Phi = phi_poly(ell, s)

    def z(y, h):
        v = V1(Hs, ell, s, y, h)
        return v, pow(nmod_poly(v.tolist(), ell) % Phi, ps, Phi)

    v00, ref = z(0, 0)
    g = Phi
    used = 0
    first = True
    for y in range(ell):
        for h in (0, 1):
            if (y, h) == (0, 0):
                continue
            v, zz = z(y, h)
            if first:
                first = False
                U = (ell * ps - 3) // 2
                exp = np.zeros(ps, dtype=np.int64)
                exp[(-(U + 2)) % ps] = (2 * pow((-pow(2, -1, ell)) % ell, -1, ell)) % ell
                if not bool(np.all((v - v00) % ell == exp)):
                    raise RuntimeError("Lemma D does not hold for the computed V_1")
            g = g.gcd((zz - ref) % Phi)
            used += 1
            if g.degree() == 0:
                return True, used
            if used >= maxpairs:
                return False, used
    return False, used
