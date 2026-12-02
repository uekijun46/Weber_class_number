#!/usr/bin/env python3
"""Audit: units_big.Field and units_big.coprime_to_phi (the author's code, under test) against
  (i)  FLINT's polynomial gcd,
  (ii) the audit-side evaluation at the roots (e_eval.py: other field model, other recursion),
  (iii) exact integer arithmetic for the field operations (overflow of int64).
usage: t1_coprime.py small | edge | large      (prints counts; a line starting with MISMATCH is a finding)
"""
import sys, random, time
import numpy as np
from gmpy2 import is_prime, next_prime
from flint import nmod_poly
sys.path.insert(0, "..")
import units_big                      # under test
import e_eval                         # audit side

rng = random.Random(20261203)
bad = 0


def sf(p, ell):
    f = 1
    while pow(ell, f, p) != 1:
        f += 1
    v = ell ** f - 1; s = 0
    while v % p == 0:
        v //= p; s += 1
    return s, f


def primes_with(p, s, f, start, count, down=False, smin=False):
    """count primes ell != p with (s, f) (or s >= given s if smin), going up (or down) from start"""
    out = []; l = start
    while len(out) < count:
        l = l - 1 if down else l + 1
        if l < 3:
            raise RuntimeError("no prime")
        if l != p and l % 2 and is_prime(l):
            s1, f1 = sf(p, l)
            if f1 == f and (s1 == s or (smin and s1 >= s)):
                out.append(int(l))
    return out


def phi(p, r, ell):
    D = p ** r
    return nmod_poly([ell - 1] + [0] * (D - 1) + [1], ell) // nmod_poly([ell - 1] + [0] * (D // p - 1) + [1], ell)


def coeffs(pol, D):
    c = [int(x) for x in pol.coeffs()]
    if len(c) > D:
        raise RuntimeError("degree")
    return c + [0] * (D - len(c))


def rand_coprime(ell, deg, ph):
    while True:
        h = nmod_poly([rng.randrange(ell) for _ in range(deg)] + [1 + rng.randrange(ell - 1)], ell)
        if h.gcd(ph).degree() == 0:
            return h


