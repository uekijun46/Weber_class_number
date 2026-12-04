#!/usr/bin/env python3
"""Audit of README_cauchy.md section 9, part A (own code; nothing of the repository is imported).

For p and a decade [10^a, 10^(a+1)) list every prime ell with s(ell) >= t, where p^s || ell^f - 1 (f = order of ell
mod p).  Since (p-1)/f is prime to p, v_p(ell^f - 1) = v_p(ell^(p-1) - 1), so s >= t  <=>  ell^(p-1) = 1 mod p^t
<=>  ell = omega(a) mod p^t for one of the p-1 Teichmueller lifts omega(a) = a^(p^(t-1)) mod p^t (a = 1..p-1).
Every such residue is scanned; primality by python-flint fmpz.is_prime (a proven test for these sizes).
usage: a_counts.py p a t   -> lines "ell s f"  (all primes in the decade with s >= t), sorted
"""
import sys
from flint import fmpz

def sf(p, ell):
    f = 1
    while pow(ell, f, p) != 1:
        f += 1
    x = pow(ell, f) - 1
    s = 0
    while x % p == 0:
        x //= p; s += 1
    return s, f

def scan(p, lo, hi, t):
    m = p ** t
    roots = sorted({pow(a, p ** (t - 1), m) for a in range(1, p)})
    if len(roots) != p - 1 or any(pow(r, p - 1, m) != 1 for r in roots):
        raise SystemExit("roots")
    out = []
    base = lo - lo % m
    for r in roots:
        x = base + r
        if x < lo:
            x += m
        while x < hi:
            if fmpz(x).is_prime():
                s, f = sf(p, x)
                if s < t:
                    raise SystemExit(f"s<t for {x}")
                out.append((x, s, f))
            x += m
    out.sort()
    return out

if __name__ == "__main__":
    p, a, t = (int(v) for v in sys.argv[1:4])
    for ell, s, f in scan(p, 10 ** a, 10 ** (a + 1), t):
        print(ell, s, f)
