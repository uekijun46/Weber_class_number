#!/usr/bin/env python3
"""Audit (p = 7): tests of c_units7.py against other ways of deciding the same condition.

part 1 (small ell, many primes R, where failures of the gcd condition are frequent):  for each (ell, R, n) the
   verdicts of
     A  c_units7: fast w_j, residue form
     B  c_units7: fast d_j (BSGS), gcd by FLINT
     C  c_units7: w_j from the displayed product (w_plain), full table of omega, Euclid in plain Python
     D  audit_p7/cert.py (earlier auditor): eta_w + test_gcd
     E  audit_p7/cert.py: test_shift
   must agree.  Also the lists w_j (fast = plain = cert.eta_w) are compared.
part 2 (synthetic): w_j = omega^(d_j) with sum d_j X^j a random multiple of one factor P_i (must fail) or random
   (compared with the FLINT gcd).
part 3 (lines of the certificates with an exceptional layer n:R'): the layer n with the FIRST prime R (rejected by
   the generator).  For s >= 3 the generator used the gcd condition, so the gcd condition must FAIL here; for
   s <= 2 it used the sufficient condition of Lemma U' (k = 0), so the verdicts A, B, D, E are only compared and
   cert.test_factor (k = 0) must be False.     usage: c_selftest7.py 1|2|3 [file with the exceptional lines] [smax]
part 4: see part4().   usage: c_selftest7.py 4 file smin
"""
import sys, random, time
sys.path.insert(0, "../audit_p7")
from gmpy2 import mpz, powmod, is_prime
from flint import nmod_poly
import c_units7 as U
import cert

P = 7


def sf(ell):
    f = 1
    while pow(ell, f, P) != 1:
        f += 1
    v = ell ** f - 1; s = 0
    while v % P == 0:
        v //= P; s += 1
    return s, f


def part1():
    rng = random.Random(7771)
    tot = 0; npass = 0; nfail = 0; dis = 0; wdis = 0; cells = {}
    for ell in (3, 5, 11, 13, 29, 43, 71, 19, 31, 67, 97, 197, 1373, 2, 0):
        if ell in (0, 2):
            continue
        s, f = sf(ell)
        nc = min(max(2 * s, 3), 5)
        F = 2 * ell * P ** nc
        Rs = []; k = 1
        while len(Rs) < (12 if s >= 3 else 40):
            if is_prime(F * k + 1, 30):
                Rs.append(F * k + 1)
            k += 1
        for Rr in Rs:
            R = mpz(Rr)
            z = U.zeta_rule(R, nc)
            if z != cert.zeta_base(P, Rr, nc):
                dis += 1
            dlb = U.DL(R, ell, 100)
            dlt = U.DL(R, ell, 0, full=True)
            dlc = cert.Dlog(Rr, ell)
            for n in range(1, nc):
                zeta = powmod(z, P ** (nc - n - 1), R)
                r = min(n, s)
                wf = U.w_fast(R, ell, n, r, zeta)
                wp = U.w_plain(R, ell, n, r, zeta)
                wc = cert.eta_w(P, Rr, ell, s, n, zeta)
                if not (wf == wp == wc):
                    wdis += 1
                A = U.test_resid(R, ell, r, wf)[0]
                d = U.d_fast(R, ell, n, r, zeta, dlb)
                Dp = nmod_poly(d, ell)
                B = (not Dp.is_zero()) and Dp.gcd(U.phi_poly(ell, r)).degree() == 0
                dt = [dlt.log(x) for x in wp]
                if [pow(int(dlt.om), int(x), Rr) for x in dt] != [int(x) for x in wp]:
                    wdis += 1
                C = U.gcd_plain(dt, U.phi_coeffs(r), ell) == 0
                Dv = cert.test_gcd(P, Rr, ell, s, n, wc, dlc)[0]
                E = cert.test_shift(P, Rr, ell, s, n, wc)[0]
                tot += 1
                if len({A, B, C, Dv, E}) != 1:
                    dis += 1
                    print("DISAGREE", ell, Rr, n, A, B, C, Dv, E)
                npass += A; nfail += (not A)
                c = cells.setdefault((ell, s, f), [0, 0]); c[0 if A else 1] += 1
    print(f"part 1: {tot} cases (ell, R, n), pass {npass}, fail {nfail}, disagreements of the five verdicts {dis}, "
          f"disagreements of the lists w_j {wdis}")
    print("  (ell, s, f): [pass, fail]", sorted(cells.items()))


