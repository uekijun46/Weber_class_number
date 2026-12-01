#!/usr/bin/env python3
"""Audit (p = 7): the unit condition (Lemma U of lindiv/README.md, section 2, in the form of README_p7.md,
section 2: 5 -> 7, 6 -> g = 8, mu_4 -> mu_6) for the layers 1 <= n < nc of the lines of out7c/c_*.txt.
Own implementation; nothing of the repository is imported.  Input: the ORIGINAL lines
    ell s f nold nc R [n:R' ...] | ...

zeta (rule of the certificates with nc as the bound): x = 2, 3, ... first with z = x^((R-1)/7^nc) of exact
order 7^nc; layer n uses zeta = z^(7^(nc-n-1)); its order 7^(n+1) is checked.
r = min(n, s), M = 7^(n+1), T = 8^(7^(n-r)) mod M, t_j = T^j,
    eta_j = prod_{delta in mu_6} (1 - zeta^(8 delta t_j)) / (1 - zeta^(delta t_j)),
    w_j = eta_j^((R-1)/ell) = omega^(d_j)      (0 <= j < 7^r).
Lemma U:  gcd(sum_j d_j X^j, Phi_{7^r}) = 1 in F_ell[X]  =>  ell does not divide h_n / h_{n-1}.

Computation of w_j.
  plain : the displayed product, one modular power per factor (mu_6 = {a^(7^n) mod M : a = 1..6}).
  fast  : mu_6 = +-E, E = {1, w, w^2}, w = 3^(7^n) mod M, and 1 - zeta^(-a) = -zeta^(-a) (1 - zeta^a), so
          eta_j = zeta^(c) * q_j^2 with q_j = prod_{e in E} (1 - zeta^(8 e t_j)) / (1 - zeta^(e t_j)); 7^(n+1) divides
          7^nc divides (R-1)/ell, so w_j = (q_j^((R-1)/ell))^2.  The t_j are the elements 1 + 7^(n+1-r) x (x mod 7^r)
          of (Z/M)^*, so zeta^(e t) is updated by one multiplication when x -> x + 1; the map j -> x is tabulated
          from t_j = T^j.  (Compared with "plain" in the self-test and in mode +plain.)

Decision of the gcd condition.
  resid : no discrete logarithm.  Phi_{7^r} = prod P_i mod ell (FLINT; verified here: the product is Phi and every
          P_i is monic of degree ord(ell mod 7^r), hence irreducible).  With X^j = sum_m c_ijm X^m mod P_i:
              P_i does not divide sum_j d_j X^j   <=>   for some m < deg P_i:  prod_j w_j^(c_ijm) != 1.
          The layer passes iff this holds for every i.
  bsgs  : d_j by baby steps and giant steps (own; the whole table of the powers of omega when it is small enough),
          gcd by FLINT.
  table : d_j from the full table of the powers of omega, gcd by a Euclidean algorithm in plain Python.
  fft   : d_j as in bsgs; sum_j d_j xi^(a j) != 0 for the roots xi^a of Phi_{7^r} in F_{ell^f} (c_fft7.py: exact
          evaluation at all roots, one a mod 7 per coset of <ell mod 7>, with a spot check through FLINT).

usage: c_units7.py MODE FILE [i m [smin smax]]     MODE = auto | resid | bsgs | table, optionally +plain, or
                                                    two methods joined by + (their verdicts are compared)
       auto = resid for s <= 2; for s >= 3: bsgs (FLINT gcd) for the layers with r <= 4, fft for r >= 5.
       bsgs+fft+both = both decisions on every layer.  Lines with index i mod m and smin <= s <= smax.
"""
import sys, time
from math import isqrt
from gmpy2 import mpz, powmod, invert
from flint import nmod_poly

P = 7
G = 8
FORCE_BOTH = False      # mode bsgs+fft+both: FLINT gcd and evaluation at the roots on every layer


