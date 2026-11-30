#!/usr/bin/env python3
"""Checker for the files written by cert_gen.py (README_cauchy.md, section 7).  Line format:

    ell s f nold nc R [n:R' ...] | d:rho0:K ...

Checks, for every line (nothing of cert_gen.py, cfg_find.py is used; params, old_bound, check_cfg are those of
cfg_check.py, the primality proof is written here):
  1. ell is an odd prime != p; s, f agree with the definitions; nold = n0(ell) (p = 5) or n1(ell) (p = 7);
     2s <= nc <= nold.  Numbers must be written in plain decimal form (no sign, no leading zero).
  2. after "|": exactly nold - nc configurations, and the configuration for n (n = nc, ..., nold - 1) satisfies
     conditions 1-4 of Proposition C (cfg_check.check_cfg, from the definition of the kinds).
  3. before "|": R and every R' are = 1 mod 2*ell*p^nc and proved prime (Pocklington, with the factored part
     2*ell*p^nc > sqrt(R)); the exceptional layers n are distinct and lie in [1, nc).
  4. p = 5 only (hypothesis of Theorem 1 of README.md): every prime with ell - 1 <= 5^s (5^s - 1) must occur, with
     the same s and f and with "ok", in a file given by --small (output of small_ell.py: Theorem 1').  For p = 7
     Theorem 3 of README_p7.md has no such hypothesis.
Also: every odd prime ell != p in [lo, hi) occurs exactly once and nothing else occurs.

NOT checked here: (a) the unit condition itself (Lemma U / U' for the layers n < nc; the rule for zeta and the
congruence of R are those of units3.py with nc in place of the bound).  A file with a wrong prime R of the right
form passes.  The unit condition has to be recomputed: --view FILE writes the lines as "ell s f nc R [n:R' ...]",
the input of the independent verifier audit_p7/h_verify.py (which in turn does not check 1-4 above);
--units K [--seed N] recomputes it for K random lines with the generator's own implementation (units3.py).
(b) the computation behind "ok" in the files of --small (it is recomputed by audit_cert/d_thm1p.py).

  --summary FILE   writes one line "p lo hi primes layers_old layers_units configurations exceptional max_nc
                   max_bits_R thm1prime PASS|FAIL" (read by cert_collect.py); thm1prime = number of primes of 4.
The files pass only if the last line printed is PASS; the exit status is then 0, otherwise 1.
usage: cert_check.py p lo hi file... [--small FILE]... [--units K] [--seed N] [--view FILE] [--summary FILE]
"""
import sys, gzip, random, re
from math import gcd
from sympy import isprime, primerange
from cfg_check import params, old_bound, check_cfg

DEC = re.compile(r"[1-9][0-9]*|0")


def num(x):
    if not DEC.fullmatch(x):
        raise ValueError("number")
    return int(x)


