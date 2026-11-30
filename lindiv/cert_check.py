#!/usr/bin/env python3
"""Checker for the files written by cert_gen.py (README_cauchy.md, section 7).  Line format:

    ell s f nold nc R [n:R' ...] | d:rho0:K ...

Checks, for every line (nothing of cert_gen.py, cfg_find.py is used; params, old_bound, check_cfg are those of
cfg_check.py, the primality proof is written here):
  1. ell is an odd prime != p; s, f agree with the definitions; nold = n0(ell) (p = 5) or n1(ell) (p = 7);
     2s <= nc <= nold.
  2. after "|": exactly nold - nc configurations, and the configuration for n (n = nc, ..., nold - 1) satisfies
     conditions 1-4 of Proposition C (cfg_check.check_cfg, from the definition of the kinds).
  3. before "|": R and every R' are = 1 mod 2*ell*p^nc and proved prime (Pocklington, with the factored part
     2*ell*p^nc > sqrt(R)); the exceptional layers n are distinct and lie in [1, nc).
Also: every odd prime ell != p in [lo, hi) occurs exactly once and nothing else occurs.
NOT checked here by default: the unit condition itself (Lemma U / U' for the layers n < nc with the prime R or R').
  --units K [SEED]   recomputes it for K random lines with the implementation of units3.py (the generator's own).
  --view FILE        writes the lines as "ell s f nc R [n:R' ...]" (the format of units3.py with nc as the bound),
                     so that an independent verifier (audit_p7/h_verify.py) can recompute the unit condition.
  --summary FILE     writes one line "p lo hi primes layers_old layers_units configurations exceptional max_nc
                     max_bits_R PASS|FAIL" (read by cert_collect.py).
The files pass only if the last line printed is PASS; the exit status is then 0, otherwise 1.
usage: cert_check.py p lo hi file... [--units K [SEED]] [--view FILE] [--summary FILE]
"""
import sys, gzip, random
from math import gcd
from sympy import isprime, primerange
from cfg_check import params, old_bound, check_cfg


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
    ell, s, f, nold, nc, R = (int(x) for x in t[:6])
    exc = []
    for w in t[6:k]:
        a, b = w.split(":")
        exc.append((int(a), int(b)))
    cfgs = [tuple(int(x) for x in w.split(":")) for w in t[k + 1:]]
    if any(len(c) != 3 for c in cfgs):
        raise ValueError("configuration")
    return ell, s, f, nold, nc, R, exc, cfgs


if __name__ == "__main__":
    args = sys.argv[1:]
    K = 0; seed = 20261130; view = None; summary = None
    if "--summary" in args:
        i = args.index("--summary"); summary = args[i + 1]; del args[i:i + 2]
    if "--view" in args:
        i = args.index("--view"); view = args[i + 1]; del args[i:i + 2]
    if "--units" in args:
        i = args.index("--units"); K = int(args[i + 1])
        if len(args) > i + 2 and args[i + 2].isdigit():
            seed = int(args[i + 2]); del args[i:i + 3]
        else:
            del args[i:i + 2]
    p, lo, hi = int(args[0]), int(args[1]), int(args[2])
    if p not in (5, 7):
        raise SystemExit("p must be 5 or 7")
    seen = {}; bad = []
    layers_old = layers_units = ncfg = nexc = 0; maxR = 0; maxnc = 0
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
          f"exceptional entries {nexc}; max n_c {maxnc}; max bits of R {maxR.bit_length()}")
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
            g.write(f"{p} {lo} {hi} {len(seen)} {layers_old} {layers_units} {ncfg} {nexc} {maxnc} {maxR.bit_length()} {'PASS' if ok else 'FAIL'}\n")
    print("PASS" if ok else "FAIL")
    sys.exit(0 if ok else 1)
