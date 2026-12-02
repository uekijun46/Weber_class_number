#!/usr/bin/env python3
"""Audit: quantities of the whole range 10^7 <= ell < 10^8 (p = 7) that do not need the certificates:
number of primes, distribution of s, sum of n_1(ell) - 1 ("layers below the old bound"), the primes with s >= 8,
primes with 7^s > ell.  Own segmented sieve; nothing of the repository is imported."""
import numpy as np
from math import isqrt
P = 7; LO, HI = 10 ** 7, 10 ** 8


def small_primes(n):
    a = bytearray([1]) * (n + 1); a[0] = a[1] = 0
    for i in range(2, isqrt(n) + 1):
        if a[i]:
            a[i * i::i] = bytearray(len(range(i * i, n + 1, i)))
    return [i for i in range(n + 1) if a[i]]


base = small_primes(isqrt(HI) + 1)
tot = 0; layers = 0; sd = {}; big = []; psl = []; n1cache = {}
BL = 2 * 10 ** 6
per_block = []
for lo in range(LO, HI, BL):
    hi = lo + BL
    a = np.ones(BL, dtype=bool)
    for q in base:
        st = max(q * q, (lo + q - 1) // q * q)
        a[st - lo::q] = False
    pr = np.nonzero(a)[0] + lo
    tot += len(pr); per_block.append(len(pr))
    # s = v_7(ell^6 - 1) (6/f is prime to 7); computed with numpy for 7^2, 7^3, then exactly for the rare large s
    l = pr.astype(np.int64)
    def p6(mod):
        x = l % mod; y = x * x % mod; return y * y % mod * y % mod
    s = np.ones(len(l), dtype=np.int64)
    m2 = p6(49) == 1
    s[m2] = 2
    idx = np.nonzero(m2)[0]
    for i in idx:
        ell = int(l[i]); v = ell ** 6 - 1; k = 0
        while v % 7 == 0:
            v //= 7; k += 1
        s[i] = k
        if k >= 8:
            big.append((ell, k))
        if 7 ** k > ell:
            psl.append((ell, k))
    for k in np.unique(s):
        k = int(k)
        sel = l[s == k]
        sd[k] = sd.get(k, 0) + len(sel)
        # n_1(ell) = least n >= 3k-1 with 100 * 7^(n+1-3k) >= 36481 ell^2: constant on intervals of ell; exact integers
        n = 3 * k - 1
        while True:
            # largest ell with 100 * 7^(n+1-3k) >= 36481 ell^2
            top = isqrt(100 * 7 ** (n + 1 - 3 * k) // 36481)
            cnt = int(np.count_nonzero(sel <= top))
            layers += cnt * (n - 1)
            sel = sel[sel > top]
            if len(sel) == 0:
                break
            n += 1
print("primes in [10^7, 10^8):", tot)
print("s distribution:", sorted(sd.items()))
print("sum of n_1(ell) - 1:", layers)
print("primes with s >= 8:", big)
print("primes with 7^s > ell:", psl)
print("primes per block of 2*10^6 (blocks 0, 13, 44):", per_block[0], per_block[13], per_block[44])
