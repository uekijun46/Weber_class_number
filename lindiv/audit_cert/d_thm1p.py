#!/usr/bin/env python3
"""Audit (docs/audit_cert.md), part d: the hypothesis of Theorem 1 of lindiv/README.md.

Theorem 1 (n >= n0(ell)) assumes ell - 1 > 5^s (5^s - 1).  For the other primes README.md has Theorem 1':
the conclusion holds if V_1(., .; 1)^(5^s) is not constant modulo any irreducible factor of Phi_{5^s} mod ell,
where, in A = F_ell[Y]/(Y^(5^s) - 1), U = (ell 5^s - 3)/2,
    W_1(y, h, e) = sum_{0 <= u <= U + h, y + u != 0 mod ell} Y^(e u) / (y + u),
    V_1(y, h; e) = W_1(y, h, e) + Y^(-e) W_1(1 - y, 1 - h, -e).
This script decides that condition with an own implementation (nothing of the repository is imported):
gcd over the pairs (y, h) != (0, 0), taken in the order (0,1), (1,0), (1,1), ..., of
V_1(y, h; 1)^(5^s) - V_1(0, 0; 1)^(5^s) with Phi_{5^s}; "ok" when the gcd becomes 1.

W_1: the coefficient of Y^(e c) collects u = c + 5^s i, 0 <= i < cnt_c; 1/(y + c + 5^s i) = 5^(-s) / (i0 + i),
i0 = (y + c) 5^(-s) mod ell, so it is 5^(-s) (H[i0 + m] - H[i0]) with H the prefix sums of the table of inverses
written twice (inverse of 0 := 0, which is the omission of the terms y + u = 0), m = cnt_c mod ell (a full period
contributes sum_{a != 0} 1/a = 0).  All integer arithmetic, no floating point.

usage: d_thm1p.py selftest
       d_thm1p.py run i m FILE...     (lines of out5c/c_*.txt with ell - 1 <= 5^s (5^s - 1), index i mod m)
"""
import sys, time
import numpy as np
from flint import nmod_poly


def s_f(ell):
    f = next(k for k in (1, 2, 4) if pow(ell, k, 5) == 1)
    s = 0
    x = ell ** f - 1
    while x % 5 == 0:
        x //= 5
        s += 1
    return s, f


