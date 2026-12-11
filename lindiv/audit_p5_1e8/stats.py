#!/usr/bin/env python3
"""From the definitions, for every prime ell in [10^7, 10^8) (own sieve): s, f, n0(ell), whether Theorem 1' is needed.
Per interval of length 2*10^6: number of primes, sum of (n0 - 1), number of primes that need Theorem 1',
the primes with 5^s > 400000 (s >= 9).  Output: stats.json (read by parse_gen.py) and a text summary.
n0 is computed from thresholds (largest ell allowed for each (s, n), exact integer square roots) and compared with
the direct definition (mylib.n0) for every 37th prime and for all primes with s >= 6.
usage: stats.py > stats.txt
"""
import json, sys
from math import isqrt
import numpy as np
import mylib as L

LO, HI, BLOCK = 10 ** 7, 10 ** 8, 2 * 10 ** 6
pr = L.primes_in(LO, HI)
print(f"primes in [{LO},{HI}): {len(pr)}")
# f and s, vectorised: x = ell^f mod 5^13, s = v_5(x - 1)
m5 = pr % 5
f = np.where(m5 == 1, 1, np.where(m5 == 4, 2, 4)).astype(np.int64)
MOD = 5 ** 13                                   # products < 5^26 < 2^63
x2 = pr % MOD * (pr % MOD) % MOD
x4 = x2 * x2 % MOD
x = np.where(f == 1, pr % MOD, np.where(f == 2, x2, x4))
y = (x - 1) % MOD
s = np.zeros(len(pr), dtype=np.int64)
rest = y.copy()
alive = np.ones(len(pr), dtype=bool)
for k in range(13):
    alive &= (rest % 5 == 0)
    s += alive
    rest = np.where(alive, rest // 5, rest)
if int(s.max()) >= 13 or int(s.min()) < 1:
    raise SystemExit("s out of the expected range")
# n0 from thresholds
n0 = np.zeros(len(pr), dtype=np.int64)
for sv in range(1, int(s.max()) + 1):
    sel = np.nonzero(s == sv)[0]
    if len(sel) == 0:
        continue
    ns = list(range(2 * sv, 2 * sv + 40))
    thr = []
    for n in ns:
        a = 5 ** (n - sv + 1) - 4
        thr.append(isqrt(a * a // (8 * 5 ** (n + 1))) if a > 0 else 0)     # largest ell with 8 ell^2 5^(n+1) <= a^2
    if any(thr[i] > thr[i + 1] for i in range(len(thr) - 1)) or thr[-1] < HI:
        raise SystemExit("thresholds")
    k = np.searchsorted(np.array(thr, dtype=np.float64), pr[sel].astype(np.float64), side="left")
    # float64 is exact for integers < 2^53; thresholds above 2^53 are irrelevant (ell < 10^8), but compare exactly:
    thr_arr = np.array([min(t, 2 ** 62) for t in thr], dtype=np.int64)
    k = np.searchsorted(thr_arr, pr[sel], side="left")
    n0[sel] = np.array(ns, dtype=np.int64)[k]
# comparison with the definition
chk = 0; bad = 0
for i in list(range(0, len(pr), 37)) + [int(j) for j in np.nonzero(s >= 6)[0]]:
    ell = int(pr[i]); sf = L.s_f(ell)
    chk += 1
    if sf != (int(s[i]), int(f[i])) or L.n0(ell, sf[0]) != int(n0[i]):
        bad += 1
print(f"comparison with the direct definitions (s, f, n0): {chk} primes, mismatches {bad}")
if bad:
    raise SystemExit("mismatch")
ps = 5 ** s.astype(object)
need = np.array([int(e) - 1 <= int(q) * (int(q) - 1) for e, q in zip(pr, ps)], dtype=bool) if False else None
# Theorem 1' needed iff ell - 1 <= 5^s (5^s - 1); for s <= 13 everything fits in int64 except 5^26: use s >= 6 shortcut check
p5 = np.array([5 ** k for k in range(14)], dtype=object)
need = np.zeros(len(pr), dtype=bool)
for sv in range(1, int(s.max()) + 1):
    q = 5 ** sv
    need |= (s == sv) & (pr - 1 <= q * (q - 1))
out = {"lo": LO, "hi": HI, "block": BLOCK, "intervals": []}
for a in range(LO, HI, BLOCK):
    b = min(a + BLOCK, HI)
    sel = (pr >= a) & (pr < b)
    big = [(int(e), int(sv), int(fv), int(nv)) for e, sv, fv, nv in zip(pr[sel & (s >= 9)], s[sel & (s >= 9)], f[sel & (s >= 9)], n0[sel & (s >= 9)])]
    out["intervals"].append({"a": a, "b": b, "primes": int(sel.sum()), "layers_old": int((n0[sel] - 1).sum()),
                             "thm1prime": int((sel & need).sum()), "big": big,
                             "thm1prime_list": [int(e) for e in pr[sel & need]]})
tot = {"primes": len(pr), "layers_old": int((n0 - 1).sum()), "thm1prime": int(need.sum()),
       "s_counts": {str(k): int((s == k).sum()) for k in range(1, int(s.max()) + 1)},
       "f_counts": {str(k): int((f == k).sum()) for k in (1, 2, 4)},
       "thm1prime_by_s": {str(k): int((need & (s == k)).sum()) for k in range(1, int(s.max()) + 1)},
       "max_n0": int(n0.max())}
out["total"] = tot
json.dump(out, open("stats.json", "w"))
print("totals:", tot)
print("primes with s >= 9 (ell, s, f, n0):")
for iv in out["intervals"]:
    for bg in iv["big"]:
        print("  ", bg, f"interval [{iv['a']},{iv['b']})")
print("primes that need Theorem 1' with s <= 5:", int((need & (s <= 5)).sum()), "; primes with s >= 6 that do not need it:", int((~need & (s >= 6)).sum()))
