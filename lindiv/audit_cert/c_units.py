#!/usr/bin/env python3
"""Audit (docs/audit_cert.md), part c: the unit condition (Lemma U of lindiv/README.md) for the layers
1 <= n < nc of the lines of out5c/c_*.txt, own implementation, p = 5.  Imports nothing of the repository
(neither units3.py nor audit_p7/cert.py).  Input: lines in the ORIGINAL format
    ell s f nold nc R [n:R' ...] | ...
so the conversion by cert_check.py --view is not used.

zeta (rule of the certificates with nc as the bound): x = 2, 3, ... first with z = x^((R-1)/5^nc) of exact order
5^nc; layer n uses zeta = z^(5^(nc-n-1)); its order 5^(n+1) is checked.
r = min(n, s), tau = 6^(5^(n-r)) mod 5^(n+1), eta_j = prod_{delta in mu_4} (1 - zeta^(6 delta tau^j)) /
(1 - zeta^(delta tau^j)), w_j = eta_j^((R-1)/ell) = omega^(d_j)   (0 <= j < 5^r).
Lemma U needs gcd(sum_j d_j X^j, Phi_{5^r}) = 1 in F_ell[X].  Three ways to decide this are implemented:

  resid : no discrete logarithm.  Phi_{5^r} = prod P_i mod ell (FLINT; verified here: the product is Phi, every
          P_i has degree ord(ell mod 5^r), so every P_i is irreducible).  With X^j = sum_m c_ijm X^m mod P_i:
              P_i does not divide sum d_j X^j   <=>   for some m < deg P_i:  prod_j w_j^(c_ijm) != 1.
          The layer passes iff this holds for every i.  (Exactly the gcd condition, for the polynomial
          sum d_j X^j itself; different from the cofactor / shift form of units3.py and audit_p7/cert.py.)
  bsgs  : d_j by baby steps and giant steps (own), gcd by FLINT.
  table : d_j from the full table of the powers of omega (ell entries), gcd by a Euclidean algorithm written here
          in plain Python.
eta_j is computed by eta_fast (uses mu_4 = {1, w, -1, -w}:  eta = ((1-a^6)(1-b^6)/((1-a)(1-b)))^2 / (ab)^5,
a = zeta^(tau^j), b = a^w); mode "plain" recomputes every eta_j from the displayed product and compares.

usage: c_units.py MODE FILE [i m]      MODE = resid | bsgs | table | resid+bsgs | resid+plain | bsgs+plain | table+resid
       (lines whose index in FILE is i mod m)
"""
import sys, time
from math import isqrt
from gmpy2 import mpz, powmod, invert
from flint import nmod_poly


def teich2(M):
    x = 2
    while (x * x + 1) % M:
        x = (x - (x * x + 1) * pow(2 * x, -1, M)) % M
    return x


