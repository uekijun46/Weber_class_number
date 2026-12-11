#!/usr/bin/env python3
"""Unit certificates, general odd prime p, without discrete logarithms (faster for large ell).

Same statement and same file format as units2.py:   ell s f n0 R [n:R' ...]
For (ell, n) and a prime R = 1 mod 2*ell*p^n0 the test here is, for EVERY irreducible factor P_i of
Phi_{p^r} mod ell (r = min(n,s)), with q_i = (X^(p^r)-1)/P_i = sum_j a_ij X^j:
      ( prod_j eta_n(t_j)^(a_ij) )^((R-1)/ell)  !=  1   in F_R,
i.e. sum_j a_ij d_j != 0 (d_j as in units2.py).  This is the coefficient of X^0 of q_i(X) * sum_j d_j X^(-j),
so it implies that the reciprocal of P_i does not divide sum_j d_j X^j; when it holds for all i, the gcd
condition of Lemma U holds for the same R and the same zeta.  Hence every line written here is a valid
certificate in the sense of units2.py (with the same rule for zeta), and can be rechecked by any verifier
of the gcd condition.  (The test here is stronger than the gcd condition; it may reject an R that the gcd
condition accepts, in which case the next prime R is tried for that layer.)

For p >= 11 a layer that fails this componentwise test is decided by the gcd condition of Lemma U itself, with the
same R and the same zeta (layer_ok_gcd); such lines are certificates in the same sense.  p = 5, 7: unchanged.

zeta rule (as in units2.py): x = 2,3,... first with z = x^((R-1)/p^n0) of exact order p^n0; zeta = z^(p^(n0-n-1)).

usage: units3.py p lo hi residue modulus [class24|class26]
  p = 11, 13: layers n < n1(ell) (README_p11.md, README_p13.md); for p >= 11 a layer that fails the componentwise test is retried
  with the gcd condition (same R, same zeta).
  p = 5: layers n < n0(ell) (README section 1);   p = 7: layers n < n1(ell) (README_p7.md).
  class24 (p = 5 only): only primes ell = 24 mod 25 with s = 2.
  class26 (p = 7 only): only primes ell = 19, 31 mod 49 (order 6 mod 49) with s = 2, i.e. ell^6 != 1 mod 343.
"""
import sys
from math import gcd
from gmpy2 import mpz, powmod, is_prime, invert
from flint import nmod_poly


def params(p, ell):
    f = 1
    while pow(ell, f, p) != 1:
        f += 1
    s = 1
    while (pow(ell, f, p ** (s + 1)) - 1) % p ** (s + 1) == 0:
        s += 1
    return s, f


def n0_p5(ell, s):
    p = 5
    n = 2 * s
    while not (p ** (n - s + 1) > 4 and 8 * ell * ell * p ** (n + 1) <= (p ** (n - s + 1) - 4) ** 2):
        n += 1
    return n


def n1_p7(ell, s):
    """least n >= 3s-1 with 100 * 7^(n+1-3s) >= 36481 * ell^2   (7^N >= 19.1 * ell * 7^((n+1+s)/2))"""
    n = 3 * s - 1
    while 100 * 7 ** (n + 1 - 3 * s) < 36481 * ell * ell:
        n += 1
    return n


def n1_p11(ell, s):
    """least n >= 5s-1 with 10^8 * 11^(n+1-5s) >= 1621^4 * ell^4   (11^(n+1-5s) >= (16.21 ell)^4, README_p11.md)"""
    n = 5 * s - 1
    while 10 ** 8 * 11 ** (n + 1 - 5 * s) < 1621 ** 4 * ell ** 4:
        n += 1
    return n


def n1_p13(ell, s):
    """least n >= 5s-1 with 10^8 * 13^(n+1-5s) >= 1573^4 * ell^4   (13^(n+1-5s) >= (15.73 ell)^4, README_p13.md)"""
    n = 5 * s - 1
    while 10 ** 8 * 13 ** (n + 1 - 5 * s) < 1573 ** 4 * ell ** 4:
        n += 1
    return n


def bound(p, ell, s):
    if p == 5:
        return n0_p5(ell, s)
    if p == 7:
        return n1_p7(ell, s)
    if p == 11:
        return n1_p11(ell, s)
    if p == 13:
        return n1_p13(ell, s)
    raise ValueError("p")


