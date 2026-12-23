#!/usr/bin/env python3
"""Audit of the third draft of paper/k125.tex: independent recomputation of the numbers of the note that are cheap to
recompute.  Own code only (numpy sieves, Python integers, fractions); no program of the repository is imported.
No assert is used: every check goes through chk(), failures are counted, and the exit status is 1 if a check fails.

    python3 recheck.py [--full]      (--full also counts the primes = 1 mod 125 below 10^10; about 1 minute)
"""
import sys, math, random
from fractions import Fraction as Fr
import numpy as np

NG = 0
def chk(name, cond, info=""):
    global NG
    if not cond: NG += 1
    print("%s  %s%s" % ("ok " if cond else "NG ", name, ("   [" + str(info) + "]") if info != "" else ""), flush=True)

def sieve(n):                                   # primes below n (numpy, own code)
    s = np.ones(n, dtype=bool); s[:2] = False
    for p in range(2, int(n ** 0.5) + 1):
        if s[p]: s[p * p::p] = False
    return np.nonzero(s)[0]

def order(a, m):                                # multiplicative order of a modulo m
    k, x = 1, a % m
    while x != 1: x = x * a % m; k += 1
    return k

BOUND = 95691 * 10 ** 5                         # 9.5691 * 10^9
M, N = 625, 125

