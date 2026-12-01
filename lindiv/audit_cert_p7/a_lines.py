#!/usr/bin/env python3
"""Audit (p = 7): every line of out7c/c_*.txt, with nothing imported from the repository.

For each line  ell s f nold nc R [n:R' ...] | d:rho0:K ...
  - strict format (plain decimals), ell in the interval of the file name, ascending
  - the set of ell = the primes of [10^6, 10^7) (own sieve)
  - f = order of ell mod 7, s = v_7(ell^f - 1)
  - nold = n_1(ell) = least n >= 3s-1 with 100 * 7^(n+1-3s) >= 36481 ell^2   (README_p7.md, section 1)
  - 2s <= nc <= nold, number of configurations = nold - nc
  - R, R' = 1 mod 2 ell 7^nc and prime (own Pocklington test; also compared with gmpy2.is_prime)
  - exceptional layers distinct and in [1, nc)
Statistics are printed.  usage: a_lines.py file...
"""
import sys, re, os
from math import gcd
import numpy as np
import gmpy2

P = 7
LO, HI = 10 ** 6, 10 ** 7
LINE = re.compile(r"([1-9][0-9]*) ([1-9][0-9]*) ([1-9][0-9]*) ([1-9][0-9]*) ([1-9][0-9]*) ([1-9][0-9]*)((?: [1-9][0-9]*:[1-9][0-9]*)*) \|((?: [1-9][0-9]*:(?:0|[1-9][0-9]*):[1-9][0-9]*)*)\n")


def sieve(lo, hi):
    a = np.ones(hi, dtype=bool); a[:2] = False
    i = 2
    while i * i < hi:
        if a[i]:
            a[i * i::i] = False
        i += 1
    return [int(x) for x in np.nonzero(a[lo:])[0] + lo]


def sf(ell):
    f = 1
    while pow(ell, f, P) != 1:
        f += 1
    v = ell ** f - 1
    s = 0
    while v % P == 0:
        v //= P; s += 1
    return s, f


def n1(ell, s):
    n = 3 * s - 1
    while 100 * P ** (n + 1 - 3 * s) < 36481 * ell * ell:
        n += 1
    return n


def pock(R, ell, e):
    """R - 1 = F m, F = 2 ell 7^e completely factored, F^2 > R; for every prime q | F some a with
    a^(R-1) = 1 and gcd(a^((R-1)/q) - 1, R) = 1.  Then every prime factor of R is 1 mod F, hence > sqrt R."""
    F = 2 * ell * P ** e
    if R < 2 or (R - 1) % F or F * F <= R:
        return False
    for q in (2, ell, P):
        found = False
        for a in range(2, 2000):
            if pow(a, R - 1, R) != 1:
                return False
            if gcd(pow(a, (R - 1) // q, R) - 1, R) == 1:
                found = True; break
        if not found:
            return False
    return True


primes = sieve(LO, HI)
pset = set(primes)
print("primes in [10^6, 10^7) by own sieve:", len(primes))
seen = set(); bad = []
tot_old = tot_units = tot_cfg = tot_exc = 0; maxnc = 0; maxbits = 0; nR = 0
sdist = {}; gap = {}; ncfull = []; excl = []; maxK = 0; lay_by_s = {}; maxnold = 0; minu = 99; bitsdist = {}
for fn in sys.argv[1:]:
    m = re.fullmatch(r"c_(\d+)_(\d+)\.txt", os.path.basename(fn))
    flo, fhi = int(m.group(1)), int(m.group(2))
    prev = 0; cnt = 0
    for ln in open(fn):
        m = LINE.fullmatch(ln)
        if not m:
            bad.append(("format", ln[:50])); continue
        ell, s, f, nold, nc, R = (int(m.group(i)) for i in range(1, 7))
        cnt += 1
        if ell <= prev or not flo <= ell < fhi:
            bad.append(("order/interval", ell))
        prev = ell
        if ell in seen:
            bad.append(("duplicate", ell)); continue
        seen.add(ell)
        if ell not in pset:
            bad.append(("not a prime of the range", ell)); continue
        if (s, f) != sf(ell):
            bad.append(("s,f", ell))
        if nold != n1(ell, s):
            bad.append(("nold", ell))
        if not 2 * s <= nc <= nold:
            bad.append(("nc", ell))
        exc = [tuple(int(x) for x in w.split(":")) for w in m.group(7).split()]
        cf = m.group(8).split()
        if len(cf) != nold - nc:
            bad.append(("number of configurations", ell))
        if len({n for n, _ in exc}) != len(exc) or any(not 1 <= n < nc for n, _ in exc):
            bad.append(("exceptional layers", ell))
        for Rr in {R} | {b for _, b in exc}:
            nR += 1
            if not pock(Rr, ell, nc):
                bad.append(("R", ell, Rr))
            if not gmpy2.is_prime(Rr, 5):
                bad.append(("R is_prime", ell, Rr))
            maxbits = max(maxbits, Rr.bit_length())
            bitsdist[Rr.bit_length() // 8 * 8] = bitsdist.get(Rr.bit_length() // 8 * 8, 0) + 1
        for c in cf:
            maxK = max(maxK, int(c.split(":")[2]))
        if cf:
            minu = min(minu, nc + 1 - 2 * s)
        tot_old += nold - 1; tot_units += nc - 1; tot_cfg += len(cf); tot_exc += len(exc)
        maxnc = max(maxnc, nc); maxnold = max(maxnold, nold)
        sdist[s] = sdist.get(s, 0) + 1
        a = lay_by_s.setdefault(s, [0, 0]); a[0] += nc - 1; a[1] += len(cf)
        gap[nc - 2 * s] = gap.get(nc - 2 * s, 0) + 1
        if nc == nold:
            ncfull.append((ell, s, f, nc))
        if exc:
            excl.append((ell, s, f, nc, [n for n, _ in exc]))
    print(f"{os.path.basename(fn)}: {cnt} lines")
missing = [q for q in primes if q not in seen]; extra = [q for q in seen if q not in pset]
print(f"lines {len(seen)}, missing {len(missing)}, unexpected {len(extra)}, problems {len(bad)}")
if bad:
    print("problems:", bad[:20])
print(f"layers n < nold: {tot_old}; unit layers n < nc: {tot_units} ({100*tot_units/tot_old:.2f} %); configurations: {tot_cfg}; "
      f"exceptional entries: {tot_exc}; max nc: {maxnc}; max nold: {maxnold}; primes R, R' checked: {nR}; max bits: {maxbits}; max K: {maxK}; "
      f"min u = n+1-2s over lines with configurations: {minu}")
print("s distribution:", sorted(sdist.items()))
print("per s [unit layers, configurations]:", sorted(lay_by_s.items()))
print("nc - 2s distribution:", sorted(gap.items()))
print("bits of R (lower end of 8-bit classes):", sorted(bitsdist.items()))
print("lines with nc = nold:", ncfull)
print("lines with exceptional layers:", excl)
print("7^s > ell:", [(q, sf(q)) for q in primes if 7 ** sf(q)[0] > q])
print("RESULT", "OK" if not (missing or extra or bad) else "PROBLEMS")