def pocklington(R, ell, p, e):
    Fp = 2 * ell * p ** e
    if (R - 1) % Fp or (R - 1) // Fp >= Fp:
        return False
    for q in (2, ell, p):
        a = 2
        while True:
            if powmod(a, R - 1, R) != 1:
                return False
            if gcd(int(powmod(a, (R - 1) // q, R)) - 1, int(R)) == 1:
                break
            a += 1
            if a > 200:
                return False
    return True


def xd1(d, ell):
    c = [0] * (d + 1); c[0] = ell - 1; c[d] = 1
    return nmod_poly(c, ell)


def cofactors(p, r, ell):
    D = p ** r
    Phi = xd1(D, ell) // xd1(D // p, ell)
    lead, facs = Phi.factor()
    out = []
    top = xd1(D, ell)
    # irreducibility without trusting factor(): every irreducible factor of Phi_{p^r} mod ell has degree
    # fr = order of ell mod p^r, so (p-1)p^(r-1)/fr factors of degree fr whose product is Phi are irreducible
    fr = 1
    while pow(ell, fr, D) != 1:
        fr += 1
    if len(facs) * fr != (p - 1) * D // p or any(P.degree() != fr for P, e in facs):
        raise RuntimeError("unexpected factorisation")
    prod = nmod_poly([1], ell)
    for P, e in facs:
        prod = prod * P
    if prod != Phi:
        raise RuntimeError("factors do not multiply to Phi")
    for P, e in facs:
        if e != 1:
            raise RuntimeError("repeated factor")
        a = [int(c) for c in (top // P).coeffs()]
        out.append(a)
    return out


def layer_ok(p, R, ell, s, n, z_top, e_top, cof):
    M = p ** (n + 1)
    zeta = powmod(z_top, p ** (e_top - n - 1), R)
    r = min(n, s); D = p ** r
    g = 1 + p
    Delta = [pow(a, p ** n, M) for a in range(1, p)]
    # t_j = tau^j = 1 + p^(n-r+1) u_j ;  zeta^(c t_j) = zeta^c * rho^(c u_j),  rho = zeta^(p^(n-r+1)) of order p^r
    sh = p ** (n - r + 1)
    rho = powmod(zeta, sh, R)
    rp = [mpz(1)] * D
    for k in range(1, D):
        rp[k] = rp[k - 1] * rho % R
    zd = [(d % D, powmod(zeta, d, R)) for d in Delta]
    zg = [(d * g % M % D, powmod(zeta, d * g % M, R)) for d in Delta]
    tau = pow(g, p ** (n - r), M)
    conj = []
    t = 1
    for j in range(D):
        u = (t - 1) // sh
        num = mpz(1); den = mpz(1)
        for (c, zc) in zg:
            num = num * (1 - zc * rp[c * u % D]) % R
        for (c, zc) in zd:
            den = den * (1 - zc * rp[c * u % D]) % R
        conj.append(num * invert(den, R) % R)
        t = t * tau % M
    ex = (R - 1) // ell
    for a in cof[r]:
        z = mpz(1)
        for c, aj in zip(conj, a):
            if aj:
                z = z * powmod(c, aj, R) % R
        if powmod(z, ex, R) == 1:
            return False
    return True


def phi_poly(p, r, ell):
    D = p ** r
    return xd1(D, ell) // xd1(D // p, ell)


def layer_ok_gcd(p, R, ell, s, n, z_top, e_top, dl):
    """the gcd condition of Lemma U itself (with discrete logarithms); used when s >= 3"""
    M = p ** (n + 1)
    zeta = powmod(z_top, p ** (e_top - n - 1), R)
    r = min(n, s); D = p ** r
    g = 1 + p
    Delta = [pow(a, p ** n, M) for a in range(1, p)]
    sh = p ** (n - r + 1)
    rho = powmod(zeta, sh, R)
    rp = [mpz(1)] * D
    for k in range(1, D):
        rp[k] = rp[k - 1] * rho % R
    zd = [(d % D, powmod(zeta, d, R)) for d in Delta]
    zg = [(d * g % M % D, powmod(zeta, d * g % M, R)) for d in Delta]
    tau = pow(g, p ** (n - r), M)
    ex = (R - 1) // ell
    dv = []
    t = 1
    for j in range(D):
        u = (t - 1) // sh
        num = mpz(1); den = mpz(1)
        for (c, zc) in zg:
            num = num * (1 - zc * rp[c * u % D]) % R
        for (c, zc) in zd:
            den = den * (1 - zc * rp[c * u % D]) % R
        dv.append(dl.log(powmod(num * invert(den, R) % R, ex, R)))
        t = t * tau % M
    return nmod_poly(dv, ell).gcd(phi_poly(p, r, ell)).degree() == 0


BIG_D = 50000        # layers with at least this many conjugates are computed by units_big.py (same decision)


class Dlog2:
    """discrete logarithm in the subgroup of order ell of F_R^*: baby steps and giant steps with a table of about
    sqrt(ell * ndlogs) entries (at most ell and at most CAP, to bound the memory: about 100 bytes per entry).
    Same base w and same values as units2.Dlog; only the size of the table differs (units2.Dlog uses sqrt(ell)
    entries unless ndlogs > 4 sqrt(ell), which is slow for s = 3, 4)."""
    CAP = 1 << 23

    def __init__(self, R, ell, ndlogs):
        from math import isqrt
        self.R = R; self.ell = ell
        y = 2
        while True:
            w = powmod(y, (R - 1) // ell, R)
            if w != 1:
                break
            y += 1
        self.w = w
        self.m = min(ell, isqrt(ell * max(ndlogs, 1)) + 1, self.CAP)
        self.baby = {}
        x = mpz(1)
        for i in range(self.m):
            self.baby[int(x)] = i
            x = x * w % R
        self.giant = invert(powmod(w, self.m, R), R)

    def log(self, h):
        x = h
        for i in range(self.ell // self.m + 2):
            j = self.baby.get(int(x))
            if j is not None:
                return (i * self.m + j) % self.ell
            x = x * self.giant % self.R
        raise RuntimeError("dlog failed")


def certify(p, ell, maxR=80, top=None):
    """top = None: layers n < bound(p, ell, s).  Otherwise layers n < top, with R = 1 mod 2*ell*p^top
    (used by cert_gen.py with top = n_c(ell), README_cauchy.md)."""
    s, f = params(p, ell)
    if top is None:
        top = bound(p, ell, s)
    use_gcd = s >= 3
    cof = None if use_gcd else {r: cofactors(p, r, ell) for r in range(1, min(s, top - 1) + 1)}
    todo = list(range(1, top))
    used = {}
    big_field = None
    step = 2 * ell * p ** top
    k = 0; tried = 0
    while todo:
        k += 1
        R = mpz(1 + k * step)
        if not is_prime(R):
            continue
        if not pocklington(R, ell, p, top):
            raise RuntimeError(f"Pocklington failed for {R}")
        tried += 1
        if tried > maxR:
            return s, f, top, None
        x = 2
        while True:
            z = powmod(x, (R - 1) // p ** top, R)
            if powmod(z, p ** (top - 1), R) != 1:
                break
            x += 1
        rest = []
        dl = None
        if use_gcd:
            dl = Dlog2(R, ell, sum(p ** min(n, s) for n in todo))
        for n in todo:
            if use_gcd and p ** min(n, s) >= BIG_D:
                # same decision as layer_ok_gcd, computed faster (units_big.py)
                import units_big
                if big_field is None:
                    big_field = units_big.Field(p, ell)
                ok = units_big.layer_ok_big(p, R, ell, s, n, z, top, dl, big_field)
            elif use_gcd:
                ok = layer_ok_gcd(p, R, ell, s, n, z, top, dl)
            else:
                ok = layer_ok(p, R, ell, s, n, z, top, cof)
                if not ok and p >= 11:
                    # p >= 11 only (the files for p = 5, 7 are unchanged): when the componentwise test fails, try
                    # the gcd condition itself for the same R and zeta (for small ell, e.g. ell = 3 with 22 factors
                    # of Phi_121, the componentwise test almost never passes)
                    if dl is None:
                        dl = Dlog2(R, ell, sum(p ** min(m, s) for m in todo))
                    ok = layer_ok_gcd(p, R, ell, s, n, z, top, dl)
            if ok:
                used[n] = int(R)
            else:
                rest.append(n)
        todo = rest
    return s, f, top, used


def class26(lo, hi):
    """primes ell in [lo, hi) with ell = 19 or 31 mod 49 and ell^6 != 1 mod 343, in increasing order"""
    q = lo - lo % 49
    while q < hi:
        for a in (19, 31):
            x = q + a
            if lo <= x < hi and pow(x, 6, 343) != 1 and is_prime(x):
                yield x
        q += 49


def line(ell, s, f, top, used):
    from collections import Counter
    R0 = Counter(used.values()).most_common(1)[0][0]
    exc = " ".join(f"{n}:{R}" for n, R in sorted(used.items()) if R != R0)
    return f"{ell} {s} {f} {top} {R0}" + (" " + exc if exc else "")


if __name__ == "__main__":
    from sympy import primerange
    p, lo, hi, res, mod = (int(x) for x in sys.argv[1:6])
    cls = sys.argv[6] if len(sys.argv) > 6 else ""
    if cls == "class24":
        if p != 5:
            raise SystemExit("class24 is for p = 5")
        start = lo + ((24 - lo) % 25)
        cands = (q for q in range(start, hi, 25) if q % 125 != 124 and is_prime(q))
    elif cls == "class26":
        if p != 7:
            raise SystemExit("class26 is for p = 7")
        cands = class26(lo, hi)
    else:
        cands = primerange(max(lo, 3), hi)
    for idx, ell in enumerate(cands):
        if ell == p or ell == 2 or idx % mod != res:
            continue
        s, f, top, used = certify(p, ell)
        if used is None:
            print(f"FAIL {ell}", flush=True)
            raise SystemExit(1)
        print(line(ell, s, f, top, used), flush=True)
