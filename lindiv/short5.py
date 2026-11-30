#!/usr/bin/env python3
"""Experiment (2026-11-30, not audited): the "short form" of Sinnott-Washington for p = 5, 7.

Psi(T) = sum_{eta in Delta/+-1} prod_{eta' != eta} (1 - T^(eta' p^s ell)) * sum_{0<b<p^s ell, ell !| b, b = eta^-1 mod p^s} b^-1 T^(eta b)
(exponents mod M = p^(n+1), coefficients in F_ell).  Claim to be tested: for n >= 2s-1,
  deg gcd(Psi, Phi_M)  /  (f p^(n+1-s))   ==   deg gcd(sum_j c_j X^j, Phi_{p^n})  /  (f p^(n-s))
(number of Frobenius orbits of characters chi with S(chi) = 0), c_j as in README.md section 3.
usage: short5.py p ell nmax
"""
import sys
from flint import nmod_poly
from units3 import params

def cyclo(p, k, ell):          # Phi_{p^k} mod ell
    a = [0] * (p ** k + 1); a[0] = -1; a[-1] = 1
    b = [0] * (p ** (k - 1) + 1); b[0] = -1; b[-1] = 1
    return nmod_poly(a, ell) // nmod_poly(b, ell)

def brute_c(p, ell, n):
    M = p ** (n + 1); F = ell * M; g = p + 1
    idx = {}
    D = sorted({pow(x, p ** n, M) for x in range(1, p)})
    x = 1
    for j in range(p ** n):
        for d in D:
            idx[d * x % M] = j
        x = x * g % M
    c = [0] * (p ** n)
    inv = [0] + [pow(a, -1, ell) for a in range(1, ell)]
    for a in range(1, (F + 1) // 2):
        if a % p and a % ell:
            c[idx[a % M]] = (c[idx[a % M]] + inv[a % ell]) % ell
    return c

def psi(p, ell, n, s):
    M = p ** (n + 1); ps = p ** s
    D = sorted({pow(x, p ** n, M) for x in range(1, p)})
    reps = [d for d in D if d < M - d]            # Delta / +-1 (one of d, -d)
    tot = nmod_poly([0], ell)
    X = lambda e: nmod_poly([0] * (e % M) + [1], ell)
    modp = nmod_poly([-1] + [0] * (M - 1) + [1], ell)
    for eta in reps:
        b0 = pow(eta, -1, ps)
        co = [0] * M
        for b in range(b0, ps * ell, ps):
            if b % ell:
                e = eta * b % M
                co[e] = (co[e] + pow(b, -1, ell)) % ell
        term = nmod_poly(co, ell)
        for e2 in reps:
            if e2 != eta:
                term = term * (nmod_poly([1], ell) - X(e2 * ps * ell)) % modp
        tot = (tot + term) % modp
    return tot

if __name__ == "__main__":
    p, ell, nmax = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    s, f = params(p, ell)
    for n in range(max(1, 2 * s - 1), nmax + 1):
        g1 = psi(p, ell, n, s).gcd(cyclo(p, n + 1, ell)).degree()
        g2 = nmod_poly(brute_c(p, ell, n), ell).gcd(cyclo(p, n, ell)).degree()
        o1 = g1 / (f * p ** (n + 1 - s)); o2 = g2 / (f * p ** (n - s)) if n >= s else None
        print(f"p={p} ell={ell} (s,f)=({s},{f}) n={n}: orbits with Psi=0: {o1}   orbits with S(chi)=0: {o2}   {'OK' if o1 == o2 else 'MISMATCH'}")
