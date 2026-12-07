#!/usr/bin/env python3
"""Audit of 2026-12-07 (10^6 <= ell < 10^7, p = 11, 13): structure and unit condition of certificate files.

Written by this auditor from the definitions in README_p11.md section 1 / README_p13.md section 1 and the zeta rule
and the gcd condition of Lemma U as stated in units3.py's docstring and in lindiv/audit_p11/cert11.py,
lindiv/audit_p13/cert13.py (earlier audits).  Nothing of the generator (units2.py, units3.py, units_big.py,
check_complete3.py) or of audit_p7 (h_verify.py, cert.py) is imported.  Checks are if-statements (no assert).

usage:  ucheck.py p lo hi FILE [part:i:m] [maxfull:D]
  struct: the set of ell in FILE is exactly the odd primes != p in [lo, hi) (own sieve); for every line:
          s, f from the definition, n1 from the integer inequality of Theorem 5 / 7, every R (and R') = 1 mod
          2*ell*p^n1, R prime by Pocklington with F = 2*ell*p^n1 (F^2 > R checked), exceptional layers in [1, n1),
          R' != R.
  unit:   for every layer 1 <= n < n1, with the R assigned to it:
          z = x^((R-1)/p^n1) for the first x = 2, 3, ... with z of exact order p^n1; zeta = z^(p^(n1-n-1));
          M = p^(n+1); mu = {a^(p^n) mod M : 1 <= a < p} (Teichmueller, p-1 elements);
          r = min(n, s); tau = (p+1)^(p^(n-r)) mod M (order p^r);  t_j = tau^j (0 <= j < p^r);
          eta(t) = prod_{delta in mu} (1 - zeta^((p+1) delta t)) / (1 - zeta^(delta t))  in F_R;
          d_j = discrete log of eta(t_j)^((R-1)/ell) to a fixed element w of order ell (baby-step giant-step);
          condition: gcd(sum_j d_j X^j, Phi_{p^r}(X)) = 1 in F_ell[X].
  maxfull:D: for a line with p^s > D only the layers 1 <= n <= s+1, n = n1-1 and the exceptional layers are
          recomputed (the cost of a layer is about 2(p-1) p^min(n,s) modular powers); the number of such lines and of
          layers left out is printed.  Without maxfull every layer of every line is recomputed.
  The lines are split with part:i:m (index mod m) for parallel runs; struct is done in every part on its lines,
  completeness only in part 0.
"""
import sys, time
from math import isqrt, gcd
import numpy as np
from gmpy2 import mpz, powmod, invert
from flint import nmod_poly

p, lo, hi = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
fn = sys.argv[4]
part = (0, 1)
maxfull = None
for a in sys.argv[5:]:
    if a.startswith("part:"):
        part = tuple(int(x) for x in a.split(":")[1:])
    elif a.startswith("maxfull:"):
        maxfull = int(a.split(":")[1])
C = {11: 1621, 13: 1573}[p]


def sieve(n):
    b = np.ones(n, dtype=bool); b[:2] = False
    for i in range(2, isqrt(n) + 1):
        if b[i]:
            b[i * i::i] = False
    return np.nonzero(b)[0]


def sf(ell):
    f = 1
    while pow(ell, f, p) != 1:
        f += 1
    v = pow(ell, f) - 1
    s = 0
    while v % p == 0:
        v //= p; s += 1
    return s, f


def n1(ell, s):
    n = 5 * s - 1
    while 10 ** 8 * p ** (n + 1 - 5 * s) < (C * ell) ** 4:
        n += 1
    return n