def prime_proof(R, ell, p, e):
    """Pocklington: R - 1 = F m, F = 2 * ell * p^e (ell, p distinct odd primes), m < F, and for each prime q | F
    an integer a with a^(R-1) = 1 mod R and gcd(a^((R-1)/q) - 1, R) = 1.  Then R is prime."""
    F = 2 * ell * p ** e
    if R <= 1 or (R - 1) % F or (R - 1) // F >= F:
        return False
    for q in (2, ell, p):
        for a in range(2, 200):
            if pow(a, R - 1, R) != 1:
                return False
            if gcd(pow(a, (R - 1) // q, R) - 1, R) == 1:
                break
        else:
            return False
    return True


def parse(ln):
    t = ln.split()
    k = t.index("|")
    if k < 6:
        raise ValueError("fields")
    ell, s, f, nold, nc, R = (num(x) for x in t[:6])
    exc = []
    for w in t[6:k]:
        a, b = w.split(":")
        exc.append((num(a), num(b)))
    cfgs = []
    for w in t[k + 1:]:
        c = tuple(num(x) for x in w.split(":"))
        if len(c) != 3:
            raise ValueError("configuration")
        cfgs.append(c)
    return ell, s, f, nold, nc, R, exc, cfgs


def read_small(files):
    """lines "ell s=S f=F ok pairs_used=N" of small_ell.py; returns {ell: (s, f)} for the lines with ok, and the
    number of lines that are neither such a line nor a comment"""
    ok = {}; other = 0
    for fn in files:
        for ln in open(fn):
            t = ln.split()
            if not t or t[0].startswith("#"):
                continue
            try:
                if len(t) == 5 and t[1].startswith("s=") and t[2].startswith("f=") and t[3] == "ok" and t[4].startswith("pairs_used="):
                    ok[num(t[0])] = (num(t[1][2:]), num(t[2][2:]))
                else:
                    other += 1
            except ValueError:
                other += 1
    return ok, other


def option(args, name):
    vals = []
    while name in args:
        i = args.index(name)
        if i + 1 >= len(args):
            raise SystemExit(f"{name} needs a value")
        vals.append(args[i + 1]); del args[i:i + 2]
    return vals


if __name__ == "__main__":
    args = sys.argv[1:]
    small = option(args, "--small")
    view = (option(args, "--view") or [None])[-1]
    summary = (option(args, "--summary") or [None])[-1]
    K = int((option(args, "--units") or ["0"])[-1])
    seed = int((option(args, "--seed") or ["20261130"])[-1])
    if len(args) < 4 or any(a.startswith("--") for a in args):
        raise SystemExit(__doc__)
    p, lo, hi = int(args[0]), int(args[1]), int(args[2])
    if p not in (5, 7):
        raise SystemExit("p must be 5 or 7")
    small_ok, small_other = read_small(small)
    seen = {}; bad = []
    if small_other:
        bad.append(("lines without ok in the files of --small", small_other))
    layers_old = layers_units = ncfg = nexc = 0; maxR = 0; maxnc = 0; nsmall = 0
    vf = open(view, "w") if view else None
    for fn in args[3:]:
        for ln in (gzip.open(fn, "rt") if fn.endswith(".gz") else open(fn)):
            if not ln.strip():
                continue
            try:
                ell, s, f, nold, nc, R, exc, cfgs = parse(ln)
            except Exception:
                bad.append(("unreadable line", ln.strip()[:60])); continue
            if ell in seen:
                bad.append(("duplicate", ell)); continue
            seen[ell] = (s, nc, R, dict(exc))
            if not isprime(ell) or ell in (2, p) or (s, f) != params(p, ell) or nold != old_bound(p, ell, s) or not 2 * s <= nc <= nold:
                bad.append(("parameters", ell)); continue
            if len(cfgs) != nold - nc:
                bad.append(("number of configurations", ell)); continue
            for n, (d, rho0, Kc) in zip(range(nc, nold), cfgs):
                r = check_cfg(p, ell, n, s, d, rho0, Kc)
                ncfg += 1
                if r:
                    bad.append((r, ell, n))
            if len({n for n, _ in exc}) != len(exc) or any(not 1 <= n < nc for n, _ in exc):
                bad.append(("exceptional layers", ell))
            for Rr in {R} | {b for _, b in exc}:
                if not prime_proof(Rr, ell, p, nc):
                    bad.append(("R", ell, Rr))
                maxR = max(maxR, Rr)
            if p == 5 and ell - 1 <= 5 ** s * (5 ** s - 1):
                nsmall += 1
                if small_ok.get(ell) != (s, f):
                    bad.append(("Theorem 1' not confirmed (--small)", ell))
            layers_old += nold - 1; layers_units += nc - 1; nexc += len(exc); maxnc = max(maxnc, nc)
            if vf:
                vf.write(" ".join([str(ell), str(s), str(f), str(nc), str(R)] + [f"{a}:{b}" for a, b in exc]) + "\n")
    if vf:
        vf.close()
    want = [q for q in primerange(max(lo, 3), hi) if q != p]
    ws = set(want)
    missing = [q for q in want if q not in seen]; extra = [q for q in seen if q not in ws]
    print(f"p={p}, [{lo},{hi}): primes expected {len(want)}, lines {len(seen)}, missing {len(missing)}, unexpected {len(extra)}, problems {len(bad)}")
    print(f"layers below the old bound {layers_old}; layers with a unit certificate (n < n_c) {layers_units}; configurations checked {ncfg}; "
          f"exceptional entries {nexc}; max n_c {maxnc}; max bits of R {maxR.bit_length()}; "
          f"primes that need Theorem 1' {nsmall}" + (" (all confirmed in the files of --small)" if nsmall and not any(b[0].startswith("Theorem 1'") for b in bad) else ""))
    print("the unit condition is not recomputed by this check" + (" (except for the random lines below)" if K else ""))
    if bad:
        print("problems:", bad[:10])
    if missing:
        print("first missing:", missing[:10])
    ok = not (missing or extra or bad)
    if K:
        from gmpy2 import mpz, powmod
        from units3 import layer_ok, layer_ok_gcd, cofactors, Dlog2
        rng = random.Random(seed)
        sample = rng.sample(sorted(seen), min(K, len(seen)))
        fails = 0; nl = 0
        for ell in sample:
            s, nc, R, exc = seen[ell]
            use_gcd = s >= 3
            cof = None if use_gcd else {r: cofactors(p, r, ell) for r in range(1, min(s, nc - 1) + 1)}
            for Rr in sorted({R} | set(exc.values())):
                Rm = mpz(Rr)
                ns = [n for n in range(1, nc) if exc.get(n, R) == Rr]
                if not ns:
                    continue
                x = 2
                while True:
                    z = powmod(x, (Rm - 1) // p ** nc, Rm)
                    if powmod(z, p ** (nc - 1), Rm) != 1:
                        break
                    x += 1
                dl = Dlog2(Rm, ell, sum(p ** min(n, s) for n in ns)) if use_gcd else None
                for n in ns:
                    nl += 1
                    if not (layer_ok_gcd(p, Rm, ell, s, n, z, nc, dl) if use_gcd else layer_ok(p, Rm, ell, s, n, z, nc, cof)):
                        fails += 1
        print(f"unit condition recomputed (generator's implementation) for {len(sample)} random lines, {nl} layers: failures {fails}")
        ok = ok and fails == 0
    if summary:
        with open(summary, "w") as g:
            g.write(f"{p} {lo} {hi} {len(seen)} {layers_old} {layers_units} {ncfg} {nexc} {maxnc} {maxR.bit_length()} {nsmall} {'PASS' if ok else 'FAIL'}\n")
    print("PASS" if ok else "FAIL")
    sys.exit(0 if ok else 1)
