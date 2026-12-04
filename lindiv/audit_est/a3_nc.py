#!/usr/bin/env python3
"""A3: n_old, n_c and the conjugate counts sum_{n<n_c} p^min(n,s) for given primes.
s, f, n_old: own code from the definitions (README.md section 1 for p = 5: n0; README_p7.md for p = 7: n1).
configurations: the repository's cfg_find.configurations (version given by --search), each one checked with the
repository's independent checker cfg_check.check_cfg.
usage: a3_nc.py p ell [--search 1|2]"""
import sys, time
sys.path.insert(0, "/home/claude/Weber_class_number/lindiv")
import cfg_find, cfg_check

def own_sf(p, ell):
    f = next(k for k in range(1, p) if pow(ell, k, p) == 1)
    x = ell ** f - 1; s = 0
    while x % p == 0:
        x //= p; s += 1
    return s, f

def own_nold(p, ell, s):
    if p == 5:   # min n >= 2s with 8 ell^2 5^(n+1) <= (5^(n-s+1) - 4)^2
        n = 2 * s
        while 8 * ell * ell * 5 ** (n + 1) > (5 ** (n - s + 1) - 4) ** 2:
            n += 1
        return n
    n = 3 * s - 1  # min n >= 3s-1 with 100 * 7^(n+1-3s) >= 36481 ell^2
    while 100 * 7 ** (n + 1 - 3 * s) < 36481 * ell * ell:
        n += 1
    return n

args = sys.argv[1:]
if "--search" in args:
    i = args.index("--search"); cfg_find.SEARCH = int(args[i + 1]); del args[i:i + 2]
p, ell = int(args[0]), int(args[1])
t0 = time.time()
s, f, nold, nc, cfgs = cfg_find.configurations(p, ell)
t1 = time.time()
s2, f2 = own_sf(p, ell); n2 = own_nold(p, ell, s2)
bad = []
if (s, f, nold) != (s2, f2, n2):
    bad.append(("params", (s, f, nold), (s2, f2, n2)))
if len(cfgs) != nold - nc or not 2 * s <= nc <= nold:
    bad.append(("count", len(cfgs), nold - nc))
for n, (d, rho0, K) in zip(range(nc, nold), cfgs):
    r = cfg_check.check_cfg(p, ell, n, s, d, rho0, K)
    if r:
        bad.append((n, r))
t2 = time.time()
conj = sum(p ** min(n, s) for n in range(1, nc))
conj_old = sum(p ** min(n, s) for n in range(1, nold))
print(f"p={p} ell={ell} search={cfg_find.SEARCH} s={s} f={f} n_old={nold} n_c={nc} configs={len(cfgs)} "
      f"conjugates(n<n_c)={conj:.3e} conjugates(n<n_old)={conj_old:.3e} check={'OK' if not bad else bad} "
      f"t_find={t1-t0:.1f}s t_check={t2-t1:.1f}s", flush=True)