def exact_field_checks(p, ell, F, G):
    """the author's Field: g is a monic factor of Phi_p of degree f that is irreducible; root(r) has exact order p^r;
    F.mul agrees with exact integer arithmetic on arrays with extreme and random entries"""
    global bad
    f = F.f; n = 0
    if f != G.f:
        bad += 1; print("MISMATCH f", p, ell)
    if f > 1:
        g = F.g
        gp = nmod_poly(g, ell)
        if len(g) != f + 1 or g[f] != 1 or (nmod_poly([1] * p, ell) % gp).degree() >= 0 and not (nmod_poly([1] * p, ell) % gp).is_zero():
            bad += 1; print("MISMATCH g does not divide Phi_p", p, ell)
        # irreducible: own Rabin test through the audit-side polynomial routines
        x = [0, 1] + [0] * (f - 2); pw = [x]
        for k in range(f):
            pw.append(G._polpow(pw[-1], ell, g))
        okr = pw[f] == x
        for q in (2, 3):
            if f % q == 0:
                y = pw[f // q][:]; y[1] = (y[1] - 1) % ell
                okr = okr and G._polgcd_deg(g[:], y) == 0
        if not okr:
            bad += 1; print("MISMATCH g reducible", p, ell)

    def ex_mul(a, b):                                   # exact product in F_ell[y]/(g), python integers
        if f == 1:
            return [a[0] * b[0] % ell]
        return G._polmulmod(list(a), list(b), F.g)

    def ex_pow(a, e):
        r = [1] + [0] * (f - 1)
        while e:
            if e & 1:
                r = ex_mul(r, a)
            a = ex_mul(a, a); e >>= 1
        return r
    one = [1] + [0] * (f - 1)
    s = G.s
    for r in range(1, s + 1):
        w = F.root(r)
        if ex_pow(w, p ** r) != one or ex_pow(w, p ** (r - 1)) == one:
            bad += 1; print("MISMATCH order of root", p, ell, r)
        n += 1
    try:
        F.root(s + 1)
        bad += 1; print("MISMATCH root(s+1) accepted", p, ell)
    except ValueError:
        pass
    # arrays: extreme entries and random entries
    m = 64
    ext = [ell - 1, ell - 2, 0, 1, (ell - 1) // 2, (ell + 1) // 2]
    A = np.array([[rng.choice(ext) if k < m // 2 else rng.randrange(ell) for k in range(m)] for _ in range(f)], dtype=np.int64)
    B = np.array([[rng.choice(ext) if k % 2 else rng.randrange(ell) for k in range(m)] for _ in range(f)], dtype=np.int64)
    A[:, 0] = ell - 1; B[:, 0] = ell - 1
    Cm = F.mul(A, B)
    for k in range(m):
        if [int(x) for x in Cm[:, k]] != ex_mul([int(x) for x in A[:, k]], [int(x) for x in B[:, k]]):
            bad += 1; print("MISMATCH Field.mul", p, ell, k); break
        if [int(x) for x in A[:, k]] != [int(x) for x in A[:, k]]:
            pass
    # scalar smul / spow against exact
    a = [rng.randrange(ell) for _ in range(f)]; b = [ell - 1] * f
    if F.smul(a, b) != ex_mul(a, b) or F.spow(a, 12345) != ex_pow(a, 12345):
        bad += 1; print("MISMATCH smul/spow", p, ell)
    return n


def cases(p, r, ell, G, fac, ph, maxfac):
    """(label, coefficient list, expected or None) -- expected None means: FLINT decides"""
    D = p ** r; f = G.f
    out = []
    for _ in range(3):
        out.append(("random", [rng.randrange(ell) for _ in range(D)], None))
    out.append(("zero", [0] * D, False))
    out.append(("one", [1] + [0] * (D - 1), True))
    out.append(("X^(D-1)", [0] * (D - 1) + [ell - 1], True))
    out.append(("all ell-1", [ell - 1] * D, False))
    out.append(("Phi", coeffs(ph, D), False))
    low = nmod_poly([ell - 1] + [0] * (D // p - 1) + [1], ell)              # X^(p^(r-1)) - 1: roots omega^e with p | e
    if D - 1 - D // p >= 0:
        h = rand_coprime(ell, D - 1 - D // p, ph)
        out.append(("only p|e roots", coeffs(low * h, D), True))
    sel = fac if len(fac) <= maxfac else [fac[i * len(fac) // maxfac] for i in range(maxfac)]
    for i, Pi in enumerate(sel):
        h = rand_coprime(ell, D - 1 - f, ph)
        out.append(("one class", coeffs(Pi * h, D), False))                 # vanishes on exactly one Frobenius class
        if i % 4 == 0:
            # with a single class (Phi irreducible) this is a non-zero constant, which is coprime to Phi
            out.append(("all but one class", coeffs((ph // Pi) * (1 + rng.randrange(ell - 1)), D), len(fac) == 1))
        if i % 4 == 1:
            out.append(("two classes", coeffs(Pi * rng.choice(fac) * nmod_poly([rng.randrange(ell) for _ in range(max(1, D - 2 * f))], ell), D)
                        if D - 2 * f >= 1 else coeffs(Pi, D), False))
        if i % 4 == 2:
            out.append(("one class, max coefficients", coeffs(Pi * nmod_poly([ell - 1] * (D - f), ell), D), None))
    # the class of an e whose residue mod p is NOT the smallest of its coset (units_big evaluates the smallest ones)
    H = {pow(ell, i, p) for i in range(f)}
    for e0 in range(1, p):
        if any(e0 * h % p < e0 for h in H):
            e = e0 + p * rng.randrange(D // p)
            mp = nmod_poly(G.minpoly(r, e), ell)
            h = rand_coprime(ell, D - 1 - f, ph)
            out.append(("class of a non-representative e", coeffs(mp * h, D), False))
    return out


def run(p, ell, rs, maxfac, use_flint=True, direct_max=400):
    global bad
    G = e_eval.GF(p, ell)
    F = units_big.Field(p, ell)
    nfield = exact_field_checks(p, ell, F, G)
    n = 0; nrej = 0
    for r in rs:
        D = p ** r
        ph = phi(p, r, ell)
        fac = [q for q, _ in ph.factor()[1]]
        if len(fac) * G.f != (p - 1) * D // p or any(q.degree() != G.f for q in fac):
            raise RuntimeError("factorisation")
        for label, dv, exp in cases(p, r, ell, G, fac, ph, maxfac):
            got = units_big.coprime_to_phi(dv, p, r, ell, F)
            mine, nz, nev = G.verdict(dv, r)
            want = None
            if use_flint:
                Dp = nmod_poly(dv, ell)
                gd = Dp.gcd(ph).degree() if not Dp.is_zero() else ph.degree()
                want = gd == 0
                if nz * G.f != gd:                      # number of roots of Phi where d vanishes = degree of the gcd
                    bad += 1; print("MISMATCH audit-side zero count vs gcd degree", p, ell, r, label, nz, gd)
            n += 1; nrej += (not got)
            if got != mine or (want is not None and got != want) or (exp is not None and got != exp):
                bad += 1; print("MISMATCH decision", p, ell, G.s, G.f, r, label, "units_big", got, "audit", mine, "flint", want, "expected", exp)
            if D <= direct_max and label in ("random", "one class", "class of a non-representative e"):
                # the definition, all e prime to p
                zero = sum(1 for e in range(D) if e % p and not any(G.direct(dv, r, e)))
                if (zero == 0) != got:
                    bad += 1; print("MISMATCH direct evaluation", p, ell, r, label)
    return n, nrej, nfield


mode = sys.argv[1]
t0 = time.time()
tot = rej = 0; fields = 0; nl = 0
if mode == "small":
    # every (s, f) with s <= 4 (p = 7) / s <= 4 (p = 5); every r <= s; up to 60 irreducible factors per (ell, r)
    for p, fs in ((7, (1, 2, 3, 6)), (5, (1, 2, 4))):
        for f in fs:
            for s in (1, 2, 3, 4):
                for ell in primes_with(p, s, f, 2, 2) + primes_with(p, s, f, 3 * 10 ** 7, 1):
                    a, b, c = run(p, ell, range(1, s + 1), 60 if s <= 3 else 12)
                    tot += a; rej += b; fields += c; nl += 1
        print(f"  p={p} done, {time.time()-t0:.0f} s", flush=True)
    # all irreducible factors for a few (ell, r)
    for p, s, f, r in ((7, 2, 1, 2), (7, 2, 6, 2), (7, 3, 1, 3), (7, 3, 3, 3), (7, 3, 2, 3), (7, 3, 6, 3), (5, 3, 1, 3), (5, 3, 4, 3), (5, 4, 2, 4)):
        ell = primes_with(p, s, f, 10 ** 7, 1)[0]
        a, b, c = run(p, ell, [r], 10 ** 9, direct_max=0)
        tot += a; rej += b; fields += c; nl += 1
elif mode == "edge":
    # ell close to 2^31; ell on both sides of the thresholds (f+1) ell^2 = 2^63 of units_big.Field.lazy
    from math import isqrt
    for p, fs in ((7, (1, 2, 3, 6)), (5, (1, 2, 4))):
        for f in fs:
            starts = [(1 << 31, True)]
            th = isqrt((1 << 63) // (f + 1))
            if f > 1:
                starts += [(th + 1, True), (th, False)]
            for start, down in starts:
                for s in (1, 2, 3):
                    for ell in primes_with(p, s, f, start, 2, down=down):
                        F = units_big.Field(p, ell)
                        if F.lazy != ((f + 1) * ell * ell < 1 << 63):
                            bad += 1; print("MISMATCH lazy flag")
                        a, b, c = run(p, ell, range(1, s + 1), 40)
                        tot += a; rej += b; fields += c; nl += 1
                        print(f"  p={p} f={f} s={s} ell={ell} lazy={F.lazy} (2^31 - ell = {(1 << 31) - ell})", flush=True)
    # the very largest primes below 2^31, whatever (s, f)
    l = 1 << 31
    for _ in range(6):
        l -= 1
        while not is_prime(l):
            l -= 1
        for p in (5, 7):
            s, f = sf(p, int(l))
            a, b, c = run(p, int(l), range(1, min(s, 3) + 1), 40)
            tot += a; rej += b; fields += c; nl += 1
            print(f"  p={p} ell={int(l)} s={s} f={f}", flush=True)
    # ell >= 2^31 must be refused
    nref = 0
    for l in (int(next_prime(1 << 31)), int(next_prime(1 << 32)), (1 << 31) + 11, int(next_prime((1 << 31) + 10 ** 6))):
        for p in (5, 7):
            for call in (lambda: units_big.Field(p, l), lambda: units_big.coprime_to_phi([1] * p, p, 1, l)):
                try:
                    call()
                    bad += 1; print("MISMATCH ell >= 2^31 accepted", p, l)
                except ValueError:
                    nref += 1
    print("ell >= 2^31 refused in", nref, "calls")
    # wrong length must be refused
    try:
        units_big.coprime_to_phi([1] * 48, 7, 2, 197)
        bad += 1; print("MISMATCH wrong length accepted")
    except ValueError:
        print("wrong length refused")
elif mode == "large":
    # r = s = 5, 6 (FLINT gcd as referee), r = s = 7 (audit-side evaluation as referee), primes of the certificates
    for p, ell, r, flint_ok in ((7, 10151887, 5, True), (7, 36003319, 5, True), (7, 99999989, 1, True)):
        pass
    todo = []
    for s, f in ((5, 1), (5, 2), (5, 3), (5, 6), (6, 3), (6, 6), (6, 1)):
        todo.append((7, primes_with(7, s, f, 10 ** 7 + rng.randrange(8 * 10 ** 7), 1)[0], s, True))
    todo.append((7, 10623377, 7, False)); todo.append((7, 99566021, 7, False)); todo.append((5, primes_with(5, 8, 2, 5 * 10 ** 7, 1, smin=True)[0], 8, False))
    for p, ell, r, use_flint in todo:
        G = e_eval.GF(p, ell); F = units_big.Field(p, ell)
        D = p ** r; ph = phi(p, r, ell)
        H = {pow(ell, i, p) for i in range(G.f)}
        lab = []
        lab.append(("random", [rng.randrange(ell) for _ in range(D)]))
        for e0 in range(1, p):
            e = e0 + p * rng.randrange(D // p)
            mp = nmod_poly(G.minpoly(r, e), ell)
            h = nmod_poly([rng.randrange(ell) for _ in range(D - G.f)], ell)
            lab.append((f"class of e={e} (e mod p = {e0}{'' if any(e0 * h % p < e0 for h in H) else ', smallest of its coset'})", coeffs(mp * h, D)))
            if not use_flint and e0 >= 3:
                break
        low = nmod_poly([ell - 1] + [0] * (D // p - 1) + [1], ell)
        lab.append(("only p|e roots (times X + 1)", coeffs(low * nmod_poly([1, 1], ell), D)))
        for label, dv in lab:
            t1 = time.time(); got = units_big.coprime_to_phi(dv, p, r, ell, F); t2 = time.time()
            mine, nz, nev = G.verdict(dv, r); t3 = time.time()
            want = None
            if use_flint:
                want = nmod_poly(dv, ell).gcd(ph).degree() == 0
            t4 = time.time()
            tot += 1; rej += (not got)
            if got != mine or (want is not None and want != got):
                bad += 1; print("MISMATCH decision", p, ell, r, label, got, mine, want)
            print(f"  p={p} ell={ell} f={G.f} r={r} {label}: units_big {got} ({t2-t1:.1f} s), audit {mine} (zeros {nz} of {nev}; {t3-t2:.1f} s), flint {want} ({t4-t3:.1f} s)", flush=True)
        nl += 1
print(f"mode {mode}: primes {nl}, polynomials {tot}, of them rejected by units_big {rej}, field checks (orders of roots) {fields}, MISMATCHES {bad}, time {time.time()-t0:.0f} s")
sys.exit(1 if bad else 0)
