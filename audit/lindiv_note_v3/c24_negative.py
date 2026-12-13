#!/usr/bin/env python3
"""Negative control for c24_recheck.py: the methods must be able to report a failure.

(1) The two lines of the (2,2) files with a second prime R2 for one layer n: with the main R (and the
    zeta rule), the gcd condition should fail for that layer (that is why R2 was needed).
(2) Fields whose class number is divisible by ell would make the gcd fail for every R; such
    layers are not available among k_{5^n}, so instead we take a random element in place of eta_n
    raised to the ell-th power: then every u_j = 1 and both methods must report failure.
"""
import sys
sys.path.insert(0, "audit/lindiv_note_v3")
from gmpy2 import mpz, powmod
import c24_recheck as C

lines = {95274449: "95274449 2 2 28 191659489497542381286621093751 11:298136983662843704223632812501",
         211584449: "211584449 2 2 29 709392145648598670959472656251 26:2285819135978817939758300781251"}
for ell, ln in lines.items():
    ell, s, f, top, R, exc = C.parse(ln)
    for n, R2 in exc.items():
        for name, Rr in (("main R", mpz(R)), ("second R", mpz(R2))):
            zt = C.zeta_top(Rr, top)
            zeta = powmod(zt, C.p ** (top - n - 1), Rr)
            r = min(n, s)
            u = C.units_u(Rr, ell, s, n, zeta)
            okS, k = C.method_S(Rr, ell, r, u)
            okD = C.method_D(Rr, ell, r, u, C.BSGS(Rr, ell))
            print(f"ell={ell} n={n} {name}: method S {okS}, method D {okD}")
# (2)
ell, s, f, top, R, exc = C.parse(lines[95274449])
Rr = mpz(R)
u = [mpz(1)] * 25
print("all u_j = 1: method S", C.method_S(Rr, ell, 2, u)[0], ", method D", C.method_D(Rr, ell, 2, u, C.BSGS(Rr, ell)))
