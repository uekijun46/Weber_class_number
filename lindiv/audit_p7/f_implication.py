#!/usr/bin/env python3
"""(d, second half) "per-factor test passes for all factors  =>  gcd condition", numerically, on p = 7 lines.

For the lines of a certificate file with ell < LIM, every layer n < n1: with the R of the certificate and with
EXTRA further primes R = 1 mod 2*ell*7^n1 (not in the certificate), compute
   factor = per-factor test (k = 0),  gcd = Lemma U literally (discrete logs + FLINT),  shift = shift form.
Reports the 2x2 table (factor, gcd), whether shift == gcd always, and the certificate layers failing.
usage: f_implication.py file LIM EXTRA
"""
import sys
from gmpy2 import mpz, powmod, is_prime
from common import params, n1_p7, pocklington
import cert

p = 7
fn, LIM, EXTRA = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
tab = {(a, b): 0 for a in (0, 1) for b in (0, 1)}
tab_cert = {(a, b): 0 for a in (0, 1) for b in (0, 1)}
shift_ne = 0; worst = 0; lines = 0; layers = 0
for ln in open(fn):
    ell, s, f, top, R, exc = cert.parse(ln)
    if ell >= LIM:
        continue
    lines += 1
    Rs = sorted(set([R] + list(exc.values())))
    extra = []
    k = (max(Rs) - 1) // (2 * ell * p ** top)
    while len(extra) < EXTRA:
        k += 1
        c = 1 + k * 2 * ell * p ** top
        if is_prime(c) and pocklington(c, [2, ell, p]):
            extra.append(c)
    for Rr in Rs + extra:
        z = cert.zeta_base(p, Rr, top)
        dl = cert.Dlog(Rr, ell)
        for n in range(1, top):
            in_cert = exc.get(n, R) == Rr
            zeta = powmod(z, p ** (top - n - 1), Rr)
            w = cert.eta_w(p, Rr, ell, s, n, zeta)
            pf = cert.test_factor(p, Rr, ell, s, n, w)
            g, d = cert.test_gcd(p, Rr, ell, s, n, w, dl)
            sh, kk = cert.test_shift(p, Rr, ell, s, n, w)
            if sh != g:
                shift_ne += 1
            if sh:
                worst = max(worst, kk)
            tab[(int(pf), int(g))] += 1
            if in_cert:
                tab_cert[(int(pf), int(g))] += 1
                layers += 1
print(f"file={fn} ell<{LIM}: lines={lines} certificate layers={layers}")
print(" all (R, layer) pairs tried   (factor,gcd) counts:", tab)
print(" certificate (R, layer) pairs (factor,gcd) counts:", tab_cert)
print(f" shift != gcd: {shift_ne};  largest shift k needed: {worst}")
print(" factor passes but gcd fails (must be 0):", tab[(1, 0)])
