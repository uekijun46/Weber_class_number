#!/usr/bin/env python3
"""Self-tests of mylib.py (the auditor's implementation).  usage: selftest.py [certificate-file]"""
import sys, random, time
import numpy as np
from gmpy2 import mpz, powmod
from flint import nmod_poly
import mylib as L

bad = 0
def report(name, ok, extra=""):
    global bad
    bad += (not ok)
    print(f"{'ok  ' if ok else 'BAD '} {name} {extra}", flush=True)

# 1. sieve against trial division
pr = L.primes_in(10 ** 7, 10 ** 7 + 20000)
ref = [q for q in range(10 ** 7, 10 ** 7 + 20000) if L.is_prime_small(q)]
report("sieve [10^7, 10^7+20000) = trial division", list(map(int, pr)) == ref, f"({len(ref)} primes)")
pr = L.primes_in(99_990_000, 10 ** 8)
ref = [q for q in range(99_990_000, 10 ** 8) if L.is_prime_small(q)]
report("sieve [99990000, 10^8) = trial division", list(map(int, pr)) == ref, f"({len(ref)} primes)")
report("pi(10^5) = 9592", len(L.primes_in(0, 10 ** 5)) == 9592)

# 2. rows of Proposition C: stepping form against the brute-force form (all i in [0, ell))
rng = random.Random(1)
cnt = 0; ok = True
for ell in (101, 251, 1009, 10007, 65537, 15101, 4999, 31249):
    s = L.s_f(ell)[0]
    for n in range(2 * s, 2 * s + 4):
        u = n + 1 - 2 * s; pu = 5 ** u
        kd, pN = L.kinds(ell, n, s)
        for eta, b0, o in kd:
            for _ in range(6):
                rho = rng.randrange(pu)
                cnt += 1
                if L.row_terms(eta, o, rho, ell, pu, pN) != L.row_terms_brute(eta, o, rho, ell, pu, pN):
                    ok = False
report("row_terms = brute force", ok, f"({cnt} rows)")

# 3. W_1 against the definition, V_1 = 2 W_1 (remark C1), Lemma D
cnt = 0; ok = True
for ell in (3, 7, 11, 13, 19, 31, 43, 101, 251, 443, 1249):
    s, f = L.s_f(ell)
    ps = 5 ** s
    if ell * ps > 3 * 10 ** 5:
        continue
    Hs = L.harmonic_table(ell)
    for y in sorted({0, 1, 2, ell // 2, (ell + 1) // 2, ell - 1}):
        for h in (0, 1):
            for e in (1, -1):
                cnt += 1
                if L.W1(Hs, ell, s, y, h, e).tolist() != L.W1_def(ell, s, y, h, e % ps):
                    ok = False; print("  W1", ell, y, h, e)
            cnt += 1
            if L.V1(Hs, ell, s, y, h).tolist() != [2 * x % ell for x in L.W1_def(ell, s, y, h, 1)]:
                ok = False; print("  V1", ell, y, h)
report("W_1 = definition, V_1 = 2 W_1", ok, f"({cnt} comparisons)")
res = {ell: L.thm1prime(ell, L.s_f(ell)[0]) for ell in (3, 7, 11, 13, 19, 101, 443, 1249, 5 ** 6 * 2 - 1 if L.is_prime_small(5 ** 6 * 2 - 1) else 31249)}
print("   Theorem 1' on small primes:", res)

# 4. unit condition: the component form against the literal form (discrete logs + gcd), synthetic negatives
def synth(ell, R, r, coeffs):
    om = None; x = 2
    while True:
        om = powmod(x, (R - 1) // ell, R)
        if om != 1:
            break
        x += 1
    return [powmod(om, int(c), R) for c in coeffs]

ok = True; cnt = 0
for ell, R0 in ((10000019, None), (10000379, None), (10000439, None), (99999989, None), (10007, None), (10000121, None)):
    s, f = L.s_f(ell)
    k = 1
    while not L.pocklington(2 * ell * 5 ** 8 * k + 1, ell, 8):
        k += 1
    R = 2 * ell * 5 ** 8 * k + 1
    for r in range(1, s + 1):
        pr_ = 5 ** r
        phi = L.phi_poly(ell, r)
        tabs = L.phi_factors(ell, r, f)
        c, facs = phi.factor()
        dl = L.Dlog(R, ell, 500)
        for trial in range(12):
            if trial % 3 == 0:        # multiple of one factor
                Pi = facs[rng.randrange(len(facs))][0]
                D = Pi * nmod_poly([rng.randrange(ell) for _ in range(pr_ - f)], ell)
            elif trial % 3 == 1:      # constant vector
                D = nmod_poly([7] * pr_, ell)
            else:                     # random
                D = nmod_poly([rng.randrange(ell) for _ in range(pr_)], ell)
            co = [int(D[j]) for j in range(pr_)]
            w = synth(ell, R, r, co)
            want = (D.gcd(phi).degree() == 0) and not D.is_zero()
            a = L.unit_test_components(R, ell, s, f, r, w) if r <= s else None
            b = L.unit_test_literal(R, ell, s, r, w, dl)
            cnt += 1
            if a != want or b != want or (trial % 3 != 2 and want):
                ok = False; print("  unit", ell, r, trial, a, b, want)
report("unit condition: component form = literal form = direct gcd on synthetic data (2/3 of them failing)", ok, f"({cnt} cases)")

# 5. on real certificate lines (if a file is given): both forms on every layer of some lines
if len(sys.argv) > 1:
    lines = [ln.split() for ln in open(sys.argv[1])]
    rng.shuffle(lines)
    nl = 0; nlay = 0; ok = True; t0 = time.time()
    for t in lines:
        ell, s, f, nold, nc = (int(x) for x in t[:5]); R = int(t[5])
        if s > 3:
            continue
        nl += 1
        z = L.zeta_base(R, nc)
        dl = L.Dlog(R, ell, sum(5 ** min(n, s) for n in range(1, nc)))
        exc = dict((int(a), int(b)) for a, b in (w.split(":") for w in t[6:t.index("|")]))
        for n in range(1, nc):
            if n in exc:
                continue
            w = L.unit_values(R, ell, s, n, powmod(z, 5 ** (nc - n - 1), R))
            a = L.unit_test_components(R, ell, s, f, n, w)
            b = L.unit_test_literal(R, ell, s, n, w, dl)
            nlay += 1
            if not (a and b):
                ok = False; print("  line", ell, n, a, b)
        if nl >= 120:
            break
    report("real lines: component form and literal form both hold", ok, f"({nl} lines, {nlay} layers, {time.time()-t0:.1f} s)")
print("SELFTEST", "PASSED" if bad == 0 else f"FAILED ({bad})")
