#!/usr/bin/env python3
"""A1: number of primes ell in [10^a, 10^(a+1)) with ell - 1 <= 5^s (5^s - 1)  (p = 5).
ell >= 10^a, so a qualifying prime has 5^s (5^s - 1) >= 10^a - 1, i.e. s >= s0(a) := min{s : 5^s(5^s-1) >= 10^a - 1}.
Hence scanning all primes with s >= s0(a) (a_counts.scan) misses none."""
import sys
from collections import Counter
from a_counts import scan

for a in range(6, 11):
    lo, hi = 10 ** a, 10 ** (a + 1)
    s0 = 1
    while 5 ** s0 * (5 ** s0 - 1) < lo - 1:
        s0 += 1
    L = scan(5, lo, hi, s0)
    q = [(ell, s, f) for ell, s, f in L if ell - 1 <= 5 ** s * (5 ** s - 1)]
    print(f"[10^{a},10^{a+1}): s0={s0}, primes scanned with s>=s0: {len(L)}, qualifying: {len(q)}, "
          f"by s: {dict(sorted(Counter(s for _, s, _ in q).items()))}, sum of ell/1e8 = {sum(e for e,_,_ in q)/1e8:.1f}",
          flush=True)
    with open(f"out/thm1p_{a}.txt", "w") as fh:
        for x in q:
            fh.write("%d %d %d\n" % x)
