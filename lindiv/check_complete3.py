#!/usr/bin/env python3
"""Completeness and consistency of certificate files written by units3.py (general p).

usage: check_complete3.py p lo hi [class24|class26] file... [--recheck K] [--summary FILE]
Expected set: odd primes ell != p in [lo, hi)   (with class24, p = 5: ell = 24 mod 25, ell != 124 mod 125;
with class26, p = 7: ell = 19, 31 mod 49, ell^6 != 1 mod 343; the expected set is formed here independently).
Checks: each expected prime exactly once and nothing else; s, f and the bound (n0 for p = 5, n1 for p = 7, 11, 13)
agree with the definitions; every R and R' is = 1 mod 2*ell*p^bound and proved prime (Pocklington);
exceptional layers lie in [1, bound).  --recheck K recomputes the test of units3.py for K random lines.
--summary FILE writes one line in the format read by cert_collect.py (for the workflow lindiv.yml, p = 11, 13):
  p lo hi primes layers layers 0 exceptional_entries max_bound max_bits_R 0 PASS|FAIL
(the fields "layers below the old bound" and "layers with a unit certificate" are both the number of certified
layers; there are no configurations and no Theorem 1'; the field "max n_c" holds the largest bound n1).
The exit status is 1 if anything failed (from 2026-12-07; before, the script only printed).
"""
import sys, random, gzip
from gmpy2 import mpz, powmod, is_prime
from units3 import params, bound, pocklington, layer_ok, layer_ok_gcd, cofactors

args = sys.argv[1:]
K = 0
summ = None
if "--summary" in args:
    i = args.index("--summary"); summ = args[i + 1]; del args[i:i + 2]
if "--recheck" in args:
    i = args.index("--recheck"); K = int(args[i + 1]); del args[i:i + 2]
p, lo, hi = int(args[0]), int(args[1]), int(args[2])
cls = args[3] if args[3] in ("class24", "class26") else ""
files = args[4:] if cls else args[3:]
seen = {}
bad = []
for fn in files:
    for ln in (gzip.open(fn, 'rt') if fn.endswith('.gz') else open(fn)):
        t = ln.split()
        if not t:
            continue
        if t[0] == "FAIL":
            bad.append(("FAIL line", ln.strip())); continue
        ell, s, f, top, R = (int(x) for x in t[:5])
        if ell in seen:
            bad.append(("duplicate", ell))
        exc = {int(w.split(":")[0]): int(w.split(":")[1]) for w in t[5:]}
        seen[ell] = (s, f, top, R, exc)
        ss, ff = params(p, ell)
        if (s, f) != (ss, ff) or top != bound(p, ell, ss):
            bad.append(("parameters", ell))
        for Rr in [R] + list(exc.values()):
            if (Rr - 1) % (2 * ell * p ** top) or not pocklington(mpz(Rr), ell, p, top):
                bad.append(("R", ell, Rr))
        if any(not (1 <= n < top) for n in exc):
            bad.append(("exception layer", ell))
if cls == "class24":
    start = lo + ((24 - lo) % 25)
    want = [q for q in range(start, hi, 25) if q % 125 != 124 and is_prime(q)]
elif cls == "class26":
    from sympy import primerange
    want = [q for q in primerange(max(lo, 3), hi) if q % 49 in (19, 31) and (q ** 6 - 1) % 343 != 0]
else:
    from sympy import primerange
    want = [q for q in primerange(max(lo, 3), hi) if q != p]
ws = set(want)
missing = [q for q in want if q not in seen]
extra = [q for q in seen if q not in ws]
print(f"p={p}: primes expected: {len(want)}, lines: {len(seen)}, missing: {len(missing)}, unexpected: {len(extra)}, problems: {len(bad)}")
if missing:
    print("first missing:", missing[:5])
if bad:
    print("problems:", bad[:10])
print(f"layers certified: {sum(v[2] - 1 for v in seen.values())}; lines with exceptional layers: {sum(1 for v in seen.values() if v[4])}; "
      f"exceptional entries: {sum(len(v[4]) for v in seen.values())}; max bound: {max(v[2] for v in seen.values())}; "
      f"max digits of R: {max(len(str(max([v[3]] + list(v[4].values())))) for v in seen.values())}")
if K:
    rng = random.Random(20261126)
    fails = 0
    sample = rng.sample(sorted(seen), min(K, len(seen)))
    for ell in sample:
        s, f, top, R, exc = seen[ell]
        use_gcd = s >= 3
        cof = None if use_gcd else {r: cofactors(p, r, ell) for r in range(1, min(s, top - 1) + 1)}
        for Rr in sorted(set([R] + list(exc.values()))):
            Rm = mpz(Rr)
            ns = [n for n in range(1, top) if exc.get(n, R) == Rr]
            x = 2
            while True:
                z = powmod(x, (Rm - 1) // p ** top, Rm)
                if powmod(z, p ** (top - 1), Rm) != 1:
                    break
                x += 1
            if use_gcd:
                from units2 import Dlog
                dl = Dlog(Rm, ell, sum(p ** min(n, s) for n in ns))
            for n in ns:
                ok = layer_ok_gcd(p, Rm, ell, s, n, z, top, dl) if use_gcd else layer_ok(p, Rm, ell, s, n, z, top, cof)
                if not ok and not use_gcd and p >= 11:
                    # as in units3.py for p >= 11: the gcd condition itself, same R and zeta
                    from units2 import Dlog
                    ok = layer_ok_gcd(p, Rm, ell, s, n, z, top, Dlog(Rm, ell, sum(p ** min(m, s) for m in ns)))
                if not ok:
                    fails += 1
    print(f"recheck of {len(sample)} random lines: failures = {fails}")

nfail = len(missing) + len(extra) + len(bad) + (fails if K else 0)
if summ is not None:
    nlay = sum(v[2] - 1 for v in seen.values())
    nexc = sum(len(v[4]) for v in seen.values())
    mb = max((v[2] for v in seen.values()), default=0)
    bits = max((max([v[3]] + list(v[4].values())).bit_length() for v in seen.values()), default=0)
    with open(summ, "w") as fh:
        fh.write(f"{p} {lo} {hi} {len(seen)} {nlay} {nlay} 0 {nexc} {mb} {bits} 0 {'PASS' if nfail == 0 else 'FAIL'}\n")
print("PASS" if nfail == 0 else "FAIL")
sys.exit(0 if nfail == 0 else 1)
