#!/usr/bin/env python3
"""Unit certificates for small layers of the cyclotomic Z_p-extension (exploratory).

For an odd prime ell != p and n >= 1, a certificate for (ell, n) is, for every irreducible
factor P of Phi_{p^r} mod ell (r = min(n, s)), a prime R = 1 mod 2*ell*p^(n+1) such that
     prod_j  eta(t_j)^(a_j)   is not an ell-th power residue modulo a prime of k_{p^n} over R,
where q = (X^(p^r) - 1)/P = sum a_j X^j,  t_j = (1+p)^(p^(n-r) j),
eta(t) = prod_{delta in mu_(p-1)} (1 - zeta^(delta t (1+p))) / (1 - zeta^(delta t)),
zeta = x^((R-1)/p^(n+1)) for the least x >= 2 giving exact order p^(n+1).
This shows that ell does not divide h(k_{p^n})/h(k_{p^(n-1)})  (see README).

Output line:  ell n R0 [i:R ...]   (R0 for all factors except the listed ones; factors are
sorted by their coefficient lists, constant term first).
"""
import sys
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


def xd1(d, ell):
    c = [0] * (d + 1); c[0] = ell - 1; c[d] = 1
    return nmod_poly(c, ell)


def cofactors(p, r, ell):
    """exponent vectors a (length p^r) of q = (X^(p^r)-1)/P, P | Phi_{p^r}, sorted by P"""
    D = p ** r
    Phi = xd1(D, ell) // xd1(D // p, ell)
    lead, facs = Phi.factor()
    Ps = sorted([int(c) for c in P.coeffs()] for P, e in facs)
    if any(e != 1 for P, e in facs):
        raise RuntimeError("repeated factor")
    out = []
    for cs in Ps:
        q = xd1(D, ell) // nmod_poly(cs, ell)
        a = [int(c) for c in q.coeffs()]
        out.append(a + [0] * (D - len(a)))
    return out


def zeta_of(R, p, M):
    x = 2
    while True:
        z = powmod(x, (R - 1) // M, R)
        if powmod(z, M // p, R) != 1:
            return z
        x += 1


def conjugates(R, p, n, r):
    """eta(t_j) mod R, j = 0..p^r-1"""
    M = p ** (n + 1)
    zeta = zeta_of(R, p, M)
    Delta = [pow(a, p ** n, M) for a in range(1, p)]
    g = 1 + p
    tau = pow(g, p ** (n - r), M)
    out = []
    t = 1
    for j in range(p ** r):
        num = mpz(1); den = mpz(1)
        for dl in Delta:
            e = dl * t % M
            num = num * (1 - powmod(zeta, e * g % M, R)) % R
            den = den * (1 - powmod(zeta, e, R)) % R
        out.append(num * invert(den, R) % R)
        t = t * tau % M
    return out


def residue_is_power(R, ell, conj, a):
    z = mpz(1)
    for c, aj in zip(conj, a):
        if aj:
            z = z * powmod(c, aj, R) % R
    return powmod(z, (R - 1) // ell, R) == 1


def certify(p, n, ell, maxR=400):
    s, f = params(p, ell)
    r = min(n, s)
    cof = cofactors(p, r, ell)
    M = p ** (n + 1)
    step = 2 * ell * M
    todo = set(range(len(cof)))
    used = {}
    k = 0; tried = 0
    while todo:
        k += 1
        R = mpz(1 + k * step)
        if not is_prime(R):
            continue
        tried += 1
        if tried > maxR:
            return None
        conj = conjugates(R, p, n, r)
        for i in sorted(todo):
            if not residue_is_power(R, ell, conj, cof[i]):
                used[i] = int(R); todo.discard(i)
    return used


def line(ell, n, used):
    from collections import Counter
    R0 = Counter(used.values()).most_common(1)[0][0]
    exc = " ".join(f"{i}:{R}" for i, R in sorted(used.items()) if R != R0)
    return f"{ell} {n} {R0}" + (" " + exc if exc else "")


if __name__ == "__main__":
    # usage: units.py p lo hi residue modulus   (primes ell in [lo,hi) with index % modulus == residue)
    from sympy import primerange
    sys.path.insert(0, ".")
    p, lo, hi, res, mod = (int(x) for x in sys.argv[1:6])
    if p != 5:
        raise SystemExit("n0 is implemented for p = 5 only")
    from refl5g import n0
    for idx, ell in enumerate(primerange(max(lo, 3), hi)):
        if ell == p or idx % mod != res:
            continue
        s, f = params(p, ell)
        for n in range(1, n0(ell, s)):
            used = certify(p, n, ell)
            if used is None:
                print(f"FAIL {ell} {n}", flush=True)
                raise SystemExit(1)
            print(line(ell, n, used), flush=True)
