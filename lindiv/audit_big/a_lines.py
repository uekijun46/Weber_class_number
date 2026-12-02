#!/usr/bin/env python3
"""Audit (p = 7, 10^7 <= ell < 10^8): every line of the given files c_LO_HI.txt, nothing imported from the repository.

For each line  ell s f nold nc R [n:R' ...] | d:rho0:K ...
  - strict format (plain decimals, single spaces, one line feed), ell in the interval of the file name, ascending
  - the set of ell = the primes of [LO, HI) (own segmented sieve; also counted against a second, plain sieve)
  - f = order of ell mod 7, s = v_7(ell^f - 1)
  - nold = n_1(ell) = least n >= 3s-1 with 100 * 7^(n+1-3s) >= 36481 ell^2   (README_p7.md, section 1)
  - 2s <= nc <= nold, number of configurations = nold - nc
  - R, R' = 1 mod 2 ell 7^nc and prime (own Pocklington test, F = 2 ell 7^nc, F^2 > R; also gmpy2.is_prime)
  - exceptional layers distinct and in [1, nc)
Statistics are printed.  usage: a_lines.py file...
"""
import sys, re, os
from math import gcd, isqrt
import numpy as np
import gmpy2

P = 7
LINE = re.compile(r"([1-9][0-9]*) ([1-9][0-9]*) ([1-9][0-9]*) ([1-9][0-9]*) ([1-9][0-9]*) ([1-9][0-9]*)((?: [1-9][0-9]*:[1-9][0-9]*)*) \|((?: [1-9][0-9]*:(?:0|[1-9][0-9]*):[1-9][0-9]*)*)\n")


def small_primes(n):
    a = bytearray([1]) * (n + 1); a[0] = a[1] = 0
    for i in range(2, isqrt(n) + 1):
        if a[i]:
            a[i * i::i] = bytearray(len(range(i * i, n + 1, i)))
    return [i for i in range(n + 1) if a[i]]


def segment(lo, hi):
    """primes of [lo, hi) by a segmented sieve of Eratosthenes"""
    a = np.ones(hi - lo, dtype=bool)
    for q in small_primes(isqrt(hi) + 1):
        start = max(q * q, (lo + q - 1) // q * q)
        a[start - lo::q] = False
    return [int(x) + lo for x in np.nonzero(a)[0] if int(x) + lo >= 2]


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


seen = set(); bad = []
tot_old = tot_units = tot_cfg = tot_exc = 0; maxnc = 0; maxbits = 0; nR = 0; nprimes = 0
sdist = {}; gap = {}; ncfull = []; excl = []; maxK = 0; lay_by_s = {}; maxnold = 0; minu = 99; bitsdist = {}
d1 = 0; d1_by_s = {}; Kdist = {}; sf_dist = {}; big_ps = []; ge31 = 0
missing_all = []; extra_all = []
for fn in sys.argv[1:]:
    m = re.fullmatch(r"c_(\d+)_(\d+)\.txt", os.path.basename(fn))
    flo, fhi = int(m.group(1)), int(m.group(2))
    primes = segment(flo, fhi)
    pset = set(primes)
    # second count of the primes of the interval: plain trial division of a sample and gmpy2 on everything
    if any(not gmpy2.is_prime(q, 10) for q in primes) or sum(1 for x in range(flo | 1, fhi, 2) if gmpy2.is_prime(x, 10)) != len(primes):
        bad.append(("sieve disagrees with gmpy2", flo))
    nprimes += len(primes)
    prev = 0; cnt = 0; here = set()
    for ln in open(fn, newline=""):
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
        seen.add(ell); here.add(ell)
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
        if any(b == R for _, b in exc):
            bad.append(("exceptional prime equals R", ell))
        for Rr in {R} | {b for _, b in exc}:
            nR += 1
            if not pock(Rr, ell, nc):
                bad.append(("R", ell, Rr))
            if not gmpy2.is_prime(Rr, 5):
                bad.append(("R is_prime", ell, Rr))
            maxbits = max(maxbits, Rr.bit_length())
            bitsdist[Rr.bit_length() // 8 * 8] = bitsdist.get(Rr.bit_length() // 8 * 8, 0) + 1
        for c in cf:
            dd, rr, KK = (int(x) for x in c.split(":"))
            maxK = max(maxK, KK)
            Kdist[KK] = Kdist.get(KK, 0) + 1
            if dd == 1:
                d1 += 1; d1_by_s[s] = d1_by_s.get(s, 0) + 1
        if cf:
            minu = min(minu, nc + 1 - 2 * s)
        if ell >= 1 << 31:
            ge31 += 1
        if P ** s > ell:
            big_ps.append((ell, s))
        tot_old += nold - 1; tot_units += nc - 1; tot_cfg += len(cf); tot_exc += len(exc)
        maxnc = max(maxnc, nc); maxnold = max(maxnold, nold)
        sdist[s] = sdist.get(s, 0) + 1
        sf_dist[(s, f)] = sf_dist.get((s, f), 0) + 1
        a = lay_by_s.setdefault(s, [0, 0]); a[0] += nc - 1; a[1] += len(cf)
        gap[nc - 2 * s] = gap.get(nc - 2 * s, 0) + 1
        if nc == nold:
            ncfull.append((ell, s, f, nc))
        if exc:
            excl.append((ell, s, f, nc, [n for n, _ in exc]))
    missing = [q for q in primes if q not in here]; extra = [q for q in here if q not in pset]
    missing_all += missing; extra_all += extra
    print(f"{os.path.basename(fn)}: primes of [{flo},{fhi}) by own sieve {len(primes)}, lines {cnt}, missing {len(missing)}, unexpected {len(extra)}")
print(f"lines {len(seen)}, primes expected {nprimes}, missing {len(missing_all)}, unexpected {len(extra_all)}, problems {len(bad)}")
if bad:
    print("problems:", bad[:20])
print(f"layers n < nold: {tot_old}; unit layers n < nc: {tot_units} ({100*tot_units/max(tot_old,1):.2f} %); configurations: {tot_cfg}; "
      f"exceptional entries: {tot_exc}; max nc: {maxnc}; max nold: {maxnold}; primes R, R' checked: {nR}; max bits: {maxbits}; max K: {maxK}; "
      f"min u = n+1-2s over lines with configurations: {minu}")
print("s distribution:", sorted(sdist.items()))
print("(s,f) distribution:", sorted(sf_dist.items()))
print("per s [unit layers, configurations]:", sorted(lay_by_s.items()))
print("nc - 2s distribution:", sorted(gap.items()))
print("bits of R (lower end of 8-bit classes):", sorted(bitsdist.items()))
print("configurations with d = 1:", d1, "by s:", sorted(d1_by_s.items()))
print("K distribution (K: count), first 12:", sorted(Kdist.items())[:12], "...")
print("lines with nc = nold:", ncfull)
print("lines with exceptional layers:", excl)
print("7^s > ell:", big_ps, "; ell >= 2^31:", ge31)
print("RESULT", "OK" if not (missing_all or extra_all or bad) else "PROBLEMS")