def pocklington(R, F, qs):
    if R < 3 or (R - 1) % F or F * F <= R:
        return False
    for q in qs:
        for a in range(2, 2000):
            if pow(a, R - 1, R) != 1:
                return False
            if gcd(pow(a, (R - 1) // q, R) - 1, R) == 1:
                break
        else:
            return False
    return True


def phi(r, ell):
    D = p ** r; c = [0] * D
    for k in range(p):
        c[k * (D // p)] = 1
    return nmod_poly(c, ell)


class Dlog:
    def __init__(self, R, ell, nlogs):
        self.R, self.ell = R, ell
        y = 2
        while True:
            w = powmod(y, (R - 1) // ell, R)
            if w != 1:
                break
            y += 1
        if powmod(w, ell, R) != 1:
            raise RuntimeError("order of w")
        self.m = max(1, min(ell, isqrt(ell * max(1, nlogs)) + 1))
        self.tab = {}
        x = mpz(1)
        for i in range(self.m):
            self.tab[int(x)] = i
            x = x * w % R
        self.giant = invert(powmod(w, self.m, R), R)

    def log(self, h):
        x = mpz(h)
        for i in range(self.ell // self.m + 2):
            j = self.tab.get(int(x))
            if j is not None:
                return (i * self.m + j) % self.ell
            x = x * self.giant % self.R
        raise RuntimeError("not in the subgroup of order ell")


def layer_ok(R, ell, s, n, top, z, dl):
    M = p ** (n + 1)
    zeta = powmod(z, p ** (top - n - 1), R)
    if powmod(zeta, p ** n, R) == 1 or powmod(zeta, M, R) != 1:
        raise RuntimeError("order of zeta")
    mu = sorted({pow(a, p ** n, M) for a in range(1, p)})
    if len(mu) != p - 1:
        raise RuntimeError("mu")
    r = min(n, s); D = p ** r
    tau = pow(p + 1, p ** (n - r), M)
    ex = (R - 1) // ell
    d = []
    t = 1
    for j in range(D):
        num = mpz(1); den = mpz(1)
        for de in mu:
            e = de * t % M
            num = num * (1 - powmod(zeta, (p + 1) * e % M, R)) % R
            den = den * (1 - powmod(zeta, e, R)) % R
        if den == 0:
            raise RuntimeError("denominator 0")
        d.append(dl.log(powmod(num * invert(den, R) % R, ex, R)))
        t = t * tau % M
    if t != 1:
        raise RuntimeError("order of tau")
    return nmod_poly(d, ell).gcd(phi(r, ell)).degree() == 0


lines = []
for ln in open(fn):
    t = ln.split()
    if t:
        lines.append(t)
problems = []
if part[0] == 0:
    want = [int(q) for q in sieve(hi) if q >= lo and q != 2 and q != p]
    got = [int(t[0]) for t in lines]
    if sorted(got) != want or len(set(got)) != len(got):
        problems.append(("set of primes", len(want), len(got), len(set(got))))
    print(f"completeness: expected {len(want)}, lines {len(got)}, distinct {len(set(got))}", flush=True)
mine = [t for i, t in enumerate(lines) if i % part[1] == part[0]]
t0 = time.time()
nlay = 0; fails = []; maxbits = 0; nexc = 0; partial_lines = []; skipped = 0
for k, t in enumerate(mine):
    ell, s, f, top, R = (int(x) for x in t[:5])
    exc = {}
    for w in t[5:]:
        a, b = w.split(":"); exc[int(a)] = int(b)
    ss, ff = sf(ell)
    if (s, f) != (ss, ff) or top != n1(ell, ss):
        problems.append(("s f n1", ell)); continue
    F = 2 * ell * p ** top
    for Rr in [R] + list(exc.values()):
        maxbits = max(maxbits, Rr.bit_length())
        if not pocklington(Rr, F, (2, ell, p)):
            problems.append(("R", ell, Rr))
    if any(not (1 <= n < top) or Rr == R for n, Rr in exc.items()):
        problems.append(("exceptional entry", ell))
    nexc += len(exc)
    todo = set(range(1, top))
    if maxfull is not None and p ** s > maxfull:
        todo = {n for n in range(1, top) if n <= s + 1 or n == top - 1 or n in exc}
        partial_lines.append((ell, s, top, sorted(todo)))
        skipped += (top - 1) - len(todo)
    for Rr in sorted(set([R] + list(exc.values()))):
        ns = [n for n in range(1, top) if exc.get(n, R) == Rr]
        if not ns:
            problems.append(("R unused", ell, Rr)); continue
        ns = [n for n in ns if n in todo]
        if not ns:
            continue
        Rm = mpz(Rr)
        x = 2
        while True:
            z = powmod(x, (Rm - 1) // p ** top, Rm)
            if powmod(z, p ** (top - 1), Rm) != 1:
                break
            x += 1
        dl = Dlog(Rm, ell, sum(p ** min(n, s) for n in ns))
        for n in ns:
            nlay += 1
            if not layer_ok(Rm, ell, s, n, top, z, dl):
                fails.append((ell, n))
    if k % 500 == 0:
        print(f"  {k}/{len(mine)} ell={ell} {time.time() - t0:.0f}s", flush=True)
print(f"part {part}: lines {len(mine)}, layers {nlay}, exceptional entries {nexc}, max bits of R {maxbits}, "
      f"unit condition failed {len(fails)} {fails[:5]}, structure problems {len(problems)} {problems[:5]}, "
      f"time {time.time() - t0:.0f}s", flush=True)
print(f"lines with only some layers recomputed (p^s > maxfull): {len(partial_lines)}, layers left out: {skipped}")
for x in partial_lines:
    print("   partial:", x[0], "s =", x[1], "n1 =", x[2], "layers", x[3])
print("RESULT", "OK" if not fails and not problems else "NOT OK")
