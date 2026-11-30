#!/usr/bin/env python3
"""Audit (docs/audit_cert.md), part a: every line of out5c/c_*.txt, own implementation.

Imports nothing of the repository.  For p = 5 and the nine files:
  - own sieve of the primes in [10^6, 10^7); the set of ell of the lines must be exactly this set, each once,
    in increasing order, each file holding exactly the primes of its interval;
  - strict format of the line (regular expression);
  - s, f from the definition; nold = least n >= 2s with 8 ell^2 5^(n+1) <= (5^(n-s+1) - 4)^2;
  - 2s <= nc <= nold; number of configurations = nold - nc;
  - R and every R' are = 1 mod 2 ell 5^nc, and prime (own Pocklington test; gmpy2.is_prime as a second opinion);
  - exceptional layers distinct, in [1, nc);
  - counts for section 7 of README_cauchy.md;
  - writes the lines in the form "ell s f nc R [n:R' ...]" (to compare with cert_check.py --view).
usage: a_lines.py OUT5C_DIR VIEW_DIR
"""
import sys, re, os
from collections import Counter
import numpy as np
from gmpy2 import mpz, powmod, gcd, is_prime

P = 5
LINE = re.compile(r"^[1-9][0-9]*( [1-9][0-9]*){5}( [1-9][0-9]*:[1-9][0-9]*)* \|( -?[1-9][0-9]*:(0|[1-9][0-9]*):[1-9][0-9]*)*$")


def sieve(lo, hi):
    a = np.ones(hi, dtype=bool)
    a[:2] = False
    i = 2
    while i * i < hi:
        if a[i]:
            a[i * i::i] = False
        i += 1
    return [int(x) for x in np.nonzero(a[lo:])[0] + lo]


def s_f(ell):
    f = next(k for k in (1, 2, 4) if pow(ell, k, 5) == 1)
    s = 0
    x = ell ** f - 1
    while x % 5 == 0:
        x //= 5
        s += 1
    return s, f


def n_old(ell, s):
    n = 2 * s
    while 8 * ell * ell * 5 ** (n + 1) > (5 ** (n - s + 1) - 4) ** 2:
        n += 1
    return n


