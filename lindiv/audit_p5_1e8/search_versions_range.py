#!/usr/bin/env python3
"""For the primes ell in [10^7, 10^8) with s >= SMIN (own sieve): does the default search (version 2) of the current
cfg_find.py give the same (nc, configurations) as version 1 (with which out5d was made)?  A remark on the instructions
for regenerating the files; not a check of the certificates.   usage: search_versions_range.py DIR SMIN"""
import sys
import mylib as L
sys.path.insert(0, sys.argv[1])
import cfg_find
smin = int(sys.argv[2])
pr = L.primes_in(10 ** 7, 10 ** 8)
n = 0; diff = []
for ell in pr:
    ell = int(ell)
    if ell % 5 == 1 and ell % 25 != 1 and smin >= 2:
        continue
    s, f = L.s_f(ell)
    if s < smin:
        continue
    cfg_find.SEARCH = 1; r1 = cfg_find.configurations(5, ell)
    cfg_find.SEARCH = 2; r2 = cfg_find.configurations(5, ell)
    n += 1
    if r1 != r2:
        diff.append((ell, s, f, r1[3], r2[3], (ell - 10 ** 7) // (2 * 10 ** 6)))
print(f"primes in [10^7, 10^8) with s >= {smin}: {n}; version 2 differs from version 1 for {len(diff)} of them")
print("(ell, s, f, nc version 1, nc version 2, index of the interval):", diff)
print("intervals affected:", sorted({d[5] for d in diff}))
