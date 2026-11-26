#!/usr/bin/env python3
"""Completeness and consistency of the certificate files (does not recompute the gcd condition
unless --recheck K is given: then K random lines are recomputed with units2.layer_ok).

usage: check_complete.py X file... [--recheck K]
Checks: every odd prime ell != 5 below X appears exactly once; s, f, n0 agree with the definitions;
R = 1 mod 2*ell*5^n0 and Pocklington proves R prime; exceptional entries n:R' have 1 <= n < n0 and
R' of the same form, proved prime.
"""
import sys, random
from sympy import primerange
from gmpy2 import mpz, powmod
from units2 import params, n0, pocklington, layer_ok, Dlog, p

args = sys.argv[1:]
K = 0
if "--recheck" in args:
    i = args.index("--recheck"); K = int(args[i + 1]); del args[i:i + 2]
X = int(args[0])
seen = {}
bad = []
for fn in args[1:]:
    for ln in open(fn):
        t = ln.split()
        if not t:
            continue
        if t[0] == "FAIL":
            bad.append(("FAIL line", ln.strip())); continue
        ell, s, f, top, R = int(t[0]), int(t[1]), int(t[2]), int(t[3]), int(t[4])
        if ell in seen:
            bad.append(("duplicate", ell))
        exc = {}
        for w in t[5:]:
            n, Rp = w.split(":"); exc[int(n)] = int(Rp)
        seen[ell] = (s, f, top, R, exc)
        ss, ff = params(ell)
        if (s, f) != (ss, ff) or top != n0(ell, ss):
            bad.append(("parameters", ell))
        for Rr in [R] + list(exc.values()):
            if (Rr - 1) % (2 * ell * p ** top) or not pocklington(mpz(Rr), ell, top):
                bad.append(("R", ell, Rr))
        if any(not (1 <= n < top) for n in exc):
            bad.append(("exception layer", ell))
want = [q for q in primerange(3, X) if q != p]
missing = [q for q in want if q not in seen]
extra = [q for q in seen if q >= X or q in (2, p)]
print(f"primes expected: {len(want)}, lines: {len(seen)}, missing: {len(missing)}, problems: {len(bad)}")
if missing:
    print("first missing:", missing[:5])
if bad:
    print("problems:", bad[:10])
layers = sum(v[2] - 1 for v in seen.values())
print(f"layers certified: {layers}; lines with exceptional layers: {sum(1 for v in seen.values() if v[4])}; "
      f"max n0: {max(v[2] for v in seen.values())}")
if K:
    rng = random.Random(20261126)
    fails = 0
    for ell in rng.sample(sorted(seen), min(K, len(seen))):
        s, f, top, R, exc = seen[ell]
        for Rr in sorted(set([R] + list(exc.values()))):
            Rm = mpz(Rr)
            ns = [n for n in range(1, top) if exc.get(n, R) == Rr]
            x = 2
            while True:
                z = powmod(x, (Rm - 1) // p ** top, Rm)
                if powmod(z, p ** (top - 1), Rm) != 1:
                    break
                x += 1
            dl = Dlog(Rm, ell, sum(p ** min(n, s) for n in ns))
            for n in ns:
                if not layer_ok(Rm, ell, s, n, z, top, dl):
                    fails += 1
    print(f"recheck of {min(K, len(seen))} random lines: failures = {fails}")
