#!/usr/bin/env python3
"""Explicit non-constancy test (Lemma D') for the primes ell with ell - 1 <= 5^s (5^s - 1).

For such ell the counting argument does not apply, and we check directly that
V(y,h)^(5^s)  (P = 1, zeta = Y) is not constant modulo any irreducible factor of Phi_{5^s} mod ell.
usage: small_ell.py lo hi
"""
import sys
import numpy as np
from flint import nmod_poly
from refl5g import params, phi, to_poly, powmod_poly, automatic, W, V1

p = 5


class Fast:
    def __init__(self, ell, s):
        self.ell = ell; self.s = s; self.ps = ps = p ** s
        inv = np.zeros(ell, dtype=np.int64)
        if ell > 1:
            inv[1] = 1
        for a in range(2, ell):
            inv[a] = (-(ell // a) * int(inv[ell % a])) % ell
        idx = (np.arange(ell, dtype=np.int64) * (ps % ell)) % ell
        self.C = np.concatenate(([0], np.cumsum(inv[idx])))      # C[i] = sum_{i'<i} inv(ps*i')
        self.psinv = pow(ps, -1, ell)

    def W1(self, y, h, e):
        ell, ps = self.ell, self.ps
        top = (ell * ps - 3) // 2 + h
        c = np.arange(min(ps, top + 1), dtype=np.int64)
        cnt = (top - c) // ps + 1
        i0 = ((y + c) % ell) * self.psinv % ell
        full, m = cnt // ell, cnt % ell
        end = i0 + m
        seg = np.where(end <= ell, self.C[np.minimum(end, ell)] - self.C[i0],
                       self.C[ell] - self.C[i0] + self.C[np.maximum(end - ell, 0)])
        val = (full * (int(self.C[ell]) % ell) + seg) % ell
        out = np.zeros(ps, dtype=np.int64)
        np.add.at(out, (e * c) % ps, val)
        return out % ell

    def V1(self, y, h, e):
        ell, ps = self.ell, self.ps
        return (self.W1(y % ell, h, e % ps) + np.roll(self.W1((1 - y) % ell, 1 - h, (-e) % ps), (-e) % ps)) % ell


def nonconstant_fast(ell, s, maxy=None):
    Fa = Fast(ell, s); Phi = phi(ell, s); ps = p ** s
    rem = Phi
    ref = powmod_poly(to_poly(Fa.V1(0, 0, 1), ell), ps, Phi)
    n = 0
    for y in range(ell if maxy is None else min(ell, maxy)):
        for h in (0, 1):
            if (y, h) == (0, 0):
                continue
            z = powmod_poly(to_poly(Fa.V1(y, h, 1), ell), ps, Phi)
            rem = rem.gcd((z - ref) % Phi); n += 1
            if rem.degree() == 0:
                return True, n
    return False, n


if __name__ == "__main__":
    if sys.argv[1] == "selftest":
        for ell in (3, 7, 11, 19, 43, 101, 251):
            s, f = params(ell); Fa = Fast(ell, s)
            ok = all((Fa.W1(y, h, e) == W(ell, s, 1, y, h, e)).all()
                     for y in range(0, ell, max(1, ell // 5)) for h in (0, 1) for e in (1, 2, p ** s - 1))
            ok2 = all((Fa.V1(y, h, 1) == V1(ell, s, y, h, 1)).all() for y in (0, 1, ell - 1) for h in (0, 1))
            print(ell, s, "fast W agrees" if ok and ok2 else "MISMATCH")
        raise SystemExit
    from sympy import primerange
    lo, hi = int(sys.argv[1]), int(sys.argv[2])
    cnt = 0
    for ell in primerange(max(3, lo), hi):
        if ell == p:
            continue
        s, f = params(ell)
        if automatic(ell, s):
            continue
        ok, n = nonconstant_fast(ell, s)
        cnt += 1
        print(f"{ell} s={s} f={f} {'ok' if ok else 'FAIL'} pairs_used={n}", flush=True)
    print(f"# primes tested in [{lo},{hi}): {cnt}")
