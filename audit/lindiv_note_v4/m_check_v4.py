#!/usr/bin/env python3
"""Audit of paper/lindiv.tex, fourth draft: sanity checks of the computation of M in thr_v4.py (p = 11, 13).

1. For small T, M is computed by brute force over the whole box {0,...,T}^V (exact integer norms, via the
   resultant with the cyclotomic polynomial, FLINT), and compared with the bounds L <= M <= U of thr_v4.py.
2. For a few large T, L and U of thr_v4.py are compared with floating point evaluations (mpmath, 50 digits).
   These are numerical checks only.
3. The set V of HH09 p. 555 for p = 13 is printed in two ways: from the definition, and as used by thr2.py.
"""
import itertools, cmath
import flint
from mpmath import mp, mpf, exp, pi, mpc
import importlib.util, os
spec = importlib.util.spec_from_file_location("thr", os.path.join(os.path.dirname(os.path.abspath(__file__)), "thr_v4.py"))
thr = importlib.util.module_from_spec(spec); spec.loader.exec_module(thr)

mp.dps = 50

def norm_exact(m, coeffs):
    # norm from Q(zeta_m) to Q of sum coeffs[e] zeta_m^e: resultant(Phi_m, poly)
    deg = max(coeffs) + 1
    c = [0] * deg
    for e, v in coeffs.items():
        c[e] += v
    f = flint.fmpz_poly(c)
    phi = flint.fmpz_poly.cyclotomic(m) if hasattr(flint.fmpz_poly, 'cyclotomic') else None
    if phi is None:
        raise RuntimeError
    # resultant via fmpq: use the product over roots numerically rounded is not exact; FLINT resultant:
    return abs(int(phi.resultant(f))) if hasattr(phi, 'resultant') else None

def brute_M(p, T, vexp):
    m = thr.EMB[p][0]
    best = 0
    for vals in itertools.product(range(T + 1), repeat=len(vexp)):
        coeffs = {}
        for a, e in zip(vals, vexp):
            coeffs[e % m] = coeffs.get(e % m, 0) + a
        coeffs[0] = coeffs.get(0, 0) - 1
        best = max(best, norm_exact(m, coeffs))
    return best

def main():
    bad = 0
    # V for p = 13 from the definition: (p-1)/2 = 6 = 2*3, V = { e^{pi i z1/2} e^{pi i z2/3} }
    V13 = sorted({(12 * z1 // 4 + 12 * z2 // 6) % 12 for z1 in range(2) for z2 in range(3)})
    print("p=13: V from HH09 p.555 as exponents of zeta_12:", V13, " thr_v4.py:", sorted(thr.VEXP[13]),
          " thr2.py:", sorted(thr.VEXP_THR2[13]))
    bad += V13 != sorted(thr.VEXP[13])
    V11 = sorted({(10 * z // 10) % 10 for z in range(5)})
    print("p=11: V as exponents of zeta_10:", V11, " thr_v4.py:", thr.VEXP[11])
    bad += V11 != thr.VEXP[11]
    for p, Ts in ((11, (1, 2, 3)), (13, (1, 2))):
        for T in Ts:
            M = brute_M(p, T, thr.VEXP[p])
            L, U, D = thr.M_bounds(p, T, thr.VEXP[p])
            Uf = (U[0] + U[1] * D ** 0.5) / U[2]
            ok = L <= M <= Uf + 1e-9
            bad += not ok
            print("p=%d T=%d: brute-force M=%d  L=%d  U=%.3f  %s" % (p, T, M, L, Uf, "L<=M<=U" if ok else "VIOLATED"))
    for p in (11, 13):
        m, ks = thr.EMB[p]
        for T in (10 ** 3, 12345 * 7, 10 ** 9 + 7):
            L, U, D = thr.M_bounds(p, T, thr.VEXP[p])
            # float: per-embedding maxima over vertices and vertex max of the norm
            z = [exp(2j * pi * k / m) for k in ks]
            best = [mpf(0)] * len(ks); Lf = mpf(0)
            for A in itertools.product((0, 1), repeat=len(thr.VEXP[p])):
                vals = []
                for zk in z:
                    x = mpc(-1)
                    for a, e in zip(A, thr.VEXP[p]):
                        if a:
                            x += T * zk ** e
                    vals.append(abs(x) ** 2)
                for i, v in enumerate(vals):
                    best[i] = max(best[i], v)
                Lf = max(Lf, vals[0] * vals[1])
            Uf = best[0] * best[1]
            Ux = (mpf(U[0]) + mpf(U[1]) * mp.sqrt(D)) / U[2]
            rl = abs(Lf - L) / Lf; ru = abs(Uf - Ux) / Uf
            ok = rl < mpf(10) ** -30 and ru < mpf(10) ** -30
            bad += not ok
            print("p=%d T=%d: L exact vs float rel.diff %s, U exact vs float rel.diff %s, U/L=%s %s" % (
                p, T, mp.nstr(rl, 3), mp.nstr(ru, 3), mp.nstr(Ux / L, 6), "ok" if ok else "MISMATCH"))
    print("FAILURES:", bad)

if __name__ == '__main__':
    main()

def extra():
    """More brute force (small T) and a floating point search for the maximum of the norm over the real cube
    [0,T]^V (numerical only): does the maximum occur at a vertex?"""
    import random
    for p, Ts in ((11, (4, 5, 6)), (13, (3, 4))):
        for T in Ts:
            M = brute_M(p, T, thr.VEXP[p]); L, U, D = thr.M_bounds(p, T, thr.VEXP[p])
            print("p=%d T=%d: brute-force M=%d  vertex max L=%d  %s" % (p, T, M, L, "M=L" if M == L else "M>L"))
    random.seed(20261212)
    for p in (11, 13):
        m, ks = thr.EMB[p]; V = thr.VEXP[p]
        z = [[cmath.exp(2j * cmath.pi * k * e / m) for e in V] for k in ks]
        def N(x):
            r = 1.0
            for zk in z:
                r *= abs(sum(a * w for a, w in zip(x, zk))) ** 2
            return r
        vmax = max(N(A) for A in itertools.product((0.0, 1.0), repeat=len(V)))
        best = 0.0
        for trial in range(300):
            x = [random.random() for _ in V]; step = 0.2
            f = N(x)
            for it in range(3000):
                i = random.randrange(len(V)); y = list(x)
                y[i] = min(1.0, max(0.0, y[i] + random.uniform(-step, step)))
                g = N(y)
                if g > f:
                    x, f = y, g
                if it % 500 == 499:
                    step /= 2
            best = max(best, f)
        print("p=%d: max of the homogeneous norm form over [0,1]^V: vertex max %.12f, best of local search %.12f" % (p, vmax, best))

extra()