def part2():
    rng = random.Random(4242)
    tot = 0; bad = 0; planted = 0; pl_detect = 0; nfail = 0
    for ell, r in ((29, 1), (43, 1), (13, 1), (197, 2), (97, 2), (19, 2), (1000003, 1), (1000121, 2), (1373, 3)):
        F = 2 * ell * P ** 3
        k = 1
        while not is_prime(F * k + 1, 30):
            k += 1
        R = mpz(F * k + 1)
        dl = U.DL(R, ell, 100)
        om = dl.om
        phi = U.phi_poly(ell, r)
        c, fs = phi.factor()
        D = P ** r
        for it in range(60 if r < 3 else 10):
            kind = it % 3
            if kind == 0:
                d = [rng.randrange(ell) for _ in range(D)]
            elif kind == 1:                      # multiple of one factor, modulo X^D - 1
                Pi = fs[rng.randrange(len(fs))][0]
                q = nmod_poly([rng.randrange(ell) for _ in range(D - Pi.degree())], ell)
                pr = Pi * q
                d = [int(pr[j]) for j in range(D)]
                planted += 1
            else:                                # multiple of a factor plus a multiple of X^(D/7) - 1 ... still divisible? no:
                # a multiple of Phi itself plus something coprime: Phi * a + b with b random of low degree
                a = nmod_poly([rng.randrange(ell) for _ in range(D // P)], ell)
                pr = phi * a
                d = [(int(pr[j]) + (rng.randrange(ell) if j < 2 else 0)) % ell for j in range(D)]
            w = [powmod(om, x, R) for x in d]
            A = U.test_resid(R, ell, r, w)[0]
            Dp = nmod_poly(d, ell)
            B = (not Dp.is_zero()) and Dp.gcd(phi).degree() == 0
            C = U.gcd_plain(list(d), U.phi_coeffs(r), ell) == 0
            dd = [dl.log(x) for x in w]
            tot += 1
            if dd != d or len({A, B, C}) != 1:
                bad += 1
            if kind == 1:
                pl_detect += (not A)
            nfail += (not A)
    print(f"part 2: {tot} synthetic vectors, disagreements {bad}, planted common factor {planted}, of them rejected {pl_detect}, rejected in all {nfail}")


def part3(fn, smax):
    t0 = time.time()
    for ln in open(fn):
        ell, s, f, nold, nc, R, exc = U.parse(ln)
        if s > smax:
            continue
        Rm = mpz(R)
        z = U.zeta_rule(Rm, nc)
        ns = sorted(exc)
        dl = U.DL(Rm, ell, sum(P ** min(n, s) for n in ns))
        for n in ns:
            zeta = powmod(z, P ** (nc - n - 1), Rm)
            r = min(n, s)
            d = U.d_fast(Rm, ell, n, r, zeta, dl)
            Dp = nmod_poly(d, ell)
            g = Dp.gcd(U.phi_poly(ell, r))
            B = (not Dp.is_zero()) and g.degree() == 0
            out = f"ell={ell} s={s} f={f} n={n} first R: gcd condition (c_units7, BSGS) {B} (degree of the gcd {g.degree()})"
            if s <= 4:
                w = U.w_fast(Rm, ell, n, r, zeta)
                wc = cert.eta_w(P, R, ell, s, n, zeta)
                A = U.test_resid(Rm, ell, r, w)[0] if s <= 2 else None
                E = cert.test_shift(P, R, ell, s, n, wc)[0] if s <= 2 else None
                k0 = cert.test_factor(P, R, ell, s, n, wc) if s <= 2 else None
                dlc = cert.Dlog(R, ell, expected=P ** r)
                Dv = cert.test_gcd(P, R, ell, s, n, wc, dlc)[0]
                out += f"; residue form {A}; cert.py: gcd {Dv}, shift {E}, k=0 form {k0}; w lists equal {w == wc}"
            # the same layer with the prime R' of the certificate
            R2 = mpz(exc[n])
            z2 = U.zeta_rule(R2, nc)
            dl2 = U.DL(R2, ell, P ** r)
            d2 = U.d_fast(R2, ell, n, r, powmod(z2, P ** (nc - n - 1), R2), dl2)
            D2 = nmod_poly(d2, ell)
            out += f"; with R': gcd condition {(not D2.is_zero()) and D2.gcd(U.phi_poly(ell, r)).degree() == 0}"
            print(out, f"[{time.time()-t0:.0f} s]", flush=True)


def part4(fn, smin):
    """exceptional layers of the lines with s >= smin, FIRST prime R: decision by evaluation at the roots (c_fft7);
    the generator rejected these layers with the gcd condition, so a zero must be found"""
    import c_fft7
    t0 = time.time()
    for ln in open(fn):
        ell, s, f, nold, nc, R, exc = U.parse(ln)
        if s < smin:
            continue
        for Rr, label in ((R, "first R"), (None, "R'")):
            for n in sorted(exc):
                Rm = mpz(Rr if Rr else exc[n])
                z = U.zeta_rule(Rm, nc)
                dl = U.DL(Rm, ell, P ** min(n, s))
                r = min(n, s)
                d = U.d_fast(Rm, ell, n, r, powmod(z, P ** (nc - n - 1), Rm), dl)
                F = c_fft7.get(ell, r)
                ok, zeros, A, V = F.verdict(d)
                sp = F.spot(d, A, V, [0, len(A) // 3, len(A) - 1])
                print(f"ell={ell} s={s} f={f} n={n} {label}: evaluation at the roots: condition {ok}, roots of Phi_7^{r} with D = 0: {zeros}, "
                      f"spot check {sp} [{time.time()-t0:.0f} s]", flush=True)


if __name__ == "__main__":
    if sys.argv[1] == "1":
        part1()
    elif sys.argv[1] == "2":
        part2()
    elif sys.argv[1] == "3":
        part3(sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 99)
    else:
        part4(sys.argv[2], int(sys.argv[3]))
