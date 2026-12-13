#!/usr/bin/env python3
"""Audit of paper/lindiv.tex, fourth draft: the comparison in Remark 4.17 for all primes ell < LIM (2*10^5).

For p in {5,7,11,13} and each prime ell < LIM, ell != p:
  n_p(ell) from the definitions in the paper (Sections 4.1-4.4), integers only;
  n_HH = least n >= max(2s-1,1) with p^(n+1-s) > M, M as defined in HH09 p. 556 with T = |S*| ell.
  |S*|: (exact) p^s - f + 1 (sstar_v4.py), or (note) the note's convention: exact for s <= 2 (s <= 3 if p = 5),
        p^s otherwise.
  M: V = HH09 p. 555: p=5: {1, i}; p=7: {1, w, w^2}, w = e^{pi i/3}; p=11: {zeta_10^z : 0<=z<5};
     p=13: {i^{z1} e^{pi i z2/3}} = {zeta_12^e : e in {0,2,4,3,5,7}}.
     For p in {5,7}, N(...) = |sigma(...)|^2 is convex in psi, so M is the maximum over the vertices (exact).
     For p in {11,13}, N = |sigma_1|^2 |sigma_2|^2 (one embedding from each conjugate pair).  We compute
       L = max over vertices of N (an integer; L <= M) and
       U = product over the two pairs of the max over vertices of |sigma_k|^2 (each |sigma_k|^2 is convex; M <= U),
     exactly in Q(sqrt5) / Q(sqrt3).  This gives n_HH(L) <= n_HH(M) <= n_HH(U).
  The thresholds from the bound of the proof of Theorem 1: least n >= 2s-1 with
     2^e p^(n+1-s) >= ((p-1)|S*| ell)^e, e = phi(p-1).
Also repeats the computation of lindiv/hh09_compare/thr2.py with the set V that thr2.py uses for p = 13
({zeta_12^e : e in {0,3,4,7,8,11}}), to see whether that choice changes the result.
No lindiv/ code is used.  Integer arithmetic only.
"""
import sys, itertools
from collections import Counter
from math import isqrt
import numpy as np

def primes_below(N):
    sieve = np.ones(N, dtype=bool); sieve[:2] = False
    for i in range(2, isqrt(N) + 1):
        if sieve[i]:
            sieve[i * i::i] = False
    return np.nonzero(sieve)[0].tolist()

def sf(p, l):
    f = 1; x = l % p
    while x != 1:
        x = x * l % p; f += 1
    y = pow(l, f, p ** 60) - 1; s = 0
    while y % p == 0:
        y //= p; s += 1
    return s, f

def n_note(p, l, s):
    if p == 5:
        n = 2 * s
        while 8 * l * l * 5 ** (n + 1) > (5 ** (n - s + 1) - 4) ** 2: n += 1
    elif p == 7:
        n = 3 * s - 1
        while 100 * 7 ** (n + 1 - 3 * s) < 36481 * l * l: n += 1
    elif p == 11:
        n = 5 * s - 1
        while 10 ** 8 * 11 ** (n + 1 - 5 * s) < 1621 ** 4 * l ** 4: n += 1
    else:
        n = 5 * s - 1
        while 10 ** 8 * 13 ** (n + 1 - 5 * s) < 1573 ** 4 * l ** 4: n += 1
    return n

# ---------- exact arithmetic for |sigma_k(x)|^2, x = sum_{v in V} a_v zeta_m^{e_v} - 1 ----------
# sigma_k(x) sigma_k(xbar) = sum_{u,v} a_u a_v zeta^{k(e_u - e_v)}  (a_0 for "-1" handled as extra term)
# = sum_{d mod m} c_d cos(2 pi k d / m).  cos values in Q(sqrt D):  cos(2 pi j/m) = (A_j + B_j sqrt D)/den.
COS = {
    10: (4, 5, {0: (4, 0), 1: (1, 1), 2: (-1, 1), 3: (1, -1), 4: (-1, -1), 5: (-4, 0),
                6: (-1, -1), 7: (1, -1), 8: (-1, 1), 9: (1, 1)}),
    12: (2, 3, {0: (2, 0), 1: (0, 1), 2: (1, 0), 3: (0, 0), 4: (-1, 0), 5: (0, -1), 6: (-2, 0),
                7: (0, -1), 8: (-1, 0), 9: (0, 0), 10: (1, 0), 11: (0, 1)}),
}
def check_cos():
    import math
    bad = 0
    for m, (den, D, tab) in COS.items():
        for j, (A, B) in tab.items():
            if abs((A + B * math.sqrt(D)) / den - math.cos(2 * math.pi * j / m)) > 1e-12:
                bad += 1
    return bad

def sq_abs(m, k, coeffs):
    """coeffs: dict exponent e (mod m) -> integer; returns |sigma_k(sum coeffs[e] zeta^e)|^2 as (A,B) meaning (A + B sqrt D)/den"""
    den, D, tab = COS[m]
    A = B = 0
    items = list(coeffs.items())
    for eu, cu in items:
        for ev, cv in items:
            j = (k * (eu - ev)) % m
            a, b = tab[j]
            A += cu * cv * a; B += cu * cv * b
    return A, B

