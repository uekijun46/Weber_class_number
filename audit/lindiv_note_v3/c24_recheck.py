#!/usr/bin/env python3
"""Audit of the note, third draft, item 5: recompute a random sample of the lines of the
p = 5, (s,f) = (2,2) certificate files (lindiv/out/c24*.txt.gz) with the auditor's own code.

Nothing from lindiv/ is imported.  The only thing taken from the generating side is the rule
that fixes zeta (it is part of the certificate format, see the docstring of lindiv/units2.py):
  x = 2, 3, ... is the first integer such that z = x^((R-1)/5^top) has exact order 5^top,
  and zeta = z^(5^(top-n-1)) for layer n.

For each chosen line (ell, s, f, top, R, [n:R2 ...]) we check
  (a) ell is prime, ell = 24 mod 25, ell != 124 mod 125, s = 2, f = 2 (from the definitions);
  (b) top = n_5(ell) = least n >= 2s with 8 ell^2 5^(n+1) <= (5^(n-s+1) - 4)^2 (exact integers);
  (c) every R used satisfies R = 1 mod 2 ell 5^top, (2 ell 5^top)^2 > R, and a Pocklington witness exists;
  (d) for every layer 1 <= n < top, the gcd condition of Lemma 2.2 (note, 3rd draft) with that R and zeta.

Two independent ways of deciding (d):
  method S ("shift"): with u_j = (tau^j eta_n mod r)^((R-1)/ell) in mu_ell(F_R), and for each irreducible
     factor P_i of Phi_{5^r} mod ell, q_i = (X^{5^r}-1)/P_i = sum a_ij X^j:
     P_i divides sum_j d_j X^{-j}  <=>  prod_j u_{j+k}^{a_ij} = 1 for every k  (no discrete logs).
     The gcd condition holds  <=>  for every i some k gives a product != 1.
  method D ("dlog"): literal discrete logs d_j (baby-step giant-step), then gcd(sum d_j X^j, Phi_{5^r}) in F_ell[X].
Method S is run on the whole sample; method D on a sub-sample (option --dlog K).

No assert statements: failures are counted and printed.
usage: c24_recheck.py FRACTION SEED [--dlog K] [--part i:m]
"""
import sys, gzip, random, time
from math import isqrt, gcd
from gmpy2 import mpz, powmod, invert, is_prime
from flint import nmod_poly

FILES = ["lindiv/out/c24_0.txt.gz", "lindiv/out/c24_1.txt.gz",
         "lindiv/out/c24x_0.txt.gz", "lindiv/out/c24x_1.txt.gz"]
p = 5


def parse(line):
    t = line.split()
    ell, s, f, top, R = (int(x) for x in t[:5])
    exc = {}
    for w in t[5:]:
        a, b = w.split(":")
        exc[int(a)] = int(b)
    return ell, s, f, top, R, exc


def invariants(ell):
    f = 1
    x = ell % p
    while x != 1:
        x = x * ell % p
        f += 1
    y = pow(ell, f) - 1
    s = 0
    while y % p == 0:
        y //= p
        s += 1
    return s, f


def n5(ell, s):
    n = 2 * s
    while not (8 * ell * ell * p ** (n + 1) <= (p ** (n - s + 1) - 4) ** 2):
        n += 1
    return n


