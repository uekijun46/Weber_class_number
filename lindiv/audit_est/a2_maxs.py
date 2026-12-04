#!/usr/bin/env python3
"""A2: for p = 5, 7 and the decades [10^a, 10^(a+1)), a = 8..11: all primes with s >= t (t chosen so that some exist),
the maximal s and the primes attaining it; also the counts by s."""
from collections import Counter
from a_counts import scan
T = {5: {8: 9, 9: 10, 10: 11, 11: 12}, 7: {8: 7, 9: 8, 10: 9, 11: 10}}
for p in (5, 7):
    for a in (8, 9, 10, 11):
        t = T[p][a]
        L = scan(p, 10 ** a, 10 ** (a + 1), t)
        smax = max(s for _, s, _ in L)
        top = [(e, f) for e, s, f in L if s == smax]
        print(f"p={p} [10^{a},10^{a+1}): scanned s>={t}: {len(L)} primes, by s {dict(sorted(Counter(s for _,s,_ in L).items()))}; "
              f"max s={smax}: " + ", ".join(f"{e} (f={f}, p^s/ell={p**smax/e:.3f})" for e, f in top), flush=True)
        with open(f"out/s_{p}_{a}.txt", "w") as fh:
            for x in L:
                fh.write("%d %d %d\n" % x)
