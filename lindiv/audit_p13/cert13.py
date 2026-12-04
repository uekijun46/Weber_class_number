#!/usr/bin/env python3
"""Audit (p = 13): independent check of the certificate files lindiv/out13/u_*.txt.

Written by the auditor (adapted from the auditor's own lindiv/audit_p11/cert11.py) from README_p13.md,
README.md section 2 and README_p7.md section 6.  Nothing from the author's programs (units2.py, units3.py,
units_big.py, check_complete3.py, refl_p.py, twopoint13.py) is imported.

usage:
  cert13.py struct FILE...                 structure of all lines (completeness, s, f, n1, R, primality proof)
  cert13.py gcd LISTFILE FILE...           recompute the gcd condition of Lemma U for the ells listed in LISTFILE
                                           (one ell per line), all layers 1 <= n < n1, with the R of the line
  cert13.py layers ELL n1,n2,... FILE...   only the given layers of one line

Line format: ell s f n1 R [n:R' ...]   (R' used for layer n only).
zeta rule: x = 2,3,... first with z = x^((R-1)/13^n1) of exact order 13^n1; layer n uses zeta = z^(13^(n1-n-1)).
eta_n(t) = prod_{delta in mu_12} (1 - zeta^(14 delta t)) / (1 - zeta^(delta t)),  t_j = tau^j,
tau = 14^(13^(n-r)) mod 13^(n+1), r = min(n, s); d_j = log of eta_n(t_j)^((R-1)/ell) in the subgroup of order ell;
condition: gcd(sum_j d_j X^j, Phi_{13^r}(X)) = 1 in F_ell[X].
Checks are explicit if-statements (no assert).
"""
import sys, time
from math import isqrt, gcd
import numpy as np
from gmpy2 import mpz, powmod, invert
from flint import nmod_poly

P = 13
G = 14


def sieve(n):
    b = np.ones(n, dtype=bool); b[:2] = False
    for i in range(2, isqrt(n) + 1):
        if b[i]:
            b[i * i::i] = False
    return np.nonzero(b)[0]


def sf(ell):
    f = 1; x = ell % P
    while x != 1:
        x = x * ell % P; f += 1
    t = ell ** f - 1; s = 0
    while t % P == 0:
        t //= P; s += 1
    return s, f


def n1(ell, s):
    """least n >= 5s-1 with 10^8 * 13^(n+1-5s) >= 1573^4 ell^4 (integer arithmetic)"""
    e = 0
    rhs = (1573 * ell) ** 4
    while 10 ** 8 * P ** e < rhs:
        e += 1
    return 5 * s - 1 + e


