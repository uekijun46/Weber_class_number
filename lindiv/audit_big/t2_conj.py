#!/usr/bin/env python3
"""Audit: units_big.conjugate_logs / layer_ok_big (author, under test) against
  (i)   the list d_j that units3.layer_ok_gcd builds (captured by wrapping the nmod_poly it calls; its code is not copied),
  (ii)  for p = 7, the audit-side d_j of an earlier audit (audit_cert_p7/c_units7.d_fast: other product formula, other BSGS),
  (iii) the decision of units3.layer_ok_gcd, and the audit-side decision e_eval.verdict / FLINT gcd.
Processes 1 and 2, PAR_MIN below and above the number of conjugates, n < s, n = s, n > s, n < 2s-1, n >= 2s-1.
usage: t2_conj.py quick | big
"""
import sys, time, os
sys.path.insert(0, ".."); sys.path.insert(0, "../audit_cert_p7")
from gmpy2 import mpz, powmod, is_prime
import flint
import units3, units_big                 # under test
import c_units7 as U                      # earlier audit
import e_eval

bad = 0
captured = []
_real = flint.nmod_poly


def spy(c, ell):
    captured.append(list(c))
    return _real(c, ell)


def d_units3(p, R, ell, s, n, z, top, dl):
    """(decision of units3.layer_ok_gcd, the list dv it passed to nmod_poly)"""
    captured.clear()
    units3.nmod_poly = spy
    try:
        ok = units3.layer_ok_gcd(p, R, ell, s, n, z, top, dl)
    finally:
        units3.nmod_poly = _real
    D = p ** min(n, s)
    dv = captured[0]
    if len(dv) != D:
        raise RuntimeError("capture")
    return ok, [int(x) for x in dv]


def sf(p, ell):
    f = 1
    while pow(ell, f, p) != 1:
        f += 1
    v = ell ** f - 1; s = 0
    while v % p == 0:
        v //= p; s += 1
    return s, f


def primes_R(p, ell, top, count):
    step = 2 * ell * p ** top; k = 0; out = []
    while len(out) < count:
        k += 1
        R = mpz(1 + k * step)
        if is_prime(R):
            out.append(R)
    return out


def zrule(p, R, top):
    x = 2
    while True:
        z = powmod(x, (R - 1) // p ** top, R)
        if powmod(z, p ** (top - 1), R) != 1:
            return z
        x += 1


def compare(p, ell, top, nR, layers, settings, maxD):
    global bad
    s, f = sf(p, ell)
    nlay = ncmp = nrej = 0
    G = e_eval.field(p, ell)
    F = units_big.Field(p, ell)
    for R in primes_R(p, ell, top, nR):
        z = zrule(p, R, top)
        dl = units3.Dlog2(R, ell, 10 ** 5)
        dla = U.DL(R, ell, 10 ** 5) if p == 7 else None
        for n in layers:
            r = min(n, s); D = p ** r
            if n >= top or D > maxD:
                continue
            ok3, a = d_units3(p, R, ell, s, n, z, top, dl)
            nlay += 1; nrej += (not ok3)
            if p == 7:
                zeta = powmod(z, p ** (top - n - 1), R)
                c = U.d_fast(R, ell, n, r, zeta, dla)
                ncmp += 1
                if c != a:
                    bad += 1; print("MISMATCH units3 vs earlier audit d_j", p, ell, n, int(R))
            for procs, parmin in settings:
                units_big.PAR_MIN = parmin
                b = units_big.conjugate_logs(p, R, ell, s, n, z, top, dl, procs)
                ncmp += 1
                if b.dtype.kind != "i" or b.shape != (D,) or [int(x) for x in b] != a:
                    bad += 1; print("MISMATCH conjugate_logs", p, ell, n, int(R), procs, parmin)
                ok = units_big.layer_ok_big(p, R, ell, s, n, z, top, dl, F, procs)
                if ok != ok3:
                    bad += 1; print("MISMATCH decision", p, ell, n, int(R), procs, parmin, ok, ok3)
            mine = G.verdict(a, r)[0]
            if mine != ok3:
                bad += 1; print("MISMATCH audit decision vs units3", p, ell, n, int(R), mine, ok3)
    units_big.PAR_MIN = 300000
    return s, f, nlay, ncmp, nrej


mode = sys.argv[1]
t0 = time.time()
tot = cmp_ = rej = 0
if mode == "quick":
    # small ell: failures of the gcd condition occur; several R.  Then ell of the range of the certificates.
    jobs = []
    for p, ell in ((7, 19), (7, 1373), (7, 6173), (7, 1733), (7, 4801), (7, 5849), (7, 32261), (5, 251), (5, 499), (5, 193), (5, 443), (5, 1249), (5, 14557)):
        if is_prime(ell) and ell != p:
            s, f = sf(p, ell)
            if s >= 3:
                jobs.append((p, ell, 2 * s + 3, 6 if ell < 5000 else 2, range(1, 2 * s + 3), [(1, 300000), (2, 300000), (2, 50), (2, 6000)], 20000))
    for p, ell, top, nR, layers, settings, maxD in jobs:
        s, f, a, b, c = compare(p, ell, top, nR, layers, settings, maxD)
        tot += a; cmp_ += b; rej += c
        print(f"  p={p} ell={ell} s={s} f={f} top={top}: layers {a}, comparisons of d_j {b}, layers failing the gcd condition {c}, {time.time()-t0:.0f} s", flush=True)
else:
    # primes of the certificates with s = 5, 6 (7^5 = 16807 < BIG_D <= 7^6 = 117649 < PAR_MIN <= 7^7) and one layer with 7^7 conjugates
    jobs = [(7, int(sys.argv[2]), int(sys.argv[3]), 1, [int(x) for x in sys.argv[4].split(",")], [(1, 300000), (2, 300000), (2, 10000)], 10 ** 7)]
    for p, ell, top, nR, layers, settings, maxD in jobs:
        s, f, a, b, c = compare(p, ell, top, nR, layers, settings, maxD)
        tot += a; cmp_ += b; rej += c
        print(f"  p={p} ell={ell} s={s} f={f} top={top}: layers {a}, comparisons of d_j {b}, layers failing the gcd condition {c}, {time.time()-t0:.0f} s", flush=True)
print(f"mode {mode}: layers {tot}, comparisons of the lists d_j {cmp_}, layers failing the gcd condition (all implementations agree) {rej}, MISMATCHES {bad}, time {time.time()-t0:.0f} s")
sys.exit(1 if bad else 0)