def zeta_rule(R, nc):
    x = 2
    while True:
        z = powmod(x, (R - 1) // 5 ** nc, R)
        if powmod(z, 5 ** (nc - 1), R) != 1:
            if powmod(z, 5 ** nc, R) != 1:
                raise RuntimeError("R is not prime?")
            return z
        x += 1


def eta_plain(R, n, r, zeta):
    M = 5 ** (n + 1)
    w = teich2(M)
    mu4 = [1, w, M - 1, M - w]
    tau = pow(6, 5 ** (n - r), M)
    out = []
    t = 1
    for j in range(5 ** r):
        num = den = mpz(1)
        for dl in mu4:
            num = num * (1 - powmod(zeta, 6 * dl * t % M, R)) % R
            den = den * (1 - powmod(zeta, dl * t % M, R)) % R
        out.append(num * invert(den, R) % R)
        t = t * tau % M
    return out


def eta_fast(R, n, r, zeta):
    M = 5 ** (n + 1)
    w = teich2(M)
    tau = pow(6, 5 ** (n - r), M)
    out = []
    a = zeta
    for j in range(5 ** r):
        b = powmod(a, w, R)
        ab = a * b % R
        x = (1 - powmod(a, 6, R)) * (1 - powmod(b, 6, R)) % R
        y = (1 - a) * (1 - b) % R
        q = x * invert(y, R) % R
        out.append(q * q * invert(powmod(ab, 5, R), R) % R)
        a = powmod(a, tau, R)
    if a != zeta:
        raise RuntimeError("tau^(5^r) != 1")
    return out


_fc = {}


def factors(ell, r):
    """[(P_i, rows)] with rows[m][j] = coefficient of X^m in X^j mod P_i (rows are built on demand)"""
    key = (ell, r)
    if key not in _fc:
        if len(_fc) > 20:
            _fc.clear()
        D = 5 ** r
        big = nmod_poly([ell - 1] + [0] * (D - 1) + [1], ell)
        low = nmod_poly([ell - 1] + [0] * (D // 5 - 1) + [1], ell)
        phi = big // low
        if phi * low != big:
            raise RuntimeError("Phi")
        od = 1
        while pow(ell, od, D) != 1:
            od += 1
        c, fs = phi.factor()
        prod = nmod_poly([1], ell)
        for P, e in fs:
            if e != 1 or P.degree() != od or int(P[od]) != 1:
                raise RuntimeError("factor")
            prod = prod * P
        if prod != phi or len(fs) * od != 4 * D // 5:
            raise RuntimeError("factorisation")
        res = []
        X = nmod_poly([0, 1], ell)
        for P, e in fs:
            cur = nmod_poly([1], ell)
            col = []
            for j in range(D):
                col.append([int(cur[m]) for m in range(od)])
                cur = cur * X % P
            if cur != nmod_poly([1], ell):
                raise RuntimeError("X^D != 1 mod P")
            res.append(col)
        _fc[key] = (res, od, phi)
    return _fc[key]


def test_resid(R, ell, r, w):
    res, od, phi = factors(ell, r)
    later = 0
    for col in res:
        ok = False
        for m in range(od):
            v = mpz(1)
            for j, wj in enumerate(w):
                c = col[j][m]
                if c:
                    v = v * powmod(wj, c, R) % R
            if v != 1:
                ok = True
                later += (m > 0)
                break
        if not ok:
            return False, later
    return True, later


class BSGS:
    def __init__(self, R, ell, count, full=False):
        self.R = R; self.ell = ell
        y = 2
        while powmod(y, (R - 1) // ell, R) == 1:
            y += 1
        self.om = om = powmod(y, (R - 1) // ell, R)
        if powmod(om, ell, R) != 1:
            raise RuntimeError("omega")
        self.m = m = ell if full else min(ell, isqrt(ell * max(count, 1)) + 1)
        tab = {}
        v = mpz(1)
        for i in range(m):
            tab[int(v)] = i
            v = v * om % R
        if len(tab) != m:
            raise RuntimeError("table")
        self.tab = tab
        self.step = invert(powmod(om, m, R), R)

    def log(self, h):
        v = h
        for q in range(self.ell // self.m + 2):
            i = self.tab.get(int(v))
            if i is not None:
                d = (q * self.m + i) % self.ell
                return d
            v = v * self.step % self.R
        raise RuntimeError("not in the subgroup of order ell")


def phi_coeffs(r):
    D = 5 ** r; c = [0] * (4 * D // 5 + 1)
    for k in range(5):
        c[k * D // 5] = 1
    return c


def gcd_plain(a, b, ell):
    """degree of gcd of two coefficient lists over F_ell (plain Euclid); -1 if both are zero"""
    def trim(x):
        while x and x[-1] % ell == 0:
            x.pop()
        return x
    a = trim([x % ell for x in a]); b = trim([x % ell for x in b])
    while b:
        inv = pow(b[-1], -1, ell)
        while len(a) >= len(b):
            q = a[-1] * inv % ell
            sh = len(a) - len(b)
            for i, x in enumerate(b):
                a[sh + i] = (a[sh + i] - q * x) % ell
            trim(a)
        a, b = b, a
    return len(a) - 1


def parse(ln):
    head, tail = ln.split(" |")
    t = head.split()
    ell, s, f, nold, nc, R = (int(x) for x in t[:6])
    exc = {}
    for wd in t[6:]:
        a, b = wd.split(":")
        exc[int(a)] = int(b)
    return ell, s, f, nold, nc, R, exc


def main():
    mode = sys.argv[1].split("+"); fn = sys.argv[2]
    i0, mod = (int(sys.argv[3]), int(sys.argv[4])) if len(sys.argv) > 4 else (0, 1)
    t0 = time.time()
    nl = nlay = 0; fails = []; later = 0; mism = 0; by_s = {}; nexc = 0
    for idx, ln in enumerate(open(fn)):
        if idx % mod != i0:
            continue
        ell, s, f, nold, nc, R, exc = parse(ln)
        nl += 1; by_s[s] = by_s.get(s, 0) + 1
        for Rr in sorted({R} | set(exc.values())):
            ns = [n for n in range(1, nc) if exc.get(n, R) == Rr]
            if not ns:
                fails.append((ell, "prime not used", Rr)); continue
            if (Rr - 1) % (2 * ell * 5 ** nc):
                fails.append((ell, "congruence", Rr)); continue
            Rm = mpz(Rr)
            z = zeta_rule(Rm, nc)
            dl = None
            if "bsgs" in mode:
                dl = BSGS(Rm, ell, sum(5 ** min(n, s) for n in ns))
            elif "table" in mode:
                dl = BSGS(Rm, ell, 0, full=True)
            for n in ns:
                nlay += 1; nexc += (n in exc)
                zeta = powmod(z, 5 ** (nc - n - 1), Rm)
                if powmod(zeta, 5 ** (n + 1), Rm) != 1 or powmod(zeta, 5 ** n, Rm) == 1:
                    fails.append((ell, n, "order of zeta")); continue
                r = min(n, s)
                eta = eta_fast(Rm, n, r, zeta)
                if "plain" in mode and eta != eta_plain(Rm, n, r, zeta):
                    mism += 1
                ex = (Rm - 1) // ell
                w = [powmod(e, ex, Rm) for e in eta]
                verdicts = []
                if "resid" in mode:
                    ok, lt = test_resid(Rm, ell, r, w); later += lt
                    verdicts.append(ok)
                if dl is not None:
                    d = [dl.log(x) for x in w]
                    if "table" in mode:
                        verdicts.append(gcd_plain(d, phi_coeffs(r), ell) == 0)
                    else:
                        _, _, phi = factors(ell, r) if "resid" in mode else (None, None, None)
                        if phi is None:
                            D = 5 ** r
                            phi = nmod_poly([ell - 1] + [0] * (D - 1) + [1], ell) // nmod_poly([ell - 1] + [0] * (D // 5 - 1) + [1], ell)
                        Dp = nmod_poly(d, ell)
                        verdicts.append(Dp.gcd(phi).degree() == 0)
                if len(set(verdicts)) != 1:
                    mism += 1
                if not all(verdicts):
                    fails.append((ell, n, Rr, verdicts))
    print(f"mode {'+'.join(mode)} file {fn} part {i0}/{mod}: lines {nl}, layers {nlay} (of them exceptional n:R' {nexc}), "
          f"FAILED {len(fails)}, disagreements between the methods used {mism}, "
          f"lines by s {sorted(by_s.items())}, resid: factors that needed m > 0: {later}, time {time.time() - t0:.0f} s")
    if fails:
        print("first failures:", fails[:10])


if __name__ == "__main__":
    main()
