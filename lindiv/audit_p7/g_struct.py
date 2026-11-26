#!/usr/bin/env python3
"""Phase 2: structure and completeness of ALL certificate lines (audit side; imports nothing of the author).

usage: g_struct.py 7 X file...                 expected set: odd primes ell != 7, ell < X
       g_struct.py 5c LO HI file...            expected set: primes ell = 24 mod 25, ell != 124 mod 125, LO < ell < HI
Checks for every line: well-formed; ell in the expected set (own sieve), exactly once; s, f, and top
(n1 for p = 7, n0 for p = 5) equal the audit-side values; R and every R' are = 1 mod 2*ell*p^top and PROVED
prime (own Pocklington test with the primes 2, p, ell); exceptional layers lie in [1, top) and are distinct;
no FAIL line.  Prints statistics.
"""
import sys
import numpy as np
from collections import Counter
from common import params, n1_p7, n0_p5, pocklington

mode = sys.argv[1]
if mode == "7":
    p = 7
    X = int(sys.argv[2]); files = sys.argv[3:]
    sv = np.ones(X, dtype=bool); sv[:2] = False
    i = 2
    while i * i < X:
        if sv[i]:
            sv[i * i::i] = False
        i += 1
    expected = set(int(q) for q in np.nonzero(sv)[0] if q != 2 and q != 7)
    bound = n1_p7
else:
    p = 5
    LO, HI = int(sys.argv[2]), int(sys.argv[3]); files = sys.argv[4:]
    # candidates m = 25k + 24, LO < m < HI
    k0 = (LO - 24) // 25 + 1
    while 25 * k0 + 24 <= LO:
        k0 += 1
    while 25 * (k0 - 1) + 24 > LO:
        k0 -= 1
    k1 = (HI - 1 - 24) // 25           # last k with 25k+24 <= HI-1
    nk = k1 - k0 + 1
    alive = np.ones(nk, dtype=bool)
    lim = int(HI ** 0.5) + 2
    sm = np.ones(lim + 1, dtype=bool); sm[:2] = False
    for i in range(2, int(lim ** 0.5) + 2):
        if sm[i]:
            sm[i * i::i] = False
    for q in np.nonzero(sm)[0]:
        q = int(q)
        if q == 5:
            continue
        # 25k + 24 = 0 mod q  <=>  k = -24/25 mod q
        r = (-24 * pow(25, -1, q)) % q
        start = (r - k0) % q
        # do not strike q itself
        first = k0 + start
        if 25 * first + 24 == q:
            start += q
        alive[start::q] = False
    ks = np.nonzero(alive)[0] + k0
    ms = 25 * ks + 24
    ms = ms[ms % 125 != 124]
    expected = set(int(m) for m in ms)
    bound = n0_p5

seen = Counter()
problems = []
stats_s = Counter(); stats_sf = Counter()
layers = 0; exc_entries = 0; exc_lines = 0; max_top = 0; max_digits = 0; nR = 0
nlines = 0
for fn in files:
    with open(fn) as fh:
        data = fh.read()
    if data and not data.endswith("\n"):
        problems.append(("file does not end with newline (incomplete last line?)", fn))
    for ln in data.splitlines():
        if not ln.strip():
            continue
        nlines += 1
        t = ln.split()
        try:
            if t[0] == "FAIL":
                raise ValueError("FAIL line")
            ell, s, f, top, R = (int(x) for x in t[:5])
            exc = {}
            for wd in t[5:]:
                a, b = wd.split(":")
                if int(a) in exc:
                    raise ValueError("duplicate exceptional layer")
                exc[int(a)] = int(b)
        except Exception as e:
            problems.append(("malformed", fn, ln[:60], str(e)))
            continue
        seen[ell] += 1
        if ell not in expected:
            problems.append(("unexpected ell", ell))
            continue
        ss, ff = params(p, ell)
        tt = bound(ell, ss)
        if (s, f, top) != (ss, ff, tt):
            problems.append(("s/f/top", ell, (s, f, top), (ss, ff, tt)))
        if mode != "7" and (ss, ff) != (2, 2):
            problems.append(("class", ell))
        mod = 2 * ell * p ** top
        for Rr in [R] + list(exc.values()):
            nR += 1
            if (Rr - 1) % mod:
                problems.append(("R congruence", ell, Rr))
            elif not pocklington(Rr, [2, p, ell]):
                problems.append(("R not proved prime", ell, Rr))
            max_digits = max(max_digits, len(str(Rr)))
        for n in exc:
            if not (1 <= n < top):
                problems.append(("exceptional layer out of range", ell, n))
        stats_s[s] += 1; stats_sf[(s, f)] += 1
        layers += top - 1
        if exc:
            exc_lines += 1; exc_entries += len(exc)
        max_top = max(max_top, top)
missing = sorted(expected - set(seen))
dup = [e for e, c in seen.items() if c > 1]
print(f"mode={mode} files={files}")
print(f"expected primes: {len(expected)}; lines: {nlines}; distinct ell: {len(seen)}; missing: {len(missing)}; duplicates: {len(dup)}; problems: {len(problems)}")
if missing:
    print(" first missing:", missing[:10], " last missing:", missing[-3:])
if dup:
    print(" first duplicates:", dup[:10])
if problems:
    print(" first problems:", problems[:10])
print(f"layers certified: {layers}; primes R checked (Pocklington): {nR}; lines with exceptional entries: {exc_lines}; exceptional entries: {exc_entries}; "
      f"max top: {max_top}; max digits of R: {max_digits}")
print("s distribution:", dict(sorted(stats_s.items())))
print("(s,f) distribution:", dict(sorted(stats_sf.items())))
