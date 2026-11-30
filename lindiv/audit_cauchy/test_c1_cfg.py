"""Task 2c (first part): conditions 1-4 of Proposition C for configurations in cfg lines, auditor's implementation
(propc.check_C: rows found by full enumeration of i).  Also checks s, f, nold, 2s <= nc <= nold, count of triples.
usage: test_c1_cfg.py p seed nrand smallmax file...   (all lines with ell < smallmax, plus nrand random lines per file)"""
import sys, random, time
from sympy import isprime
from aud_common import params, nold
from propc import check_C
p, seed, nrand, smallmax = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
rng = random.Random(seed)
t0 = time.time()
lines = []
for fn in sys.argv[5:]:
    L = [ln.split() for ln in open(fn) if ln.strip()]
    small = [t for t in L if int(t[0]) < smallmax]
    rest = [t for t in L if int(t[0]) >= smallmax]
    lines += small + (rest if len(rest) <= nrand else rng.sample(rest, nrand))
ncfg = 0; bad = []; nl = 0; hist = {}; maxell = 0; sdist = {}; Kd = {}
for t in lines:
    ell, s, f, no, nc = (int(x) for x in t[:5])
    if not isprime(ell) or (s, f) != params(p, ell) or no != nold(p, ell, s) or not (2 * s <= nc <= no) or len(t) - 5 != no - nc:
        bad.append(("line", ell)); continue
    nl += 1; maxell = max(maxell, ell); sdist[s] = sdist.get(s, 0) + 1
    for n, c in zip(range(nc, no), t[5:]):
        d, rho0, K = (int(x) for x in c.split(":"))
        r = check_C(p, ell, n, s, d, rho0, K)
        ncfg += 1
        b = len(str(ell)); hist[b] = hist.get(b, 0) + 1
        Kd[K] = Kd.get(K, 0) + 1
        if r is not None:
            bad.append((ell, n, d, rho0, K, r))
print(f"p={p}: lines {nl}, configurations checked {ncfg}, failures {len(bad)} {bad[:5]}; max ell {maxell}; by digits of ell {sorted(hist.items())}; by s {sorted(sdist.items())}; K values {sorted(Kd.items())[:12]}...max K {max(Kd)}; {time.time()-t0:.0f}s", flush=True)
