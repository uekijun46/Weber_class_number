#!/usr/bin/env python3
"""Unit certificates for the layers n < n0(ell) of the cyclotomic Z_5-extension (exploratory).

Statement certified for (ell, n), ell an odd prime != 5:
    ell does not divide h(k_{5^n}) / h(k_{5^(n-1)}).
Certificate: a prime R = 1 mod 2*ell*5^(n+1) with
    gcd( sum_{j < 5^r} d_j X^j ,  Phi_{5^r}(X) ) = 1  in F_ell[X],      r = min(n, s),
    d_j = log_omega( eta_n(t_j)^((R-1)/ell) ),   t_j = 6^(5^(n-r) j),
    eta_n(t) = prod_{delta in mu_4} (1 - zeta^(6 delta t)) / (1 - zeta^(delta t)),
    zeta of exact order 5^(n+1) modulo R,  omega of order ell modulo R.
The condition does not depend on omega.  It may depend on zeta (i.e. on the prime above R) when n > s;
the lemma holds for every zeta, so one zeta with gcd = 1 suffices.  Rule used here: x = 2, 3, ... is the
first integer such that z = x^((R-1)/5^n0) has exact order 5^n0, and zeta = z^(5^(n0-n-1)) for layer n.
Why this suffices: README.md.  R is proved prime by Pocklington's criterion
(the factored part 2*ell*5^(n0) of R-1 exceeds sqrt(R)).

One R = 1 mod 2*ell*5^(n0) is used for all layers of a given ell when possible.
Output line:   ell s f n0 R [n:R' ...]
"""
import sys
from math import isqrt, gcd
from gmpy2 import mpz, powmod, is_prime, invert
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


def n0(ell, s):
    n = 2 * s
    while not (p ** (n - s + 1) > 4 and 8 * ell * ell * p ** (n + 1) <= (p ** (n - s + 1) - 4) ** 2):
        n += 1
    return n


def pocklington(R, ell, e):
    """R - 1 = k * 2 * ell * 5^e with k < 2*ell*5^e.  Returns True iff primality is proved."""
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


def phi_poly(r, ell):
    D = p ** r
    a = [0] * (D + 1); a[0] = ell - 1; a[D] = 1
    b = [0] * (D // p + 1); b[0] = ell - 1; b[D // p] = 1
    return nmod_poly(a, ell) // nmod_poly(b, ell)


class Dlog:
    """discrete logarithm in the subgroup of order ell of F_R^*"""
    def __init__(self, R, ell, ndlogs):
        self.R = R; self.ell = ell
        y = 2
        while True:
            w = powmod(y, (R - 1) // ell, R)
            if w != 1:
                break
            y += 1
        self.w = w
        if ndlogs * isqrt(ell) > 4 * ell:        # full table
            self.m = ell
        else:
            self.m = isqrt(ell) + 1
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


def layer_ok(R, ell, s, n, zeta_top, e_top, dl):
    """gcd condition for layer n using R (R = 1 mod 5^e_top, zeta_top of order 5^e_top)"""
    M = p ** (n + 1)
    zeta = powmod(zeta_top, p ** (e_top - n - 1), R)
    r = min(n, s); D = p ** r
    Delta = [pow(a, p ** n, M) for a in range(1, p)]
    g = 1 + p
    tau = pow(g, p ** (n - r), M)
    d = []
    t = 1
    ex = (R - 1) // ell
    for j in range(D):
        num = mpz(1); den = mpz(1)
        for dlt in Delta:
            e = dlt * t % M
            num = num * (1 - powmod(zeta, e * g % M, R)) % R
            den = den * (1 - powmod(zeta, e, R)) % R
        d.append(dl.log(powmod(num * invert(den, R) % R, ex, R)))
        t = t * tau % M
    return nmod_poly(d, ell).gcd(phi_poly(r, ell)).degree() == 0


def certify(ell, maxR=60):
    s, f = params(ell)
    top = n0(ell, s)                 # layers 1..top-1, R = 1 mod 2*ell*5^top
    todo = list(range(1, top))
    ndl = sum(p ** min(n, s) for n in todo)
    used = {}
    step = 2 * ell * p ** top
    k = 0; tried = 0
    while todo:
        k += 1
        R = mpz(1 + k * step)
        if not is_prime(R):
            continue
        if not pocklington(R, ell, top):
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
        dl = Dlog(R, ell, sum(p ** min(n, s) for n in todo))
        rest = []
        for n in todo:
            if layer_ok(R, ell, s, n, z, top, dl):
                used[n] = int(R)
            else:
                rest.append(n)
        todo = rest
    return s, f, top, used


def line(ell, s, f, top, used):
    from collections import Counter
    R0 = Counter(used.values()).most_common(1)[0][0]
    exc = " ".join(f"{n}:{R}" for n, R in sorted(used.items()) if R != R0)
    return f"{ell} {s} {f} {top} {R0}" + (" " + exc if exc else "")


if __name__ == "__main__":
    # usage: units2.py lo hi residue modulus
    from sympy import primerange
    lo, hi, res, mod = (int(x) for x in sys.argv[1:5])
    for idx, ell in enumerate(primerange(max(lo, 3), hi)):
        if ell == p or idx % mod != res:
            continue
        s, f, top, used = certify(ell)
        if used is None:
            print(f"FAIL {ell}", flush=True)
            raise SystemExit(1)
        print(line(ell, s, f, top, used), flush=True)
