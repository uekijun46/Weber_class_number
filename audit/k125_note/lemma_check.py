#!/usr/bin/env python3
"""Audit of paper/k125.tex (task B): Lemmas 3.6 and 3.7 on random small examples, in exact arithmetic (FLINT).

  Lemma 3.7(1): t(a) = 125 sum c_b^2 - 25 sum_r S_r(a)^2 equals Tr_{Q(omega)/Q}(a conj(a)), computed exactly as
                sum_m e_m Tr(omega^m) for a(x) a(x^{-1}) = sum_m e_m x^m (x^125 = 1), Tr(omega^m) = 100, -25, 0; and
                t(a) >= 25 sum c_b^2.
  Lemma 3.7(2): for random n x n matrices C over A (n = 1, 2, 3, small coefficients), Nm(det C)^2 <= prod_i (t_i/100)^100
                and every coefficient c of det C satisfies c^2 <= 4U.
  Lemma 3.6:    Nm(det C) = det of the 100n x 100n integer matrix of y -> yC on A^n (Z-basis x^b, b < 100), for n = 1, 2.
Run: python3 lemma_check.py
"""
import sys, random
from fractions import Fraction
from flint import fmpz_poly, fmpz_mat, fmpz
import cypari2
pari = cypari2.Pari()
NG = 0
def check(cond, msg):
    global NG
    print(("OK  " if cond else "NG  ") + msg, flush=True)
    if not cond: NG += 1
PHI = fmpz_poly([1 if k % 25 == 0 else 0 for k in range(101)])
check(PHI == fmpz_poly.cyclotomic(125), "Phi_125 = 1 + x^25 + x^50 + x^75 + x^100")
def red(f): return f % PHI
def coeffs(f):
    c = [int(v) for v in f.coeffs()]; return c + [0] * (100 - len(c))
def tr_omega(m):
    m %= 125
    return 100 if m == 0 else (-25 if m % 25 == 0 else 0)
def trace_aabar(c):
    e = {}
    for b, cb in enumerate(c):
        if cb == 0: continue
        for b2, cb2 in enumerate(c):
            if cb2: e[(b - b2) % 125] = e.get((b - b2) % 125, 0) + cb * cb2
    return sum(v * tr_omega(m) for m, v in e.items())
def t_of(c):
    S = [sum(c[b] for b in range(100) if b % 25 == r) for r in range(25)]
    return 125 * sum(x * x for x in c) - 25 * sum(s * s for s in S)
rng = random.Random(7)
ok1 = ok2 = True
for _ in range(300):
    k = rng.choice([3, 10, 100])
    c = [0] * 100
    for b in rng.sample(range(100), k): c[b] = rng.randint(-50, 50)
    if trace_aabar(c) != t_of(c): ok1 = False
    if t_of(c) < 25 * sum(x * x for x in c): ok2 = False
check(ok1, "Lemma 3.7(1): t(a) = Tr(a conj a) for 300 random a")
check(ok2, "Lemma 3.7(1): t(a) >= 25 sum c_b^2 for 300 random a")
# equality case of Cauchy-Schwarz: a = 1 + x^25 + x^50 + x^75 (= -x^100 mod Phi), t = 25 * 4
c = [0] * 100; c[0] = c[25] = c[50] = c[75] = 1
check(t_of(c) == 25 * 4 and trace_aabar(c) == 100, "the bound t(a) >= 25 sum c_b^2 is attained (a = 1 + x^25 + x^50 + x^75)")

def rand_elem(h, k):
    c = [0] * 100
    for b in rng.sample(range(100), k): c[b] = rng.randint(-h, h)
    return fmpz_poly(c)
def det_A(C):
    n = len(C)
    if n == 1: return red(C[0][0])
    s = fmpz_poly([0])
    for j in range(n):
        minor = [row[:j] + row[j + 1:] for row in C[1:]]
        term = red(C[0][j] * det_A(minor))
        s = s + term if j % 2 == 0 else s - term
    return red(s)
def Nm(f):
    return int(pari.polresultant(pari("polcyclo(125, x)"), pari("Pol(%s, x)" % str(list(reversed(coeffs(f)))))))
def L1(f): return sum(abs(v) for v in coeffs(f))
okA = okB = okC = True
for trial in range(30):
    n = rng.choice([1, 2, 3]); h = rng.choice([1, 2, 5]); k = rng.choice([2, 5, 20])
    C = [[rand_elem(h, k) for _ in range(n)] for _ in range(n)]
    d = det_A(C); nm = Nm(d)
    ts = [sum(t_of(coeffs(x)) for x in row) for row in C]
    rhs = Fraction(1)
    for ti in ts: rhs *= Fraction(ti, 100) ** 100
    if not (nm * nm <= rhs): okA = False
    U = 1
    for row in C: U *= sum(L1(x) ** 2 for x in row)
    if not all(v * v <= 4 * U for v in coeffs(d)): okB = False
    if n <= 2:
        # integer matrix of y -> y C on A^n, rows indexed by (i, b) for the basis vector x^b e_i
        Mz = fmpz_mat(100 * n, 100 * n)
        for i in range(n):
            for b in range(100):
                for j in range(n):
                    img = coeffs(red(fmpz_poly([0] * b + [1]) * C[i][j]))
                    for bb in range(100): Mz[100 * i + b, 100 * j + bb] = img[bb]
        if int(Mz.det()) != nm: okC = False
check(okA, "Lemma 3.7(2): Nm(det C)^2 <= prod (t_i/100)^100 for 30 random matrices (n <= 3)")
check(okB, "Lemma 3.7(2): every coefficient c of det C has c^2 <= 4U")
check(okC, "Lemma 3.6: Nm(det C) = det of the integer matrix of y -> yC (n <= 2), with sign")
print("\nNG count:", NG); sys.exit(1 if NG else 0)
