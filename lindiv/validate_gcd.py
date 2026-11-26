# Validation of the gcd form of the unit criterion on fields of prime conductor m, degree d,
# with known class number: gcd(sum_j d_j X^j, (X^d-1)/(X-1)) over F_ell must be nontrivial
# for every R when ell | h, and is expected to be 1 for a suitable R when ell does not divide h.
from gmpy2 import mpz, powmod, is_prime, invert
from flint import nmod_poly
from units2 import Dlog

def primroot(m):
    fac = []; x = m - 1; q = 2
    while q * q <= x:
        if x % q == 0:
            fac.append(q)
            while x % q == 0: x //= q
        q += 1
    if x > 1: fac.append(x)
    g = 2
    while any(pow(g, (m - 1) // q, m) == 1 for q in fac): g += 1
    return g

def test(m, d, ell, nR=12):
    g = primroot(m)
    Delta = [pow(g, d * k, m) for k in range((m - 1) // d)]
    Q = nmod_poly([ell - 1] + [0] * (d - 1) + [1], ell) // nmod_poly([ell - 1, 1], ell)
    degs = []
    k = 0
    while len(degs) < nR:
        k += 1
        R = mpz(1 + 2 * k * ell * m)
        if not is_prime(R): continue
        x = 2
        while True:
            z = powmod(x, (R - 1) // m, R)
            if z != 1: break
            x += 1
        dl = Dlog(R, ell, 10 ** 9)
        dv = []
        for j in range(d):
            t = pow(g, j, m); num = mpz(1); den = mpz(1)
            for dlt in Delta:
                e = dlt * t % m
                num = num * (1 - powmod(z, e * g % m, R)) % R
                den = den * (1 - powmod(z, e, R)) % R
            dv.append(dl.log(powmod(num * invert(den, R) % R, (R - 1) // ell, R)))
        degs.append(nmod_poly(dv, ell).gcd(Q).degree())
    return degs

for m, d, ell, note in [(229, 2, 3, "h=3"), (257, 2, 3, "h=3"), (401, 2, 5, "h=5"), (313, 3, 7, "h=7"),
                        (877, 3, 7, "h=7"), (5, 2, 3, "h=1"), (163, 3, 7, "h=4"), (11, 5, 11, "h=1"),
                        (31, 5, 11, "h=1"), (191, 5, 11, "h=11")]:
    print(m, d, ell, note, "gcd degrees over 12 primes R:", test(m, d, ell))
