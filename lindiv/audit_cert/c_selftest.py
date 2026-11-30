#!/usr/bin/env python3
"""Audit, part c': the three deciders of c_units.py on synthetic data with known answer.
For a prime R = 1 mod ell and chosen d_j, put w_j = omega^(d_j).  Cases: d = coefficients of (a factor P_i of
Phi) * (random cofactor)  -> gcd != 1, must be rejected;  d = 0 -> rejected;  d random -> the verdict must agree
with the gcd computed from the d_j directly (FLINT) and with the plain Euclid."""
import random
from gmpy2 import mpz, powmod, is_prime
from flint import nmod_poly
from c_units import factors, test_resid, BSGS, gcd_plain, phi_coeffs

rng = random.Random(99)
tot = rej = bad = 0
for ell, r in ((11, 1), (31, 1), (19, 1), (7, 1), (101, 2), (251, 2), (7, 2), (1249, 2), (1000003, 1), (1000033, 2), (1000249, 2), (3001, 3), (7, 3)):
    k = 1
    while not is_prime(1 + 2 * ell * k):
        k += 1
    R = mpz(1 + 2 * ell * k)
    dl = BSGS(R, ell, 100)
    om = dl.om
    res, od, phi = factors(ell, r)
    D = 5 ** r
    c, fs = phi.factor()
    for trial in range(60):
        kind = trial % 3
        if kind == 0:
            P = rng.choice(fs)[0]
            co = nmod_poly([rng.randrange(ell) for _ in range(D - od)], ell)
            d = [int(x) for x in (P * co).coeffs()]
        elif kind == 1:
            d = [rng.randrange(ell) for _ in range(D)]
        else:
            d = [0] * D if trial % 2 else [rng.randrange(ell)] * D      # zero, or a multiple of 1 + X + ... + X^(D-1)
        d = d + [0] * (D - len(d))
        w = [powmod(om, x, R) for x in d]
        truth = nmod_poly(d, ell).gcd(phi).degree() == 0
        v1, _ = test_resid(R, ell, r, w)
        d2 = [dl.log(x) for x in w]
        v2 = gcd_plain(list(d2), phi_coeffs(r), ell) == 0
        tot += 1; rej += not truth
        if d2 != d or v1 != truth or v2 != truth or (kind != 1 and truth):
            bad += 1
print(f"synthetic cases {tot}, of them with gcd != 1: {rej}; wrong verdicts or wrong logarithms: {bad}")
