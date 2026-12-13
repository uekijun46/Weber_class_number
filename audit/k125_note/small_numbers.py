#!/usr/bin/env python3
"""Audit of paper/k125.tex (task B): recompute the small numbers of the note with independent code.

Checks (each prints OK or NG; no assert):
  Section 2: 2 is a primitive root mod 625, H, D = 5^468 (conductor-discriminant formula), the split primes
             (619 below 1e6, 5333 below 1e7, least 443, 1249, 1693, least above 1e7 = 10002943, 15677 below 31620443,
             31620443 split, 14902 below 3e7).
  Section 4: the counts 297, 199, 244 of the set P, the coverage of the norms below Y0, psi(1), the coefficients of
             (4z-1) psi(2z) printed in the output file.
  Section 5: the list of the 89 primes ell with f >= 2 and ell^f < 9.5691e9; ell^4 = 1 mod 125 for them; 2^100;
             the order of 6 mod 625; the counts 57641, 2246737, 2245576, 4492313, 4549954 of primes ell = 1 mod 125
             (sieve on the progression 1 + 250 k, independent of luf3.c).
Run: python3 small_numbers.py  (about 1-3 minutes, most of it the sieve up to 1e10).
"""
import sys, math, time
from fractions import Fraction
import numpy as np
from flint import fmpz

NG = 0
def check(cond, msg):
    global NG
    print(("OK  " if cond else "NG  ") + msg, flush=True)
    if not cond: NG += 1

M, N = 625, 125

def order_mod(a, m):
    if math.gcd(a, m) != 1: return None
    x, k = a % m, 1
    while x != 1:
        x = x * a % m; k += 1
    return k

# ---------------------------------------------------------------- Section 2
check(order_mod(2, M) == 500, "2 is a primitive root modulo 625")
H = sorted(x for x in range(1, M) if math.gcd(x, 5) == 1 and pow(x, 4, M) == 1)
check(len(H) == 4, "H = subgroup of order 4 = %s" % H)
# characters of G = (Z/625)^x / H, cyclic of order 125: a character of order 5^j has conductor 5^(j+1)
# (independent check: the conductor of chi is the least 5^e such that chi is trivial on the kernel of (Z/625)^x -> (Z/5^e)^x)
# chi of order d is trivial on {x = 1 mod 5^e} iff the image of that subgroup in G has order dividing 125/d.
def image_order(e):
    sub = [x for x in range(1, M) if x % (5 ** e) == 1 % (5 ** e) and x % 5]
    # image in G = (Z/625)^x/H: identify x with x^4 (kernel H)
    return len(set(pow(x, 4, M) for x in sub))