def pocklington_proof(R, F, qs):
    """R - 1 = F * k, qs = all prime factors of F; True iff Pocklington's criterion proves R prime (needs F^2 > R)."""
    if (R - 1) % F or F * F <= R:
        return False
    for q in qs:
        found = False
        for a in range(2, 1000):
            if pow(a, R - 1, R) != 1:
                return False      # composite
            if gcd(pow(a, (R - 1) // q, R) - 1, R) == 1:
                found = True; break
        if not found:
            return False
    return True


def parse(files):
    lines = {}
    dup = []
    for fn in files:
        for ln in open(fn):
            t = ln.split()
            if not t:
                continue
            ell = int(t[0])
            rec = (int(t[1]), int(t[2]), int(t[3]), int(t[4]), {int(w.split(':')[0]): int(w.split(':')[1]) for w in t[5:]})
            if ell in lines:
                dup.append(ell)
            lines[ell] = rec
    return lines, dup


def struct(files):
    lines, dup = parse(files)
    pr = [int(q) for q in sieve(10 ** 6) if q != 2 and q != P]
    want = set(pr)
    missing = [q for q in pr if q not in lines]
    extra = [q for q in lines if q not in want]
    bad = []
    layers = 0; nexc = 0; maxdig = 0; maxn1 = 0; argmax = None; lines_exc = 0
    cnt_s = {}; cnt_sf = {}
    for ell, (s, f, top, R, exc) in lines.items():
        ss, ff = sf(ell)
        if (s, f) != (ss, ff):
            bad.append(('sf', ell))
        if top != n1(ell, ss):
            bad.append(('n1', ell))
        cnt_s[ss] = cnt_s.get(ss, 0) + 1
        cnt_sf[(ss, ff)] = cnt_sf.get((ss, ff), 0) + 1
        F = 2 * ell * P ** top
        for Rr in [R] + list(exc.values()):
            if not pocklington_proof(Rr, F, (2, ell, P)):
                bad.append(('R', ell, Rr))
            maxdig = max(maxdig, len(str(Rr)))
        if any(not (1 <= n < top) for n in exc):
            bad.append(('exc layer', ell))
        if any(Rr == R for Rr in exc.values()):
            bad.append(('exc equals R', ell))
        layers += top - 1; nexc += len(exc)
        lines_exc += 1 if exc else 0
        if top > maxn1:
            maxn1 = top; argmax = ell
    print(f"primes expected {len(pr)}, lines {len(lines)}, duplicates {len(dup)}, missing {len(missing)}, extra {len(extra)}")
    print(f"problems {len(bad)} {bad[:10]}")
    print(f"layers {layers}, lines with exceptions {lines_exc}, exception entries {nexc}, "
          f"max n1 {maxn1} (ell={argmax}), max digits of R {maxdig}")
    print("count by s:", dict(sorted(cnt_s.items())))
    print("count by (s,f):", dict(sorted(cnt_sf.items())))
    print("s>=4 ells:", sorted((v[0], l) for l, v in lines.items() if v[0] >= 4))
    print("lines with exceptions:", sorted((v[0], l, len(v[4])) for l, v in lines.items() if v[4]))


class BSGS:
    def __init__(self, R, ell, nlogs):
        self.R = R; self.ell = ell
        y = 3
        while True:
            w = powmod(y, (R - 1) // ell, R)
            if w != 1:
                break
            y += 1
        if powmod(w, ell, R) != 1:
            raise RuntimeError("w^ell != 1")
        self.m = max(1, min(ell, isqrt(ell * max(1, nlogs)) + 1))
        self.tab = {}
        x = mpz(1)
        for i in range(self.m):
            self.tab[int(x)] = i
            x = x * w % R
        self.step = invert(powmod(w, self.m, R), R)

    def log(self, h):
        x = mpz(h)
        for i in range(self.ell // self.m + 2):
            j = self.tab.get(int(x))
            if j is not None:
                return (i * self.m + j) % self.ell
            x = x * self.step % self.R
        raise RuntimeError("not in subgroup")


def phi(r, ell):
    D = P ** r
    c = [0] * D
    for k in range(P):
        c[k * D // P] = 1
    return nmod_poly(c, ell)


_MU = {}


def mu12(M):
    """the 12 elements of order dividing 12 mod M = 13^(n+1): powers of 2^(13^n) (2 is primitive mod 13)"""
    if M in _MU:
        return _MU[M]
    g = pow(2, M // P, M)
    out = [pow(g, k, M) for k in range(12)]
    if len(set(out)) != 12 or any(pow(a, 12, M) != 1 for a in out):
        raise RuntimeError("mu12")
    _MU[M] = out
    return out


def zeta_top(R, top):
    x = 2
    while True:
        z = powmod(x, (R - 1) // P ** top, R)
        if powmod(z, P ** (top - 1), R) != 1:
            return z
        x += 1


def layer_check(R, ell, s, n, top, z, dl):
    M = P ** (n + 1)
    zeta = powmod(z, P ** (top - n - 1), R)
    if powmod(zeta, M // P, R) == 1 or powmod(zeta, M, R) != 1:
        raise RuntimeError("zeta order")
    r = min(n, s); D = P ** r
    Dl = mu12(M)
    tau = pow(G, P ** (n - r), M)
    ex = (R - 1) // ell
    d = []
    t = 1
    for j in range(D):
        num = mpz(1); den = mpz(1)
        for dl_ in Dl:
            num = num * (1 - powmod(zeta, G * dl_ * t % M, R)) % R
            den = den * (1 - powmod(zeta, dl_ * t % M, R)) % R
        val = powmod(num * invert(den, R) % R, ex, R)
        d.append(dl.log(val))
        t = t * tau % M
    if t != 1:
        raise RuntimeError("tau order")
    return nmod_poly(d, ell).gcd(phi(r, ell)).degree() == 0


def gcdcheck(listfile, files):
    lines, _ = parse(files)
    want = [int(x) for x in open(listfile).read().split()]
    tot_layers = 0; fails = []
    t0 = time.time()
    for ell in want:
        s, f, top, R, exc = lines[ell]
        t1 = time.time()
        bylayer = {n: exc.get(n, R) for n in range(1, top)}
        nf = len(fails)
        for Rr in sorted(set(bylayer.values())):
            ns = [n for n in bylayer if bylayer[n] == Rr]
            Rm = mpz(Rr)
            z = zeta_top(Rm, top)
            dl = BSGS(Rm, ell, sum(P ** min(n, s) for n in ns))
            for n in ns:
                ok = layer_check(Rm, ell, s, n, top, z, dl)
                tot_layers += 1
                if not ok:
                    fails.append((ell, n, Rr))
        print(f"{ell} s={s} n1={top} exc={len(exc)} ok={len(fails) == nf} {time.time() - t1:.2f}s", flush=True)
    print(f"lines {len(want)}, layers {tot_layers}, failures {len(fails)} {fails[:10]}, time {time.time() - t0:.0f}s", flush=True)


def layers_only(ell, ns, files):
    lines, _ = parse(files)
    s, f, top, R, exc = lines[ell]
    t0 = time.time()
    for Rr in sorted(set(exc.get(n, R) for n in ns)):
        sub = [n for n in ns if exc.get(n, R) == Rr]
        Rm = mpz(Rr); z = zeta_top(Rm, top)
        dl = BSGS(Rm, ell, sum(P ** min(n, s) for n in sub))
        for n in sub:
            print(f"{ell} layer {n} R={'exc' if n in exc else 'main'} ok={layer_check(Rm, ell, s, n, top, z, dl)} "
                  f"{time.time() - t0:.0f}s", flush=True)


if __name__ == "__main__":
    if sys.argv[1] == "layers":
        layers_only(int(sys.argv[2]), [int(x) for x in sys.argv[3].split(',')], sys.argv[4:])
    elif sys.argv[1] == "struct":
        struct(sys.argv[2:])
    elif sys.argv[1] == "gcd":
        gcdcheck(sys.argv[2], sys.argv[3:])
