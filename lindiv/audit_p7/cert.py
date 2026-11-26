#!/usr/bin/env python3
"""Audit-side verifier of the unit certificates (Lemma U), general odd prime p.  Imports nothing of the author.

Line format:  ell s f top R [n:R' ...]     (top = n1(ell) for p = 7, n0(ell) for p = 5)
zeta rule (README.md section 2): x = 2,3,... first with z = x^((R-1)/p^top) of exact order p^top;
layer n uses zeta = z^(p^(top-n-1)) (order p^(n+1)).

For a layer n, r = min(n, s), t_j = g^(p^(n-r) j) (g = p+1), j < p^r,
   eta_j = prod_{delta in mu_{p-1}} (1 - zeta^(g delta t_j)) / (1 - zeta^(delta t_j)),   w_j = eta_j^((R-1)/ell).
Three tests are implemented:
  gcd    : d_j = log_omega(w_j) (omega = an element of order ell; table or BSGS), then
           gcd(sum d_j X^j, Phi_{p^r}) = 1 in F_ell[X] (FLINT).           [Lemma U literally]
  shift  : for every irreducible factor P_i of Phi_{p^r} mod ell, with q_i = (X^(p^r)-1)/P_i = sum a_ij X^j,
           there is k with prod_j w_{j+k}^{a_ij} != 1.  This is EQUIVALENT to the gcd condition
           (prod_j w_{j+k}^{a_ij} = omega^(coefficient of X^(-k) in q_i(X) * sum d_j X^(-j)); all coefficients
           vanish iff P_i | sum d_j X^(-j)).  No discrete logarithms.  Returns also the largest k needed.
  factor : the k = 0 case only (the test of units3.py as described in its docstring).
"""
from gmpy2 import mpz, powmod, invert
from flint import nmod_poly


def zeta_base(p, R, top):
    R = mpz(R)
    x = 2
    while True:
        z = powmod(x, (R - 1) // p ** top, R)
        if powmod(z, p ** (top - 1), R) != 1:
            return z
        x += 1


def eta_w(p, R, ell, s, n, zeta):
    """w_j = eta_j^((R-1)/ell), j < p^r."""
    R = mpz(R)
    M = p ** (n + 1)
    r = min(n, s)
    g = p + 1
    if powmod(zeta, M, R) != 1 or powmod(zeta, M // p, R) == 1:
        raise RuntimeError("zeta has wrong order")
    Delta = [pow(t, p ** n, M) for t in range(1, p)]
    step = pow(g, p ** (n - r), M)
    out = []
    t = 1
    ex = (R - 1) // ell
    for j in range(p ** r):
        num = mpz(1)
        den = mpz(1)
        for d in Delta:
            e = d * t % M
            num = num * (1 - powmod(zeta, g * e % M, R)) % R
            den = den * (1 - powmod(zeta, e, R)) % R
        if den == 0 or num == 0:
            raise RuntimeError("zero")
        out.append(powmod(num * invert(den, R) % R, ex, R))
        t = t * step % M
    return out


_fac = {}


def cofactors(p, r, ell):
    """coefficient lists (length p^r) of q_i = (X^(p^r)-1)/P_i, P_i the irreducible factors of Phi_{p^r} mod ell."""
    key = (p, r, ell)
    if key not in _fac:
        pr = p ** r
        big = nmod_poly([ell - 1] + [0] * (pr - 1) + [1], ell)             # X^(p^r) - 1
        low = nmod_poly([ell - 1] + [0] * (pr // p - 1) + [1], ell)        # X^(p^(r-1)) - 1
        phi = big // low
        c, facs = phi.factor()
        res = []
        prod = nmod_poly([1], ell)
        # order of ell mod p^r (= degree of every irreducible factor of Phi_{p^r} mod ell), computed directly
        od = 1
        while pow(ell, od, pr) != 1:
            od += 1
        if len(facs) * od != pr - pr // p:
            raise RuntimeError("wrong number of factors")
        for P, m in facs:
            if m != 1:
                raise RuntimeError("repeated factor")
            if P.degree() != od:
                raise RuntimeError("factor of unexpected degree (not irreducible?)")
            prod = prod * P
            q = big // P
            if q * P != big:
                raise RuntimeError("division")
            co = [int(x) for x in q.coeffs()]
            res.append(co + [0] * (pr - len(co)))
        if prod * int(c) != phi and prod != phi:
            raise RuntimeError("factorisation does not multiply back")
        if len(_fac) > 50:
            _fac.clear()
        _fac[key] = (res, phi)
    return _fac[key]


def test_shift(p, R, ell, s, n, w, kmax=None):
    """returns (ok, worst_k): ok iff for every factor some shift k gives a nontrivial product."""
    R = mpz(R)
    r = min(n, s)
    pr = p ** r
    cof, _ = cofactors(p, r, ell)
    worst = 0
    for a in cof:
        found = False
        for k in range(pr if kmax is None else kmax + 1):
            v = mpz(1)
            for j in range(pr):
                if a[j]:
                    v = v * powmod(w[(j + k) % pr], a[j], R) % R
            if v != 1:
                found = True
                worst = max(worst, k)
                break
        if not found:
            return False, None
    return True, worst


def test_factor(p, R, ell, s, n, w):
    ok, k = test_shift(p, R, ell, s, n, w, kmax=0)
    return ok


class Dlog:
    """discrete logarithms in the subgroup of order ell of F_R^*: full table if ell <= TAB, else BSGS."""
    TAB = 400000

    def __init__(self, R, ell, expected=1000):
        self.R = R = mpz(R)
        self.ell = ell
        x = 2
        while True:
            om = powmod(x, (R - 1) // ell, R)
            if om != 1:
                break
            x += 1
        self.om = om
        if ell <= self.TAB:
            self.m = ell
        else:
            from math import isqrt
            self.m = min(ell, isqrt(ell * expected) + 1)
        tab = {}
        v = mpz(1)
        for i in range(self.m):
            tab[int(v)] = i
            v = v * om % R
        self.tab = tab
        self.giant = invert(powmod(om, self.m, R), R)

    def log(self, y):
        R = self.R
        y = mpz(y)
        i = 0
        while True:
            t = self.tab.get(int(y))
            if t is not None:
                return (i * self.m + t) % self.ell
            y = y * self.giant % R
            i += 1
            if i * self.m > self.ell + self.m:
                raise RuntimeError("log not found (element not in the subgroup?)")


_phi = {}


def phi_poly(p, r, ell):
    """Phi_{p^r} mod ell (no factorisation; the gcd test does not need the factors)."""
    key = (p, r, ell)
    if key not in _phi:
        pr = p ** r
        big = nmod_poly([ell - 1] + [0] * (pr - 1) + [1], ell)
        low = nmod_poly([ell - 1] + [0] * (pr // p - 1) + [1], ell)
        phi = big // low
        if phi * low != big or phi.degree() != pr - pr // p:
            raise RuntimeError("Phi")
        if len(_phi) > 200:
            _phi.clear()
        _phi[key] = phi
    return _phi[key]


def test_gcd(p, R, ell, s, n, w, dl):
    r = min(n, s)
    phi = phi_poly(p, r, ell)
    d = [dl.log(x) for x in w]
    D = nmod_poly(d, ell)
    return D.gcd(phi).degree() == 0 and not D.is_zero(), d


def parse(line):
    t = line.split()
    ell, s, f, top, R = (int(x) for x in t[:5])
    exc = {}
    for wd in t[5:]:
        a, b = wd.split(":")
        exc[int(a)] = int(b)
    return ell, s, f, top, R, exc
