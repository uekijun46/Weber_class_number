#!/usr/bin/env python3
"""Audit: checks of the verifier used for the lines (audit_cert_p7/c_units7.py, earlier audit) on data of this range.
 1. negative control: the line with an exceptional layer (ell = 37529689, n = 11).  With the FIRST prime R of the
    form 1 mod 2 ell 7^nc (the one the generator rejected for this layer) the gcd condition must FAIL, in c_units7
    (BSGS + FLINT gcd), in the residue form, and in e_eval (values at the roots); with R' of the line it must hold.
 2. a random sample of lines with s <= 2: residue form (used for these lines) against BSGS + FLINT gcd and e_eval.
usage: v_checks.py FILE nsample"""
import sys, random
sys.path.insert(0, "../audit_cert_p7")
from gmpy2 import mpz, powmod, is_prime
from flint import nmod_poly
import c_units7 as U
import e_eval
P = 7
lines = open(sys.argv[1]).readlines()
bad = 0
# 1
for ln in lines:
    ell, s, f, nold, nc, R, exc = U.parse(ln)
    if not exc:
        continue
    k = 0
    while True:
        k += 1
        R0 = 1 + k * 2 * ell * P ** nc
        if is_prime(R0):
            break
    print(f"ell={ell} s={s} f={f} nc={nc}: first prime of the form is the R of the line: {R0 == R}; exceptional layers {sorted(exc)}")
    G = e_eval.field(P, ell)
    for n, Rp in sorted(exc.items()):
        for name, Rr in (("first R", R), ("R' of the line", Rp)):
            Rm = mpz(Rr); z = U.zeta_rule(Rm, nc); zeta = powmod(z, P ** (nc - n - 1), Rm); r = min(n, s)
            dl = U.DL(Rm, ell, P ** r)
            d = U.d_fast(Rm, ell, n, r, zeta, dl)
            g = nmod_poly(d, ell).gcd(U.phi_poly(ell, r)).degree()
            w = U.w_fast(Rm, ell, n, r, zeta)
            ok_res, _ = U.test_resid(Rm, ell, r, w)
            ok_ev, nz, cnt = G.verdict(d, r)
            print(f"  n={n} {name}: degree of the gcd {g}, residue form {ok_res}, values at the roots {ok_ev} (zeros {nz} of {cnt})")
            want = name != "first R"
            if (g == 0) != want or ok_res != want or ok_ev != want:
                bad += 1; print("  UNEXPECTED")
# 2
rng = random.Random(8128)
pool = [ln for ln in lines if int(ln.split()[1]) <= 2]
nl = nlay = 0
for ln in rng.sample(pool, int(sys.argv[2])):
    ell, s, f, nold, nc, R, exc = U.parse(ln)
    Rm = mpz(R); z = U.zeta_rule(Rm, nc)
    G = e_eval.field(P, ell)
    dl = U.DL(Rm, ell, sum(P ** min(n, s) for n in range(1, nc)))
    nl += 1
    for n in range(1, nc):
        r = min(n, s); zeta = powmod(z, P ** (nc - n - 1), Rm)
        w = U.w_fast(Rm, ell, n, r, zeta)
        if w != U.w_plain(Rm, ell, n, r, zeta):
            bad += 1; print("w_fast != w_plain", ell, n)
        a, _ = U.test_resid(Rm, ell, r, w)
        d = [dl.log(x) for x in w]
        b = nmod_poly(d, ell).gcd(U.phi_poly(ell, r)).degree() == 0
        c = G.verdict(d, r)[0]
        nlay += 1
        if not (a == b == c == True):
            bad += 1; print("DISAGREE", ell, n, a, b, c)
print(f"sample of lines with s <= 2: {nl} lines, {nlay} layers; residue form = FLINT gcd = values at the roots = True, and the product formula of c_units7 = the displayed product, in all of them: {bad == 0}")
print("PROBLEMS", bad)