def zeta_rule(R, nc):
    x = 2
    while True:
        z = powmod(x, (R - 1) // P ** nc, R)
        if powmod(z, P ** (nc - 1), R) != 1:
            if powmod(z, P ** nc, R) != 1:
                raise RuntimeError("R is not prime?")
            return z
        x += 1


def w_plain(R, ell, n, r, zeta):
    M = P ** (n + 1)
    mu6 = [pow(a, P ** n, M) for a in range(1, P)]
    if any(pow(d, 6, M) != 1 for d in mu6) or len(set(mu6)) != 6:
        raise RuntimeError("mu_6")
    T = pow(G, P ** (n - r), M)
    ex = (R - 1) // ell
    out = []
    t = 1
    for j in range(P ** r):
        num = den = mpz(1)
        for dl in mu6:
            num = num * (1 - powmod(zeta, G * dl * t % M, R)) % R
            den = den * (1 - powmod(zeta, dl * t % M, R)) % R
        out.append(powmod(num * invert(den, R) % R, ex, R))
        t = t * T % M
    if t != 1:
        raise RuntimeError("T^(7^r) != 1")
    return out


def perm(n, r):
    """x_j with t_j = T^j = 1 + 7^(n+1-r) x_j mod M (j < 7^r); checked to be a permutation of [0, 7^r)"""
    M = P ** (n + 1); q = P ** (n + 1 - r); pr = P ** r
    T = pow(G, P ** (n - r), M)
    xs = []
    t = 1
    for j in range(pr):
        if (t - 1) % q:
            raise RuntimeError("t_j")
        xs.append((t - 1) // q)
        t = t * T % M
    if t != 1 or len(set(xs)) != pr:
        raise RuntimeError("perm")
    return xs


def q_powers(R, ell, n, r, zeta, post):
    """list over x < 7^r of post(q_x^((R-1)/ell)), q_x = prod_{e in E} (1 - zeta^(8 e t)) / (1 - zeta^(e t)),
    t = 1 + 7^(n+1-r) x"""
    M = P ** (n + 1)
    w = pow(3, P ** n, M)
    E = [1, w, w * w % M]
    if pow(w, 3, M) != M - 1 or w == M - 1:
        raise RuntimeError("w")
    st = P ** (n + 1 - r)
    ex = (R - 1) // ell
    if ex % M:
        raise RuntimeError("7^(n+1) does not divide (R-1)/ell")
    a0, a1, a2 = (powmod(zeta, e, R) for e in E)
    b0, b1, b2 = (powmod(zeta, G * e % M, R) for e in E)
    s0, s1, s2 = (powmod(zeta, e * st % M, R) for e in E)
    u0, u1, u2 = (powmod(zeta, G * e * st % M, R) for e in E)
    start = (a0, a1, a2, b0, b1, b2)
    out = []
    one = mpz(1)
    for x in range(P ** r):
        num = (one - b0) * (one - b1) % R * (one - b2) % R
        den = (one - a0) * (one - a1) % R * (one - a2) % R
        out.append(post(powmod(num * invert(den, R) % R, ex, R)))
        a0 = a0 * s0 % R; a1 = a1 * s1 % R; a2 = a2 * s2 % R
        b0 = b0 * u0 % R; b1 = b1 * u1 % R; b2 = b2 * u2 % R
    if (a0, a1, a2, b0, b1, b2) != start:
        raise RuntimeError("the orbit does not close")
    return out


def w_fast(R, ell, n, r, zeta):
    v = q_powers(R, ell, n, r, zeta, lambda y: y * y % R)
    return [v[x] for x in perm(n, r)]


def phi_poly(ell, r):
    D = P ** r
    big = nmod_poly([ell - 1] + [0] * (D - 1) + [1], ell)
    low = nmod_poly([ell - 1] + [0] * (D // P - 1) + [1], ell)
    phi = big // low
    if phi * low != big or phi.degree() != D - D // P:
        raise RuntimeError("Phi")
    return phi


_fc = {}


def factors(ell, r):
    """for every irreducible factor P_i of Phi_{7^r} mod ell: col[j][m] = coefficient of X^m in X^j mod P_i"""
    key = (ell, r)
    if key not in _fc:
        if len(_fc) > 8:
            _fc.clear()
        D = P ** r
        phi = phi_poly(ell, r)
        od = 1
        while pow(ell, od, D) != 1:
            od += 1
        c, fs = phi.factor()
        prod = nmod_poly([1], ell)
        res = []
        for Pi, e in fs:
            if e != 1 or Pi.degree() != od or int(Pi[od]) != 1:
                raise RuntimeError("factor")
            prod = prod * Pi
            low = [int(Pi[m]) for m in range(od)]
            cur = [1] + [0] * (od - 1)
            col = []
            for j in range(D):
                col.append(cur)
                top = cur[-1]
                cur = [(-top * low[0]) % ell] + [(cur[m - 1] - top * low[m]) % ell for m in range(1, od)]
            if cur != [1] + [0] * (od - 1):
                raise RuntimeError("X^D != 1 mod P_i")
            res.append(col)
        if prod != phi or len(fs) * od != D - D // P:
            raise RuntimeError("factorisation")
        _fc[key] = (res, od)
    return _fc[key]


def test_resid(R, ell, r, w):
    res, od = factors(ell, r)
    later = 0
    for col in res:
        ok = False
        for m in range(od):
            v = mpz(1)
            for wj, cj in zip(w, col):
                c = cj[m]
                if c:
                    v = v * powmod(wj, c, R) % R
            if v != 1:
                ok = True
                later += (m > 0)
                break
        if not ok:
            return False, later
    return True, later


class DL:
    CAP = 4 * 10 ** 6

    def __init__(self, R, ell, count, full=False):
        self.R = R; self.ell = ell
        y = 2
        while powmod(y, (R - 1) // ell, R) == 1:
            y += 1
        self.om = om = powmod(y, (R - 1) // ell, R)
        if powmod(om, ell, R) != 1 or om == 1:
            raise RuntimeError("omega")
        self.m = m = ell if full else min(ell, self.CAP, max(isqrt(ell * max(count, 1) // 2) + 1, 1000))
        tab = {}
        v = mpz(1)
        for i in range(m):
            tab[int(v)] = i
            v = v * om % R
        if len(tab) != m:
            raise RuntimeError("table")
        self.tab = tab
        self.step = invert(powmod(om, m, R), R)
        self.lim = ell // m + 2

    def log(self, h):
        tab = self.tab
        i = tab.get(int(h))
        if i is not None:
            return i
        v = h; R = self.R; step = self.step
        for q in range(1, self.lim):
            v = v * step % R
            i = tab.get(int(v))
            if i is not None:
                return (q * self.m + i) % self.ell
        raise RuntimeError("not in the subgroup of order ell")


def gcd_plain(a, b, ell):
    """degree of the gcd of two coefficient lists over F_ell (plain Euclid); -1 if both are zero"""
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


def phi_coeffs(r):
    D = P ** r; c = [0] * (D - D // P + 1)
    for k in range(P):
        c[k * D // P] = 1
    return c


def d_fast(R, ell, n, r, zeta, dl):
    """d_j = log_omega(w_j) = 2 log_omega(q^((R-1)/ell))"""
    lg = q_powers(R, ell, n, r, zeta, dl.log)
    return [2 * lg[x] % ell for x in perm(n, r)]


def layer(R, ell, s, n, zeta, methods, dl, plain=False):
    """verdicts of the methods for one layer; (list of bool, number of factors that needed m > 0, mismatch flag)"""
    r = min(n, s)
    verdicts = []; later = 0; mism = 0
    w = None
    if "resid" in methods or plain:
        w = w_fast(R, ell, n, r, zeta)
        if plain and w != w_plain(R, ell, n, r, zeta):
            mism = 1
    if "resid" in methods:
        ok, later = test_resid(R, ell, r, w)
        verdicts.append(ok)
    if "bsgs" in methods or "table" in methods or "fft" in methods:
        d = d_fast(R, ell, n, r, zeta, dl) if w is None else [dl.log(x) for x in w]
        if "table" in methods:
            verdicts.append(gcd_plain(d, phi_coeffs(r), ell) == 0)
        use_fft = "fft" in methods and (r >= 5 or "bsgs" not in methods or FORCE_BOTH)
        if "bsgs" in methods and (not use_fft or FORCE_BOTH):
            Dp = nmod_poly(d, ell)
            verdicts.append((not Dp.is_zero()) and Dp.gcd(phi_poly(ell, r)).degree() == 0)
        if use_fft:
            import c_fft7
            F = c_fft7.get(ell, r)
            ok, zeros, A, V = F.verdict(d)
            k = len(A)
            if not F.spot(d, A, V, sorted({0, (k // 2 + 1) % k, (int(R) + 7 * n) % k})):
                raise RuntimeError("spot check of the evaluation failed")
            verdicts.append(ok)
    return verdicts, later, mism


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
    smin, smax = (int(sys.argv[5]), int(sys.argv[6])) if len(sys.argv) > 6 else (1, 99)
    plain = "plain" in mode
    global FORCE_BOTH
    FORCE_BOTH = "both" in mode
    t0 = time.time()
    nl = nlay = 0; fails = []; later = 0; mism = 0; by_s = {}; nexc = 0; lay_s = {}
    for idx, ln in enumerate(open(fn)):
        if idx % mod != i0:
            continue
        ell, s, f, nold, nc, R, exc = parse(ln)
        if not smin <= s <= smax:
            continue
        nl += 1; by_s[s] = by_s.get(s, 0) + 1
        if "auto" in mode:
            methods = ["resid"] if s <= 2 else ["bsgs", "fft"]      # s >= 3: FLINT gcd for r <= 4, evaluation for r >= 5
        else:
            methods = [m for m in mode if m not in ("plain", "both")]
        for Rr in sorted({R} | set(exc.values())):
            ns = [n for n in range(1, nc) if exc.get(n, R) == Rr]
            if not ns:
                fails.append((ell, "prime not used", Rr)); continue
            if (Rr - 1) % (2 * ell * P ** nc):
                fails.append((ell, "congruence", Rr)); continue
            Rm = mpz(Rr)
            z = zeta_rule(Rm, nc)
            dl = None
            if "table" in methods:
                dl = DL(Rm, ell, 0, full=True)
            elif "bsgs" in methods or "fft" in methods:
                dl = DL(Rm, ell, sum(P ** min(n, s) for n in ns))
            for n in ns:
                nlay += 1; nexc += (n in exc); lay_s[s] = lay_s.get(s, 0) + 1
                zeta = powmod(z, P ** (nc - n - 1), Rm)
                if powmod(zeta, P ** (n + 1), Rm) != 1 or powmod(zeta, P ** n, Rm) == 1:
                    fails.append((ell, n, "order of zeta")); continue
                verdicts, lt, mm = layer(Rm, ell, s, n, zeta, methods, dl, plain)
                later += lt; mism += mm
                if len(set(verdicts)) != 1:
                    mism += 1
                if not all(verdicts):
                    fails.append((ell, n, Rr, verdicts))
                if s >= 7:
                    print(f"  ell={ell} n={n} R={Rr} verdicts={verdicts} t={time.time()-t0:.0f}s", file=sys.stderr, flush=True)
        if nl % 5000 == 0:
            print(f"  ... {nl} lines, {nlay} layers, {time.time()-t0:.0f} s", file=sys.stderr, flush=True)
    print(f"mode {'+'.join(mode)} file {fn} part {i0}/{mod} s in [{smin},{smax}]: lines {nl}, layers {nlay} (of them exceptional n:R' {nexc}), "
          f"FAILED {len(fails)}, disagreements (between methods, or fast vs plain) {mism}, "
          f"lines by s {sorted(by_s.items())}, layers by s {sorted(lay_s.items())}, resid: factors that needed m > 0: {later}, "
          f"time {time.time() - t0:.0f} s")
    if fails:
        print("first failures:", fails[:10])


if __name__ == "__main__":
    main()