disc_exp = 0; counts = {}
for d in (5, 25, 125):
    nchar = sum(1 for k in range(125) if 125 // math.gcd(k, 125) == d)
    cond = None
    for e in range(1, 5):
        if (125 // d) % image_order(e) == 0: cond = e; break
    counts[d] = (nchar, 5 ** cond); disc_exp += nchar * cond
check(counts == {5: (4, 25), 25: (20, 125), 125: (100, 625)}, "characters of order 5, 25, 125: number and conductor %s" % counts)
check(disc_exp == 468, "D = 5^%d" % disc_exp)

def primes_upto(n):
    s = np.ones(n, dtype=bool); s[:2] = False
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]: s[i * i::i] = False
    return np.nonzero(s)[0]

P = primes_upto(31620444 + 10)
P64 = P.astype(np.int64)
split_mask = (P64 != 5) & (np.array([pow(int(q), 4, M) for q in P64]) == 1)
SP = P64[split_mask]
check(int((SP < 10 ** 6).sum()) == 619, "split primes below 1e6: %d" % int((SP < 10 ** 6).sum()))
check(int((SP < 10 ** 7).sum()) == 5333, "split primes below 1e7: %d" % int((SP < 10 ** 7).sum()))
check(list(SP[:3]) == [443, 1249, 1693], "least split primes: %s" % list(SP[:3]))
above = SP[SP > 10 ** 7]
check(int(above[0]) == 10002943, "least split prime above 1e7: %d" % int(above[0]))
check(int((SP < 31620443).sum()) == 15677, "split primes below 31620443: %d" % int((SP < 31620443).sum()))
check(31620443 in set(SP.tolist()), "31620443 is a split prime")
check(int((SP < 3 * 10 ** 7).sum()) == 14902, "split primes below 3e7: %d (CERT_README)" % int((SP < 3 * 10 ** 7).sum()))

# ---------------------------------------------------------------- Section 4
def resdeg(q):            # order of the class of q in (Z/625)^x / H = order of q^4 in (Z/625)^x
    return order_mod(pow(q, 4, M), M)
small = [int(q) for q in P64[P64 < 10 ** 5] if q != 5]
rd = {q: resdeg(q) for q in small}
check(set(rd.values()) <= {1, 5, 25, 125}, "residue degrees are in {1, 5, 25, 125}")
n5 = sum(1 for q in small if rd[q] == 5)
n25 = sum(1 for q in small if q < 10 ** 4 and rd[q] == 25)
n125 = sum(1 for q in small if q < 2000 and rd[q] == 125)
check((n5, n25, n125) == (297, 199, 244), "P: degree 5 below 1e5: %d, degree 25 below 1e4: %d, degree 125 below 2000: %d" % (n5, n25, n125))
Y0 = 10002943
# every prime ideal of norm < Y0: norm 5, q (split, q < 1e7), q^5 with q < Y0^(1/5), q^25, q^125
q5max = max(q for q in small if q ** 5 < Y0)
check(all(rd[q] != 5 or q < 10 ** 5 for q in small if q ** 5 < Y0) and q5max < 10 ** 5, "norms q^5 < Y0 need q <= %d < 1e5" % q5max)
check(2 ** 25 > Y0, "2^25 = %d > Y0, so no norm q^25 or q^125 is below Y0" % 2 ** 25)
check(not any(q for q in SP.tolist() if 10 ** 7 <= q < Y0), "no split prime in [1e7, Y0)")

b = [Fraction(183881567, 1250000), Fraction(-1195938079, 500000), Fraction(853604753, 50000), Fraction(-6857090559, 100000),
     Fraction(102518291, 625), Fraction(-1113212989, 5000), Fraction(1350178311, 10000)]
psi1 = sum(bk * Fraction(1, 2) ** (2 * k) for k, bk in enumerate(b))
check(psi1 == Fraction(5120000067, 5120000000), "psi(1) = %s" % psi1)
# (4z - 1) psi(2z) with u = 2z - 1/2: compare with the list printed in R_k125_1e7_deg12_rerun.txt
import sympy as sp
z = sp.symbols('z'); u = 2 * z - sp.Rational(1, 2)
Pz = sp.Poly(sp.expand((4 * z - 1) * sum(sp.Rational(bk.numerator, bk.denominator) * u ** (2 * k) for k, bk in enumerate(b))), z)
coeffs = [Fraction(int(sp.fraction(c)[0]), int(sp.fraction(c)[1])) for c in reversed(Pz.all_coeffs())]
outfile = sys.argv[1] if len(sys.argv) > 1 else "../../k125/kernel2/out/R_k125_1e7_deg12_rerun.txt"
txt = open(outfile).read()
import re, ast
lst = ast.literal_eval(re.search(r"P\(z\) = \(4z-1\)psi\(2z\) coefficients: (\[.*?\])", txt).group(1))
check([Fraction(x) for x in lst] == coeffs, "coefficients of (4z-1)psi(2z) agree with the output file (%d coefficients)" % len(coeffs))
check(Fraction(51, 100) > Fraction(1, 2), "sigma = sigma' = 51/100 > 1/2")

# ---------------------------------------------------------------- Section 5
check(order_mod(6, M) == 125 and all(pow(6, k, M) not in H for k in range(1, 125)), "6 has order 125 mod 625 and <6> meets H trivially")
B = Fraction(95691, 10 ** 4) * 10 ** 9            # 9.5691e9 = 9569100000
check(order_mod(2, 125) == 100 and 2 ** 100 > B, "2 has order 100 mod 125 and 2^100 > 9.5691e9")
ells = []
for l in P64[P64 < 100000].tolist():
    if l == 5: continue
    f = order_mod(l, 125)
    if f >= 2 and l ** f < B: ells.append((l, f))
# primes with f >= 2 above 1e5 would need f = 1 (excluded) since l^2 > 1e10 > B
f2 = [l for l, f in ells if f == 2]; f4 = [l for l, f in ells if f == 4]
check(len(ells) == 89 and set(f for l, f in ells) == {2, 4}, "89 primes with f >= 2 and l^f < 9.5691e9 (found %d, f values %s)" % (len(ells), sorted(set(f for l, f in ells))))
check(len(f2) == 87 and all(l % 125 == 124 for l in f2) and max(f2) == 97499, "f = 2: 87 primes = 124 mod 125, largest %d" % max(f2))
check(f4 == [193, 307], "f = 4: %s" % f4)
check(all(pow(l, 4, 125) == 1 for l, f in ells), "l^4 = 1 mod 125 for all 89")
check(all(l % 2 == 1 for l, f in ells), "all 89 are odd")
check(int(math.isqrt(int(B))) >= 97499 and min(l for l in P64[P64 > 97499].tolist() if l % 125 == 124) ** 2 > B, "next prime = 124 mod 125 after 97499 has square > 9.5691e9")
# primes l = 1 mod 125 (equivalently 1 mod 250) below 1e10, sieve on the progression l = 1 + 250 k
t0 = time.time()
LIM = 10 ** 10
K = (LIM - 1) // 250 + 1                        # k = 0 .. K-1, l = 1 + 250 k < 1e10 + 250
isp = np.ones(K, dtype=bool); isp[0] = False     # l = 1 is not prime
for p in primes_upto(int(math.isqrt(LIM)) + 2).tolist():
    if p in (2, 5): continue                     # l = 1 + 250k is prime to 2 and 5
    inv = pow(250, -1, p)
    k0 = (-inv) % p                              # 1 + 250 k = 0 mod p
    start = k0
    if 1 + 250 * start == p: start += p          # keep p itself (p = 1 mod 250)
    isp[start::p] = False
ks = np.nonzero(isp)[0].astype(np.int64)
L = 1 + 250 * ks
L = L[L < LIM]
c1 = int((L < 10 ** 8).sum()); ca = int(((L >= 10 ** 8) & (L < 4_900_000_000)).sum()); cb = int((L >= 4_900_000_000).sum())
print("    sieve: %.1f s" % (time.time() - t0))
check(c1 == 57641, "primes l = 1 mod 125 below 1e8: %d" % c1)
check(ca == 2246737, "primes l = 1 mod 125 in [1e8, 4.9e9): %d (luf_a.txt)" % ca)
check(cb == 2245576, "primes l = 1 mod 125 in [4.9e9, 1e10): %d (luf_b.txt)" % cb)
check(ca + cb == 4492313 and c1 + ca + cb == 4549954, "4492313 in [1e8, 1e10), together %d" % (c1 + ca + cb))
# spot check of the sieve with FLINT primality on a few thousand random members of the progression
rng = np.random.default_rng(1)
sample = rng.integers(0, K, 3000)
bad = [int(k) for k in sample if (1 + 250 * int(k) < LIM) and bool(isp[k]) != bool(fmpz(1 + 250 * int(k)).is_prime())]
check(not bad, "sieve agrees with FLINT is_prime on 3000 random members of the progression")

print("\nNG count:", NG)
sys.exit(1 if NG else 0)