def cmp_q(x, y, D):
    """compare x=(A1,B1), y=(A2,B2) as A + B sqrt D (same denominator); returns sign of x - y"""
    a = x[0] - y[0]; b = x[1] - y[1]
    # sign of a + b sqrt D
    if a >= 0 and b >= 0: return (a > 0 or b > 0) and 1 or 0
    if a <= 0 and b <= 0: return -1 if (a < 0 or b < 0) else 0
    if a > 0:  # b < 0: compare a^2 with b^2 D
        return 1 if a * a > b * b * D else (-1 if a * a < b * b * D else 0)
    return 1 if b * b * D > a * a else (-1 if b * b * D < a * a else 0)

VEXP = {11: [0, 1, 2, 3, 4], 13: [0, 2, 4, 3, 5, 7]}
VEXP_THR2 = {11: [0, 1, 2, 3, 4], 13: [0, 3, 4, 7, 8, 11]}
EMB = {11: (10, [1, 3]), 13: (12, [1, 5])}

def M_bounds(p, T, vexp):
    m, ks = EMB[p]
    den, D, _ = COS[m]
    best = [None] * len(ks)
    L = 0
    for A in itertools.product((0, 1), repeat=len(vexp)):
        coeffs = {}
        for a, e in zip(A, vexp):
            if a:
                coeffs[e % m] = coeffs.get(e % m, 0) + T
        coeffs[0] = coeffs.get(0, 0) - 1
        vals = [sq_abs(m, k, coeffs) for k in ks]
        for i, v in enumerate(vals):
            if best[i] is None or cmp_q(v, best[i], D) > 0:
                best[i] = v
        # exact norm = product of the two values, rational integer: ((A1+B1 r)(A2+B2 r))/den^2
        (a1, b1), (a2, b2) = vals
        N_num_rat = a1 * a2 + b1 * b2 * D; N_num_irr = a1 * b2 + a2 * b1
        if N_num_irr != 0 or N_num_rat % (den * den):
            raise ValueError("norm not rational integer")
        L = max(L, N_num_rat // (den * den))
    (a1, b1), (a2, b2) = best
    U = (a1 * a2 + b1 * b2 * D, a1 * b2 + a2 * b1, den * den)   # (A + B sqrt D)/den2
    return L, U, D

def first_n_gt(p, s, test):
    n = max(2 * s - 1, 1)
    while not test(p ** (n + 1 - s)):
        n += 1
    return n

def gt_U(P, U, D):
    A, B, den = U   # P > (A + B sqrt D)/den  <=>  P*den - A > B sqrt D
    return cmp_q((P * den - A, 0), (0, B), D) > 0

def M57(p, T):
    if p == 5:
        return max((T - 1) ** 2, 1) + T * T
    best = 0
    for a, b, c in itertools.product((0, T), repeat=3):
        X = a - 1 - c; Y = b + c          # a + b w + c w^2 - 1 with w^2 = w - 1
        best = max(best, X * X + X * Y + Y * Y)   # |X + Y w|^2, w = e^{pi i/3}
    return best

def main():
    LIM = int(sys.argv[1]) if len(sys.argv) > 1 else 2 * 10 ** 5
    print("cos table errors:", check_cos())
    P = primes_below(LIM)
    phi = {5: 2, 7: 2, 11: 4, 13: 4}
    for p in (5, 7, 11, 13):
        res = {}
        for conv in ("exact", "note"):
            d = Counter(); dU = Counter(); dL = Counter(); d1 = Counter(); by = {}; dT = Counter()
            for l in P:
                if l in (2, p):
                    continue
                s, f = sf(p, l)
                if conv == "exact" or s <= (3 if p == 5 else 2):
                    S = p ** s - f + 1
                else:
                    S = p ** s
                T = S * l
                a = n_note(p, l, s)
                e = phi[p]
                nt = max(2 * s - 1, 1)
                while 2 ** e * p ** (nt + 1 - s) < ((p - 1) * S * l) ** e:
                    nt += 1
                d1[a - nt] += 1
                if p in (5, 7):
                    M = M57(p, T)
                    nh = first_n_gt(p, s, lambda X: X > M)
                    d[a - nh] += 1
                    key = (s if s <= 2 else '>=3', f)
                    by.setdefault(key, Counter())[a - nh] += 1
                else:
                    L, U, D = M_bounds(p, T, VEXP[p])
                    nL = first_n_gt(p, s, lambda X: X > L)
                    nU = first_n_gt(p, s, lambda X: gt_U(X, U, D))
                    dU[a - nU] += 1; dL[a - nL] += 1
                    if conv == "note":
                        L2, U2, D2 = M_bounds(p, T, VEXP_THR2[p])
                        nU2 = first_n_gt(p, s, lambda X: gt_U(X, U2, D2))
                        dT[a - nU2] += 1
            print("p=%d |S*| %s:" % (p, conv))
            if p in (5, 7):
                print("   n_p - n_HH(M exact):", dict(sorted(d.items())))
                for k in sorted(by, key=str):
                    print("     (s,f)=", k, dict(sorted(by[k].items())))
            else:
                print("   n_p - n_HH(U), U >= M (upper bound of M):", dict(sorted(dU.items())))
                print("   n_p - n_HH(L), L <= M (vertex maximum):  ", dict(sorted(dL.items())))
                if conv == "note":
                    print("   n_p - n_HH(U) with the V of thr2.py:     ", dict(sorted(dT.items())))
            print("   n_p - n(Thm 1 bound):", dict(sorted(d1.items())))
            sys.stdout.flush()

if __name__ == '__main__':
    main()