def inverse_table(ell):
    # primitive root from the factorisation of ell - 1 (trial division), powers by doubling, inv[g^k] = g^(-k)
    m = ell - 1; qs = []
    q = 2
    while q * q <= m:
        if m % q == 0:
            qs.append(q)
            while m % q == 0:
                m //= q
        q += 1
    if m > 1:
        qs.append(m)
    g = 2
    while any(pow(g, (ell - 1) // q, ell) == 1 for q in qs):
        g += 1
    pw = np.array([1], dtype=np.int64)
    while len(pw) < ell - 1:
        pw = np.concatenate((pw, pw * pow(g, len(pw), ell) % ell))
    pw = pw[:ell - 1]
    inv = np.zeros(ell, dtype=np.int64)
    inv[pw] = np.concatenate((pw[:1], pw[:0:-1]))
    a = np.arange(1, ell, dtype=np.int64)
    if not bool(np.all(a * inv[1:] % ell == 1)):
        raise RuntimeError("inverse table")
    return inv


class Ring:
    def __init__(self, ell, s):
        self.ell = ell; self.s = s; self.ps = 5 ** s
        inv = inverse_table(ell)
        self.H = np.concatenate(([0], np.cumsum(np.concatenate((inv, inv)))))      # H[k] = sum_{a < k} inv[a mod ell]
        self.psinv = pow(self.ps, -1, ell)
        self.U = (ell * self.ps - 3) // 2

    def W(self, y, h, e):
        ell, ps = self.ell, self.ps
        top = self.U + h
        c = np.arange(min(ps, top + 1), dtype=np.int64)
        cnt = (top - c) // ps + 1
        m = cnt % ell
        i0 = (y + c) % ell * self.psinv % ell
        val = (self.H[i0 + m] - self.H[i0]) % ell * self.psinv % ell
        out = np.zeros(ps, dtype=np.int64)
        np.add.at(out, c * (e % ps) % ps, val)
        return out % ell

    def V(self, y, h):
        ell = self.ell
        return (self.W(y % ell, h, 1) + np.roll(self.W((1 - y) % ell, 1 - h, -1), -1)) % ell


def W_def(ell, s, y, h, e):
    ps = 5 ** s
    out = [0] * ps
    for u in range((ell * ps - 3) // 2 + h + 1):
        if (y + u) % ell:
            out[e * u % ps] = (out[e * u % ps] + pow(y + u, -1, ell)) % ell
    return out


def phi(ell, s):
    ps = 5 ** s
    big = nmod_poly([ell - 1] + [0] * (ps - 1) + [1], ell)
    low = nmod_poly([ell - 1] + [0] * (ps // 5 - 1) + [1], ell)
    q = big // low
    if q * low != big:
        raise RuntimeError("Phi")
    return q


def nonconstant(ell, s, maxpairs=40):
    Rg = Ring(ell, s); Phi = phi(ell, s); ps = 5 ** s
    def z(y, h):
        return nmod_poly([int(x) for x in Rg.V(y, h)], ell).pow_mod(ps, Phi)
    ref = z(0, 0)
    g = Phi
    used = 0
    for y in range(ell):
        for h in (0, 1):
            if (y, h) == (0, 0):
                continue
            g = g.gcd((z(y, h) - ref) % Phi); used += 1
            if g.degree() == 0:
                return True, used
            if used >= maxpairs:
                return False, used
    return False, used


if __name__ == "__main__":
    if sys.argv[1] == "selftest":
        bad = 0; n = 0
        for ell in (3, 7, 11, 13, 19, 31, 43, 101, 251, 443, 1249):
            s, f = s_f(ell)
            if 5 ** s * ell > 4 * 10 ** 5:
                continue
            Rg = Ring(ell, s); ps = 5 ** s
            for y in sorted({0, 1, 2, ell // 2, (ell + 1) // 2, ell - 1}):
                for h in (0, 1):
                    for e in (1, -1):
                        n += 1
                        if list(Rg.W(y, h, e)) != W_def(ell, s, y, h, e % ps):
                            bad += 1
                    # remark C1 of README.md: V_1 = 2 W_1
                    n += 1
                    if list(Rg.V(y, h)) != [2 * x % ell for x in W_def(ell, s, y, h, 1)]:
                        bad += 1
                # Lemma D: V_1(y,1;1) - V_1(y,0;1) = 2 Y^(-(U+2)) / (y - 1/2) for y != 1/2, 0 for y = 1/2
                dlt = (Rg.V(y, 1) - Rg.V(y, 0)) % ell
                exp = np.zeros(ps, dtype=np.int64)
                if (2 * y - 1) % ell:
                    exp[(-(Rg.U + 2)) % ps] = 2 * pow((y - pow(2, -1, ell)) % ell, -1, ell) % ell
                n += 1
                if list(dlt) != list(exp):
                    bad += 1
            print(f"ell={ell} s={s} f={f}: Theorem 1' test: {nonconstant(ell, s)}")
        print(f"selftest: {n} comparisons with the definition / Lemma D / V = 2W, mismatches {bad}")
        raise SystemExit
    i0, mod = int(sys.argv[2]), int(sys.argv[3])
    todo = []
    for fn in sys.argv[4:]:
        for ln in open(fn):
            t = ln.split(None, 3)
            ell, s, f = int(t[0]), int(t[1]), int(t[2])
            if ell - 1 <= 5 ** s * (5 ** s - 1):
                todo.append((ell, s, f))
    t0 = time.time(); nok = 0; n = 0
    for idx, (ell, s, f) in enumerate(todo):
        if idx % mod != i0:
            continue
        if (s, f) != s_f(ell):
            print(f"{ell} PARAMETERS", flush=True); continue
        ok, used = nonconstant(ell, s)
        n += 1; nok += ok
        print(f"{ell} s={s} f={f} {'ok' if ok else 'FAIL'} pairs_used={used}", flush=True)
    print(f"# part {i0}/{mod}: primes with ell - 1 <= 5^s(5^s - 1) in the files: {len(todo)}; tested here {n}; ok {nok}; time {time.time() - t0:.0f} s")
