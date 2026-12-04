#!/usr/bin/env python3
"""Cross-check of a1_thm1p.py for [10^6,10^7) and [10^7,10^8) by a full sieve (every prime, s computed directly)."""
import numpy as np
N = 10 ** 8
sv = np.ones(N, dtype=bool); sv[:2] = False
for i in range(2, int(N ** 0.5) + 1):
    if sv[i]:
        sv[i * i::i] = False
pr = np.nonzero(sv)[0].astype(np.int64)
for a in (6, 7):
    P = pr[(pr >= 10 ** a) & (pr < 10 ** (a + 1))]
    # s via ell^4 - 1 mod 5^k, computed with Python ints only for the primes with ell^4 = 1 mod 5^4 (s >= 4)
    cnt = 0; cs = {}
    m4 = 5 ** 4
    sel = P[(np.array([pow(int(x), 4, m4) for x in P]) == 1)]
    for x in map(int, sel):
        y = x ** 4 - 1; s = 0
        while y % 5 == 0:
            y //= 5; s += 1
        if x - 1 <= 5 ** s * (5 ** s - 1):
            cnt += 1; cs[s] = cs.get(s, 0) + 1
    # primes with s <= 3 cannot qualify: 5^3*(5^3-1) = 15500 < 10^6
    print(f"sieve [10^{a},10^{a+1}): primes {len(P)}, qualifying {cnt}, by s {dict(sorted(cs.items()))}", flush=True)