def pocklington(R, F, primes):
    """R - 1 = F * cofactor, F fully factored (primes), F^2 > R."""
    if (R - 1) % F or F * F <= R:
        return False
    for q in primes:
        ok = False
        for a in range(2, 200):
            if powmod(a, R - 1, R) != 1:
                return False
            if gcd(int(powmod(a, (R - 1) // q, R)) - 1, R) == 1:
                ok = True
                break
        if not ok:
            return False
    return True


def zeta_top(R, top):
    R = mpz(R)
    x = 2
    while True:
        z = powmod(x, (R - 1) // p ** top, R)
        if powmod(z, p ** (top - 1), R) != 1:
            return z
        x += 1


def units_u(R, ell, s, n, zeta):
    """u_j = (tau^j eta_n)^((R-1)/ell) mod R for 0 <= j < p^r, tau = sigma^(p^(n-r)), sigma: zeta -> zeta^(p+1)."""
    M = p ** (n + 1)
    r = min(n, s)
    g = p + 1
    Delta = sorted(set(pow(t, p ** n, M) for t in range(1, p)))   # the subgroup of order p-1 of (Z/M)^x
    ex = (R - 1) // ell
    out = []
    for j in range(p ** r):
        c = pow(g, j * p ** (n - r), M)
        num = mpz(1)
        den = mpz(1)
        for d in Delta:
            num = num * (1 - powmod(zeta, g * d * c % M, R)) % R
            den = den * (1 - powmod(zeta, d * c % M, R)) % R
        out.append(powmod(num * invert(den, R) % R, ex, R))
    return out


_fac = {}


def factors(ell, r):
    key = (ell, r)
    if key not in _fac:
        X = nmod_poly([0, 1], ell)
        phi = (X ** (p ** r) - 1) // (X ** (p ** (r - 1)) - 1)
        xm1 = X ** (p ** r) - 1
        out = []
        for P, e in phi.factor()[1]:
            if e != 1:
                raise RuntimeError("repeated factor")
            q = xm1 // P
            out.append([int(c) for c in q.coeffs()])
        _fac[key] = out
    return _fac[key]


def method_S(R, ell, r, u):
    """True iff gcd condition holds; also return the largest k needed."""
    N = p ** r
    kmax = 0
    for a in factors(ell, r):
        found = False
        for k in range(N):
            prod = mpz(1)
            for j, aj in enumerate(a):
                if aj:
                    prod = prod * powmod(u[(j + k) % N], aj, R) % R
            if prod != 1:
                found = True
                kmax = max(kmax, k)
                break
        if not found:
            return False, None
    return True, kmax


class BSGS:
    def __init__(self, R, ell):
        R = mpz(R)
        self.R = R
        self.ell = ell
        x = 2
        while True:
            b = powmod(x, (R - 1) // ell, R)
            if b != 1:
                break
            x += 1
        self.beta = b
        m = isqrt(ell) + 1
        self.m = m
        tab = {}
        cur = mpz(1)
        for i in range(m):
            tab.setdefault(int(cur), i)
            cur = cur * b % R
        self.tab = tab
        self.giant = invert(powmod(b, m, R), R)

    def log(self, y):
        cur = mpz(y)
        for jj in range(self.m + 1):
            i = self.tab.get(int(cur))
            if i is not None:
                return (jj * self.m + i) % self.ell
            cur = cur * self.giant % self.R
        raise RuntimeError("no discrete log")


def method_D(R, ell, r, u, dl):
    d = [dl.log(x) for x in u]
    # check the logs
    for x, e in zip(u, d):
        if powmod(dl.beta, e, R) != x:
            raise RuntimeError("bad log")
    X = nmod_poly([0, 1], ell)
    phi = (X ** (p ** r) - 1) // (X ** (p ** (r - 1)) - 1)
    D = nmod_poly(d, ell)
    return D.gcd(phi).degree() == 0


def main():
    frac = float(sys.argv[1]); seed = int(sys.argv[2])
    kdl = 0; part = None
    a = sys.argv[3:]
    for i, w in enumerate(a):
        if w == "--dlog":
            kdl = int(a[i + 1])
        if w == "--part":
            part = tuple(int(x) for x in a[i + 1].split(":"))
    lines = []
    for fn in FILES:
        with gzip.open(fn, "rt") as fh:
            for ln in fh:
                if ln.strip():
                    lines.append(parse(ln))
    lines.sort()
    nlines = len(lines)
    nlay = sum(L[3] - 1 for L in lines)
    dup = nlines - len(set(L[0] for L in lines))
    print(f"files: {FILES}")
    print(f"total lines {nlines}, total layers sum(top-1) = {nlay}, duplicate ell: {dup}, "
          f"lines with a second prime: {sum(1 for L in lines if L[5])}")
    rng = random.Random(seed)
    sample = [L for L in lines if rng.random() < frac]
    # always add the lines with a second prime, and the first and last line
    extra = [L for L in lines if L[5]] + [lines[0], lines[-1]]
    for L in extra:
        if L not in sample:
            sample.append(L)
    sample.sort()
    dl_idx = set(rng.sample(range(len(sample)), min(kdl, len(sample)))) if kdl else set()
    for L in extra:
        dl_idx.add(sample.index(L))
    if part:
        keep = [i for i in range(len(sample)) if i % part[1] == part[0]]
        sample = [sample[i] for i in keep]
        dl_idx = set(keep.index(i) for i in dl_idx if i in keep)
    print(f"sample: {len(sample)} lines (fraction {frac}, seed {seed}, part {part}); dlog sub-sample: {len(dl_idx)} lines")
    t0 = time.time()
    bad = []
    nl = nL = nLD = 0
    kmax_all = 0
    k_nonzero = 0
    disagree = 0
    for idx, (ell, s, f, top, R, exc) in enumerate(sample):
        nl += 1
        if not is_prime(ell) or ell % 25 != 24 or ell % 125 == 124:
            bad.append((ell, "class")); continue
        s2, f2 = invariants(ell)
        if (s2, f2) != (2, 2) or (s, f) != (2, 2):
            bad.append((ell, "invariants")); continue
        if top != n5(ell, s):
            bad.append((ell, "top")); continue
        if not (1e6 < ell < 2.2e8):
            bad.append((ell, "range")); continue
        F = 2 * ell * p ** top
        for Rr in set([R] + list(exc.values())):
            if not pocklington(mpz(Rr), F, [2, ell, p]):
                bad.append((ell, "R", Rr))
        if any(not (1 <= n < top) for n in exc):
            bad.append((ell, "exception layer"))
        dl_cache = {}
        for n in range(1, top):
            Rr = mpz(exc.get(n, R))
            zt = zeta_top(Rr, top)
            zeta = powmod(zt, p ** (top - n - 1), Rr)
            if powmod(zeta, p ** (n + 1), Rr) != 1 or powmod(zeta, p ** n, Rr) == 1:
                bad.append((ell, n, "zeta order")); continue
            r = min(n, s)
            u = units_u(Rr, ell, s, n, zeta)
            okS, k = method_S(Rr, ell, r, u)
            nL += 1
            if not okS:
                bad.append((ell, n, int(Rr), "method S fails"))
            else:
                kmax_all = max(kmax_all, k)
                k_nonzero += (k > 0)
            if idx in dl_idx:
                if Rr not in dl_cache:
                    dl_cache[Rr] = BSGS(Rr, ell)
                okD = method_D(Rr, ell, r, u, dl_cache[Rr])
                nLD += 1
                if okD != okS:
                    disagree += 1
                if not okD:
                    bad.append((ell, n, int(Rr), "method D fails"))
        if nl % 500 == 0:
            print(f"  ... {nl}/{len(sample)} lines, {nL} layers, {time.time() - t0:.0f}s", file=sys.stderr, flush=True)
    print(f"lines checked: {nl}; layers checked by method S: {nL}; by method D: {nLD}")
    print(f"method S: layers where k = 0 did not suffice: {k_nonzero}; largest k: {kmax_all}")
    print(f"disagreements S vs D: {disagree}")
    print(f"problems: {len(bad)}")
    for b in bad[:30]:
        print("  ", b)
    print(f"time {time.time() - t0:.0f}s")


if __name__ == "__main__":
    main()
