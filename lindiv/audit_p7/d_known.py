#!/usr/bin/env python3
"""(d) The per-factor test (docstring of units3.py; implemented by the auditor) on fields of prime conductor.

K = the subfield of degree d of Q(zeta_q), q prime, (q-1)/d even.  sigma <-> g0 (a primitive root mod q),
Delta = the subgroup of index d of (Z/q)^*, eta = prod_{delta in Delta} (1 - zeta^(g0 delta))/(1 - zeta^delta).
[E : <-1, conjugates of eta>] = 2^(d-1) h(K).  For an odd prime ell not dividing d and a prime R = 1 mod 2*ell*q:
  per-factor test: for every irreducible factor P of (X^d-1)/(X-1) mod ell, with (X^d-1)/P = sum a_j X^j,
        ( prod_j (sigma^j eta)^(a_j) )^((R-1)/ell) != 1 in F_R.
  gcd test: gcd( sum_j d_j X^j, (X^d-1)/(X-1) ) = 1, d_j = log of (sigma^j eta)^((R-1)/ell).
If ell | h(K) (ell not dividing d) the per-factor test must fail for EVERY R, and so must the gcd test.
Class numbers below are taken from the literature (not recomputed here).
"""
from gmpy2 import mpz, powmod, invert, is_prime
from flint import nmod_poly
from common import pocklington, small_is_prime


def prim_root(q):
    fs = [r for r in range(2, q) if (q - 1) % r == 0 and small_is_prime(r)]
    for g in range(2, q):
        if all(pow(g, (q - 1) // r, q) != 1 for r in fs):
            return g


def run(q, d, ell, h, nR=30):
    g0 = prim_root(q)
    Delta = [pow(g0, d * i, q) for i in range((q - 1) // d)]
    big = nmod_poly([ell - 1] + [0] * (d - 1) + [1], ell)
    aug = big // nmod_poly([ell - 1, 1], ell)
    _, facs = aug.factor()
    cof = []
    for P, m in facs:
        co = [int(x) for x in (big // P).coeffs()]
        cof.append(co + [0] * (d - len(co)))
    npass = ngcd = 0
    both_bad = 0     # per-factor passes but gcd fails (must never happen)
    ident_bad = 0
    perfactor_pattern = [0] * len(cof)
    R = 1
    done = 0
    mod = 2 * ell * q
    while done < nR:
        R += mod
        if not is_prime(R):
            continue
        if not pocklington(R, [2, ell, q]) and not small_is_prime(R):
            continue
        done += 1
        Rm = mpz(R)
        x = 2
        while powmod(x, (Rm - 1) // q, Rm) == 1:
            x += 1
        zeta = powmod(x, (Rm - 1) // q, Rm)
        ex = (Rm - 1) // ell
        w = []
        for j in range(d):
            t = pow(g0, j, q)
            num = den = mpz(1)
            for dl in Delta:
                num = num * (1 - powmod(zeta, g0 * dl * t % q, Rm)) % Rm
                den = den * (1 - powmod(zeta, dl * t % q, Rm)) % Rm
            w.append(powmod(num * invert(den, Rm) % Rm, ex, Rm))
        # per-factor
        res = []
        for a in cof:
            v = mpz(1)
            for j in range(d):
                v = v * powmod(w[j], a[j], Rm) % Rm
            res.append(v != 1)
        for i, b in enumerate(res):
            perfactor_pattern[i] += b
        pf = all(res)
        # gcd with discrete logs (brute table, ell small)
        y = 2
        while powmod(y, ex, Rm) == 1:
            y += 1
        om = powmod(y, ex, Rm)
        tab = {}
        v = mpz(1)
        for i in range(ell):
            tab[int(v)] = i
            v = v * om % Rm
        dj = [tab[int(x)] for x in w]
        D = nmod_poly(dj, ell)
        gc = (not D.is_zero()) and D.gcd(aug).degree() == 0
        # identity: prod_j w_j^(a_j) = om^(sum a_j d_j)
        for a in cof:
            lhs = mpz(1)
            for j in range(d):
                lhs = lhs * powmod(w[j], a[j], Rm) % Rm
            if lhs != powmod(om, sum(a[j] * dj[j] for j in range(d)) % ell, Rm):
                ident_bad += 1
        npass += pf
        ngcd += gc
        if pf and not gc:
            both_bad += 1
    print(f"q={q} d={d} h={h} ell={ell} ({'ell | h' if h % ell == 0 else 'ell prime to h'}): primes R tried={nR} "
          f"per-factor passes={npass} gcd passes={ngcd} per-factor-pass-but-gcd-fail={both_bad} identity_bad={ident_bad} "
          f"passes per factor={perfactor_pattern}", flush=True)
    return npass, ngcd, both_bad


if __name__ == "__main__":
    print("--- ell divides h: expected 0 passes")
    bad = 0
    for (q, d, ell, h) in [(229, 2, 3, 3), (257, 2, 3, 3), (401, 2, 5, 5), (313, 3, 7, 7), (877, 3, 7, 7), (191, 5, 11, 11),
                           (163, 3, 2, 4)][:6]:
        a, b, c = run(q, d, ell, h)
        bad += (a != 0) + (b != 0) + c
    print("--- ell prime to h: expected some passes")
    for (q, d, ell, h) in [(229, 2, 5, 3), (229, 2, 7, 3), (313, 3, 5, 7), (313, 3, 13, 7), (877, 3, 3 + 2, 7), (877, 3, 19, 7),
                           (7, 3, 5, 1), (13, 3, 7, 1), (191, 5, 3, 11), (191, 5, 7, 11), (401, 2, 3, 5), (11, 5, 3, 1), (43, 7, 3, 1), (29, 7, 5, 1)]:
        a, b, c = run(q, d, ell, h)
        bad += (a == 0) + c
    print("UNEXPECTED:", bad)