# ---------------------------------------------------------------- Section 2: the field
print("== Section 2")
chk("2 is a primitive root modulo 625", order(2, M) == 500)
H = sorted(x for x in range(1, M) if math.gcd(x, 5) == 1 and pow(x, 4, M) == 1)
chk("subgroup of order 4 of (Z/625)^x", H == [1, 182, 443, 624], H)
chk("discriminant exponent 2*4 + 3*20 + 4*100 = 468", 2 * 4 + 3 * 20 + 4 * 100 == 468)
nch = {d: sum(1 for k in range(125) if 125 // math.gcd(k, 125) == d) for d in (5, 25, 125)}
chk("characters of order 5, 25, 125 of a cyclic group of order 125: 4, 20, 100", nch == {5: 4, 25: 20, 125: 100}, nch)
chk("Phi_125 = 1 + x^25 + ... + x^100 has degree 100 = phi(125)", 100 == 125 - 25)

P = sieve(32 * 10 ** 6)
split = P[np.isin(P % M, H)]                    # q^4 = 1 mod 625
def nsplit(x): return int((split < x).sum())
chk("split primes below 10^6: 619", nsplit(10 ** 6) == 619, nsplit(10 ** 6))
chk("split primes below 10^7: 5333", nsplit(10 ** 7) == 5333, nsplit(10 ** 7))
chk("split primes below 3*10^7: 14902", nsplit(3 * 10 ** 7) == 14902, nsplit(3 * 10 ** 7))
chk("split primes below 31620443: 15677", nsplit(31620443) == 15677, nsplit(31620443))
chk("31620443 is a split prime (the least one not in T according to the record)", 31620443 in set(split.tolist()))
chk("least split primes 443, 1249, 1693", split[:3].tolist() == [443, 1249, 1693], split[:3].tolist())
Y0 = int(split[split > 10 ** 7][0])
chk("least split prime above 10^7 is 10002943", Y0 == 10002943, Y0)
chk("2^25 > Y0 (no prime ideal of residue degree 25 or 125 has norm below Y0)", 2 ** 25 > Y0)
chk("q^5 < Y0 only for q <= 23 (so q < 10^5)", max(q for q in range(2, 100) if q ** 5 < Y0) == 25 and 29 ** 5 > Y0)

def resdeg(q):                                  # order of q in (Z/625)^x / H
    k, x = 1, q % M
    while x not in H: x = x * q % M; k += 1
    return k
cnt5 = sum(1 for q in P[P < 10 ** 5].tolist() if q != 5 and resdeg(q) == 5)
cnt25 = sum(1 for q in P[P < 10 ** 4].tolist() if q != 5 and resdeg(q) == 25)
cnt125 = sum(1 for q in P[P < 2000].tolist() if q != 5 and resdeg(q) == 125)
chk("primes below 10^5 of residue degree 5: 297", cnt5 == 297, cnt5)
chk("primes below 10^4 of residue degree 25: 199", cnt25 == 199, cnt25)
chk("primes below 2000 of residue degree 125: 244", cnt125 == 244, cnt125)
chk("residue degrees are 1, 5, 25, 125", set(resdeg(q) for q in P[P < 10 ** 4].tolist() if q != 5) == {1, 5, 25, 125})

# Remark 2.3: l^f >= 11 for every prime l != 5, f = order of l modulo 5
mn = min(l ** order(l, 5) for l in P[P < 1000].tolist() if l != 5)
chk("Remark 2.3: min of l^f (f = order of l mod 5) over primes l != 5 is 11 > 2.1314", mn == 11, mn)

# ---------------------------------------------------------------- Section 3: bounds for the floating point steps
print("== Section 3")
chk("7 (2^31 - 1) < 2^34", 7 * (2 ** 31 - 1) < 2 ** 34)
chk("30 is the largest e with 100 (2^e - 1)(2^16 - 1) < 2^53",
    100 * (2 ** 30 - 1) * (2 ** 16 - 1) < 2 ** 53 <= 100 * (2 ** 31 - 1) * (2 ** 16 - 1))
chk("100 (2^30 - 1)(2^16 - 1) = 7036767037030500 < 7.1e15 < 2^53",
    100 * (2 ** 30 - 1) * (2 ** 16 - 1) == 7036767037030500 and 7036767037030500 < 71 * 10 ** 14 < 2 ** 53)
chk("100 (2^16 - 1)^2 < 2^53 and (2^16 - 1)^2 <= (2^30 - 1)(2^16 - 1)", 100 * (2 ** 16 - 1) ** 2 < 2 ** 53)
chk("2^47 - 1 < 2^48 = (2^16)^3 (three limbs suffice)", 2 ** 47 <= 2 ** 48)

def isprime(n):                                 # deterministic Miller-Rabin for n < 3.3 * 10^24
    if n < 2: return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41):
        if n % p == 0: return n == p
    d, s = n - 1, 0
    while d % 2 == 0: d //= 2; s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41):
        x = pow(a, d, n)
        if x in (1, n - 1): continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1: break
        else: return False
    return True

# primes l = 1 mod 625 below 2^31, from the largest one downward, until the product exceeds 2 * 30^125 (kappa <= 2 + 4*7 = 30)
target = 2 * 30 ** 125; prod = 1; ls = []; l = (2 ** 31 // M) * M + 1
while prod <= target:
    l -= M
    if isprime(l): ls.append(l); prod *= l
chk("norm test: kappa <= 2 + 4*7 = 30; primes l = 1 mod 625, l < 2^31, product > 2*30^125: %d primes, all above 2^30" % len(ls),
    all(2 ** 30 < x < 2 ** 31 for x in ls), "bits of 2*30^125: %d, of the product: %d" % (target.bit_length(), prod.bit_length()))

# primes l = 1 mod 125 below 2^47 from the largest one downward: 37 and 46 of them for bounds of 1713 and 2120 bits
aux = []; l = (2 ** 47 // N) * N + 1
while len(aux) < 50:
    l -= N
    if isprime(l): aux.append(l)
def need_primes(lo, hi):                        # numbers of primes needed for 2*bound = lo and = hi
    out = []
    for t in (lo, hi):
        pr, k = 1, 0
        while pr <= t: pr *= aux[k]; k += 1
        out.append(k)
    return out
# the log of the run gives the bit lengths of the bounds Bc: 1713 (C_0) and 2120 (C_1); 2 Bc lies in [2^1713, 2^1714)
k0 = need_primes(2 ** 1713, 2 ** 1714 - 1); k1 = need_primes(2 ** 2120, 2 ** 2121 - 1)
chk("Remark 3.9: 37 primes l < 2^47 for a bound of 1713 bits, 46 for a bound of 2120 bits", k0 == [37, 37] and k1 == [46, 46], (k0, k1))
chk("these 50 primes are below 2^47 and = 1 mod 125", all(x < 2 ** 47 and x % 125 == 1 for x in aux))
chk("(41 + 50) * 100 = 9100 stored values; 41 = 37 + 4, 50 = 46 + 4", (41 + 50) * 100 == 9100 and 37 + 4 == 41 and 46 + 4 == 50)
chk("251373 - 251060 = 313", 251373 - 251060 == 313)
chk("4484 + 37968 + 339853 + 951650 = 1333955", 4484 + 37968 + 339853 + 951650 == 1333955)
chk("407530 - 5 = 407525", 407530 - 5 == 407525)

# Lemma 3.7(1): t(a) = trace of |a|^2 and t(a) >= 25 sum c_b^2; (2): c_b^2 <= 4U for det C, on random examples
def polmul(a, b):                               # in A = Z[x]/(Phi_125), elements as lists of 100 integers
    r = [0] * 225
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if y: r[i + j] += x * y
    for k in range(224, 124, -1): r[k - 125] += r[k]; r[k] = 0          # x^125 = 1
    for k in range(124, 99, -1):                                        # x^k = -(x^(k-25) + ... + x^(k-100)) for 100 <= k < 125
        c = r[k]; r[k] = 0
        for d in (25, 50, 75, 100): r[k - d] -= c
    return r[:100]
def conj(a):                                    # x -> x^(-1)
    r = [0] * 125
    for i, x in enumerate(a): r[(-i) % 125] += x
    for k in range(124, 99, -1):
        c = r[k]; r[k] = 0
        for d in (25, 50, 75, 100): r[k - d] -= c
    return r[:100]
def trace(a):                                   # Tr(x^b) = 100, -25, 0 for b = 0; 25 | b, b != 0; otherwise (0 <= b < 100)
    return 100 * a[0] - 25 * (a[25] + a[50] + a[75])
def tform(a):
    S = [sum(a[b] for b in range(100) if b % 25 == r) for r in range(25)]
    return 125 * sum(c * c for c in a) - 25 * sum(s * s for s in S)
rnd = random.Random(20261223); ok1 = ok2 = True
for it in range(200):
    a = [rnd.randint(-9, 9) if rnd.random() < 0.3 else 0 for _ in range(100)]
    t = tform(a)
    if t != trace(polmul(a, conj(a))): ok1 = False
    if t < 25 * sum(c * c for c in a): ok2 = False
chk("Lemma 3.7(1): t(a) equals the trace of a * conj(a) (200 random a, exact arithmetic in A)", ok1)
chk("Lemma 3.7(1): t(a) >= 25 sum c_b^2 (same 200 elements)", ok2)
e = [0] * 100
for b in (0, 25, 50, 75): e[b] = 1
chk("equality t(a) = 25 sum c_b^2 for a = 1 + x^25 + x^50 + x^75", tform(e) == 25 * 4, tform(e))
def det3(Cm):
    def m(a, b): return polmul(a, b)
    def sub(a, b): return [x - y for x, y in zip(a, b)]
    def add(a, b): return [x + y for x, y in zip(a, b)]
    (a, b, c), (d, e_, f), (g, h, i) = Cm
    return add(sub(m(a, sub(m(e_, i), m(f, h))), m(b, sub(m(d, i), m(f, g)))), m(c, sub(m(d, h), m(e_, g))))
ok3 = True
for it in range(30):
    Cm = [[[rnd.randint(-3, 3) if rnd.random() < 0.1 else 0 for _ in range(100)] for _ in range(3)] for _ in range(3)]
    U = math.prod(sum(sum(abs(c) for c in ent) ** 2 for ent in row) for row in Cm)
    if any(c * c > 4 * U for c in det3(Cm)): ok3 = False
chk("Lemma 3.7(2): c_b^2 <= 4U for the determinant of 30 random matrices of size 3 over A", ok3)

# ---------------------------------------------------------------- Section 4: the polynomial psi and the final arithmetic
print("== Section 4")
b = [Fr(183881567, 1250000), Fr(-1195938079, 500000), Fr(853604753, 50000), Fr(-6857090559, 100000),
     Fr(102518291, 625), Fr(-1113212989, 5000), Fr(1350178311, 10000)]
psi1 = sum(bk * Fr(1, 4) ** k for k, bk in enumerate(b))
chk("psi(1) = 5120000067/5120000000", psi1 == Fr(5120000067, 5120000000), psi1)
chk("c = 0.392578125 = 201/512 > 0", Fr(392578125, 10 ** 9) == Fr(201, 512))
# with the numbers stated in the note: midpoints and radii of the two balls, the two upper bounds
hR_up = Fr(237076309246444, 10 ** 14) * 10 ** 125 + 5 * 10 ** 110
G_lo = Fr(619380474943, 10 ** 11) * 10 ** 114 - Fr(31, 10) * 10 ** 102
neg = Fr(46305, 10 ** 4) * 10 ** 106 + Fr(39702, 10 ** 4) * 10 ** 94
R_lo = 4 * (G_lo - neg) / psi1
h_up = hR_up / R_lo
chk("with the stated numbers: 4 (G - A1 zeta - A2 zeta) / psi(1) >= 2.4775e115", R_lo >= Fr(24775, 10 ** 4) * 10 ** 115, "%.10e" % float(R_lo))
chk("with the stated numbers: h < 9.5691e9", h_up < BOUND, "%.7f" % float(h_up))
chk("negative part / G < 10^-8", neg / G_lo < Fr(1, 10 ** 8), "%.4e" % float(neg / G_lo))
chk("log10(Y0) >= 7.0001 (the scan starts at 10^7.0001)", Y0 ** 10000 >= 10 ** 70001)
chk("6.6770e10 is about 10^10.82", abs(math.log10(6.6770e10) - 10.82) < 0.005, "%.4f" % math.log10(6.6770e10))
chk("upper end 9.569090556e9 < 9.5691e9", 9569090556 < BOUND)

# ---------------------------------------------------------------- Section 5 and 6: the primes l
print("== Sections 5, 6")
chk("orders of 2, 3, 7 modulo 125: 100, 100, 20", (order(2, 125), order(3, 125), order(7, 125)) == (100, 100, 20))
chk("2^100 > 9.5691e9, 3^100 > 9.5691e9, 7^20 > 9.5691e9", min(2 ** 100, 3 ** 100, 7 ** 20) > BOUND)
small = sieve(10 ** 5 + 1000)
lst = [(int(l), order(int(l), 125)) for l in small.tolist() if l != 5]
lst = [(l, f) for l, f in lst if f >= 2 and l ** f < BOUND]
f2 = [l for l, f in lst if f == 2]; f4 = [l for l, f in lst if f == 4]
chk("primes l != 5 with f >= 2 and l^f < 9.5691e9: 89", len(lst) == 89, len(lst))
chk("  (the sieve bound 10^5 suffices: 10^10 > 9.5691e9)", (10 ** 5) ** 2 > BOUND)
chk("  f = 2: 87 primes, all = 124 mod 125, the largest is 97499", len(f2) == 87 and all(l % 125 == 124 for l in f2) and max(f2) == 97499, (len(f2), max(f2)))
chk("  f = 4: 193 and 307", f4 == [193, 307], f4)
chk("  no other value of f", set(f for l, f in lst) == {2, 4})
chk("  all of them are odd and satisfy l^4 = 1 mod 125", all(l % 2 == 1 and pow(l, 4, 125) == 1 for l, f in lst))
chk("  101^5 > 9.5691e9 (the least prime of order 5 modulo 125 is excluded by the size)", order(101, 125) == 5 and 101 ** 5 > BOUND)
chk("6 generates (Z/625)^x modulo H (sigma generates G): order of 6 modulo 625 is 125", order(6, 625) == 125, order(6, 625))
chk("57641 + 4492313 = 4549954 and 2246737 + 2245576 = 4492313", 57641 + 4492313 == 4549954 and 2246737 + 2245576 == 4492313)
chk("9.5691e9 < 10^10", BOUND < 10 ** 10)

c8 = int((P[P < 10 ** 8] % 125 == 1).sum()) if P[-1] >= 10 ** 8 else None
if "--full" in sys.argv:
    # primes l = 1 mod 125 below 10^10: l = 1 + 250 k (l is odd), k = 1 .. 4*10^7 - 1; sieve by the primes below 10^5
    K = 4 * 10 ** 7; s = np.ones(K, dtype=bool); s[0] = False        # index k <-> l = 1 + 250 k ; k = 0 is l = 1
    for p in small[small < 10 ** 5].tolist():
        if p in (2, 5): continue
        k0 = (-pow(250, -1, p)) % p                                  # 1 + 250 k = 0 mod p
        s[k0::p] = False
        if (p - 1) % 250 == 0: s[(p - 1) // 250] = True              # p itself
    ks = np.nonzero(s)[0]; ell = 1 + 250 * ks
    c_a = int((ell < 10 ** 8).sum()); c_b = int(((ell >= 10 ** 8) & (ell < 49 * 10 ** 8)).sum()); c_c = int((ell >= 49 * 10 ** 8).sum())
    chk("primes = 1 mod 125 below 10^8: 57641", c_a == 57641, c_a)
    chk("primes = 1 mod 125 in [10^8, 4.9*10^9): 2246737 (luf_a.txt)", c_b == 2246737, c_b)
    chk("primes = 1 mod 125 in [4.9*10^9, 10^10): 2245576 (luf_b.txt)", c_c == 2245576, c_c)
    chk("primes = 1 mod 125 in [10^8, 10^10): 4492313", c_b + c_c == 4492313, c_b + c_c)
    # spot check of the sieve against the Miller-Rabin test
    rs = random.Random(1); smp = [1 + 250 * rs.randrange(1, K) for _ in range(20000)]
    chk("  sieve agrees with a Miller-Rabin test on 20000 random l = 1 mod 250", all(bool(s[(x - 1) // 250]) == isprime(x) for x in smp))

print("NG = %d" % NG)
sys.exit(1 if NG else 0)
