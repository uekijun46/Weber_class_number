#!/usr/bin/env python3
"""Tests of units_big.py against flint's polynomial gcd and against units3.layer_ok_gcd.
usage: test_units_big.py            (prints OK lines; exit status 1 on any mismatch)
"""
import sys, random
from flint import nmod_poly
from gmpy2 import mpz, powmod, is_prime, invert
import units3, units_big

bad = 0
rng = random.Random(20261202)

def first_primes(p, f, s, lo, count):
    out = []; l = lo
    while len(out) < count:
        l += 1
        if l != p and is_prime(l) and units3.params(p, l) == (s, f):
            out.append(l)
    return out

# (a) coprime_to_phi versus gcd: random polynomials, and polynomials with a planted common factor
na = 0
for p, fs in ((5, (1, 2, 4)), (7, (1, 2, 3, 6))):
    for f in fs:
        for s in (1, 2, 3, 4):
            for ell in first_primes(p, f, s, 3000 if s < 4 else 200000, 2):
                F = units_big.Field(p, ell)
                for r in range(1, s + 1):
                    D = p ** r
                    phi = units3.phi_poly(p, r, ell)
                    fac = [q for q, _ in phi.factor()[1]]
                    for trial in range(6):
                        if trial < 3:
                            d = nmod_poly([rng.randrange(ell) for _ in range(D)], ell)
                        else:                      # multiple of one or two irreducible factors of Phi_{p^r}
                            h = rng.choice(fac)
                            if trial == 5:
                                h = h * rng.choice(fac)
                            if h.degree() >= D:
                                continue
                            d = h * nmod_poly([rng.randrange(ell) for _ in range(D - h.degree())], ell)
                        dv = [int(c) for c in d.coeffs()]; dv += [0] * (D - len(dv))
                        want = d.gcd(phi).degree() == 0
                        got = units_big.coprime_to_phi(dv, p, r, ell, F)
                        na += 1
                        if want != got:
                            bad += 1; print("MISMATCH (a)", p, ell, f, s, r, trial, want, got)
print(f"(a) coprime_to_phi against gcd: {na} cases, mismatches so far {bad}", flush=True)

# (b) conjugate_logs against the loop of units3.layer_ok_gcd, and the decision of the layer
def dv_units3(p, R, ell, s, n, z_top, e_top, dl):
    M = p ** (n + 1); zeta = powmod(z_top, p ** (e_top - n - 1), R)
    r = min(n, s); D = p ** r; g = 1 + p
    Delta = [pow(a, p ** n, M) for a in range(1, p)]
    sh = p ** (n - r + 1); rho = powmod(zeta, sh, R)
    rp = [mpz(1)] * D
    for k in range(1, D):
        rp[k] = rp[k - 1] * rho % R
    zd = [(d % D, powmod(zeta, d, R)) for d in Delta]
    zg = [(d * g % M % D, powmod(zeta, d * g % M, R)) for d in Delta]
    tau = pow(g, p ** (n - r), M); ex = (R - 1) // ell
    dv = []; t = 1
    for j in range(D):
        u = (t - 1) // sh
        num = mpz(1); den = mpz(1)
        for (c, zc) in zg:
            num = num * (1 - zc * rp[c * u % D]) % R
        for (c, zc) in zd:
            den = den * (1 - zc * rp[c * u % D]) % R
        dv.append(dl.log(powmod(num * invert(den, R) % R, ex, R)))
        t = t * tau % M
    return dv

nb = 0
for p, ell in ((5, 1006249), (5, 1034627), (5, 3001), (7, 1000393), (7, 2403), (5, 4999999)):
    if not is_prime(ell):
        continue
    s, f = units3.params(p, ell)
    if s < 3:
        continue
    top = 2 * s + 3
    step = 2 * ell * p ** top; k = 0; nR = 0
    while nR < 2:
        k += 1; R = mpz(1 + k * step)
        if not is_prime(R):
            continue
        nR += 1
        x = 2
        while True:
            z = powmod(x, (R - 1) // p ** top, R)
            if powmod(z, p ** (top - 1), R) != 1:
                break
            x += 1
        dl = units3.Dlog2(R, ell, 10 ** 5)
        F = units_big.Field(p, ell)
        for n in range(1, top):
            if p ** min(n, s) > 80000:
                continue
            a = dv_units3(p, R, ell, s, n, z, top, dl)
            for procs in (1, 2):
                units_big.PAR_MIN = 1000
                b = units_big.conjugate_logs(p, R, ell, s, n, z, top, dl, procs)
                if list(map(int, b)) != a:
                    bad += 1; print("MISMATCH (b) dv", p, ell, n, procs)
            w1 = units3.layer_ok_gcd(p, R, ell, s, n, z, top, dl)
            w2 = units_big.layer_ok_big(p, R, ell, s, n, z, top, dl, F, 2)
            nb += 1
            if w1 != w2:
                bad += 1; print("MISMATCH (b) decision", p, ell, n, w1, w2)
print(f"(b) layers compared with units3: {nb}, mismatches so far {bad}", flush=True)
print("OK" if not bad else "FAILED")
sys.exit(1 if bad else 0)