def pock(R, ell, e):
    """R - 1 = F m, F = 2 ell 5^e, 0 < m < F (so R < F^2); for each prime q | F a witness a."""
    F = 2 * ell * 5 ** e
    if R <= 1 or (R - 1) % F:
        return "congruence"
    m = (R - 1) // F
    if not 0 < m < F:
        return "cofactor too large"
    R = mpz(R)
    for q in (2, ell, 5):
        done = False
        for a in range(2, 2000):       # (a first run with 15 small primes only left 18 values of R without a witness for q = 2)
            if powmod(a, R - 1, R) != 1:
                return "Fermat fails"
            if gcd(powmod(a, (R - 1) // q, R) - 1, R) == 1:
                done = True
                break
        if not done:
            return "no witness"
    return None


def main():
    d, viewdir = sys.argv[1], sys.argv[2]
    primes = sieve(10 ** 6, 10 ** 7)
    pset = set(primes)
    print(f"own sieve: {len(primes)} primes in [10^6, 10^7) (all odd, none equal to 5)")
    seen = []
    problems = []
    st = Counter()
    dist_nc = Counter(); dist_s = Counter(); dist_sf = Counter(); small = Counter(); dist_K = Counter()
    exc_lines = []
    maxR = 0; maxnc = 0; neg_d = 0; minu = 99
    for k in range(1, 10):
        lo, hi = k * 10 ** 6, (k + 1) * 10 ** 6
        fn = os.path.join(d, f"c_{lo}_{hi}.txt")
        vf = open(os.path.join(viewdir, f"view_own_{lo}.txt"), "w")
        prev = 0
        nl = 0
        with open(fn, "rb") as fh:
            raw = fh.read()
        if not raw.endswith(b"\n") or b"\r" in raw or b"\n\n" in raw:
            problems.append(("file shape", fn))
        for ln in raw.decode("ascii").split("\n")[:-1]:
            nl += 1
            if not LINE.match(ln):
                problems.append(("format", fn, nl)); continue
            head, tail = ln.split(" |")
            t = head.split()
            ell, s, f, nold, nc, R = (int(x) for x in t[:6])
            exc = [tuple(int(x) for x in w.split(":")) for w in t[6:]]
            cfgs = [tuple(int(x) for x in w.split(":")) for w in tail.split()]
            if not lo <= ell < hi or ell <= prev:
                problems.append(("order or interval", ell))
            prev = ell
            seen.append(ell)
            if ell not in pset:
                problems.append(("not a prime of the range", ell)); continue
            if (s, f) != s_f(ell):
                problems.append(("s, f", ell))
            if nold != n_old(ell, s):
                problems.append(("nold", ell))
            if not 2 * s <= nc <= nold:
                problems.append(("nc", ell))
            if len(cfgs) != nold - nc:
                problems.append(("number of configurations", ell))
            ns = [n for n, _ in exc]
            if len(set(ns)) != len(ns) or any(not 1 <= n < nc for n in ns):
                problems.append(("exceptional layers", ell))
            for Rr in {R} | {b for _, b in exc}:
                r = pock(Rr, ell, nc)
                if r:
                    problems.append(("R: " + r, ell, Rr))
                if not is_prime(Rr):
                    problems.append(("R: gmpy2.is_prime says composite", ell, Rr))
                maxR = max(maxR, Rr)
            if any(b == R for _, b in exc):
                problems.append(("exceptional prime equal to R", ell))
            st["primes"] += 1; st["layers_old"] += nold - 1; st["layers_units"] += nc - 1
            st["cfg"] += len(cfgs); st["exc"] += len(exc)
            st["nc_eq_nold"] += (nc == nold)
            maxnc = max(maxnc, nc)
            dist_nc[nc - 2 * s] += 1; dist_s[s] += 1; dist_sf[(s, f)] += 1
            if ell - 1 <= 5 ** s * (5 ** s - 1):
                small[s] += 1
            for dd, rho, K in cfgs:
                neg_d += dd < 0
                dist_K[K] += 1
            minu = min(minu, nc + 1 - 2 * s)
            if exc:
                exc_lines.append((ell, s, f, nold, nc, exc))
            vf.write(" ".join([str(ell), str(s), str(f), str(nc), str(R)] + [f"{a}:{b}" for a, b in exc]) + "\n")
        vf.close()
        print(f"file {fn}: {nl} lines")
    missing = sorted(pset - set(seen)); extra = [q for q in seen if q not in pset]
    dup = len(seen) - len(set(seen))
    print(f"lines {len(seen)}, missing {len(missing)}, not expected {len(extra)}, duplicates {dup}, problems {len(problems)}")
    if problems:
        print("first problems:", problems[:10])
    print("counts:", dict(st))
    print(f"ratio layers_units / layers_old = {st['layers_units']}/{st['layers_old']}; 1000 * ratio (floor) = {1000 * st['layers_units'] // st['layers_old']}")
    print("max nc", maxnc, "; max bits of R", maxR.bit_length(), "; least u = nc + 1 - 2s over the lines:", minu, "; negative d:", neg_d)
    print("nc - 2s:", sorted(dist_nc.items()))
    print("s:", sorted(dist_s.items()))
    print("(s, f):", sorted(dist_sf.items()))
    print("primes with ell - 1 <= 5^s (5^s - 1) (hypothesis of Theorem 1 of README.md fails), by s:", sorted(small.items()), "total", sum(small.values()))
    print("K:", sorted(dist_K.items())[:12], "... largest K", max(dist_K))
    print("lines with exceptional layers:", len(exc_lines))
    for e in exc_lines:
        print("  ", e)
    print("RESULT:", "no problem found" if not (problems or missing or extra or dup) else "PROBLEMS")


main()
