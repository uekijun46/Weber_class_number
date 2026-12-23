# Audit of paper/class_number_one.tex: cheap arithmetic facts, recomputed independently.
# Uses sympy (primes) and python-flint (Arb) only.  Every check prints OK or MISMATCH; the exit status is 1 if any check fails.
import sys
from math import isqrt
from sympy import primerange, isprime, n_order, nextprime, factorint
from flint import arb, ctx, fmpq

bad = []
def check(name, got, want):
    ok = (got == want)
    print(("OK       " if ok else "MISMATCH ") + name + ": got " + str(got) + (", target has " + str(want) if not ok else ""))
    if not ok: bad.append(name)

FIELDS = {23: (23, 1), 29: (29, 1), 31: (31, 1), 37: (37, 1), 41: (41, 1), 43: (43, 1), 47: (47, 1), 49: (7, 2),
          53: (53, 1), 59: (59, 1), 81: (3, 4), 125: (5, 3)}

print("== generators g of (Z/M)^x, M = p^(n+1): least primitive root (as relations/field.py chooses) vs the target, section 2")
G_TARGET = {23: 5, 31: 3, 43: 3, 49: 3, 41: 6, 47: 5, 29: 2, 37: 2, 53: 2, 59: 2, 81: 2, 125: 2}
for m, (p, n) in FIELDS.items():
    M = p ** (n + 1); phi = (p - 1) * p ** n
    g = next(x for x in range(2, M) if x % p and n_order(x, M) == phi)
    check("g for m=%d" % m, g, G_TARGET[m])

print("== Lemma 2.1(1): e = sum_{j=1..n} (j+1)(p-1)p^(j-1); conductor-discriminant count done directly from characters")
E_SRC = {81: 364, 49: 138, 29: 56, 125: 468}
for m, (p, n) in FIELDS.items():
    e = sum((j + 1) * (p - 1) * p ** (j - 1) for j in range(1, n + 1))
    # direct: the characters of G = Z/p^n; a character of order p^j (j >= 1) has conductor p^(j+1); there are phi(p^j) of them
    e2 = sum((j + 1) * (p ** j - p ** (j - 1)) for j in range(1, n + 1))
    check("e formula = direct count, m=%d" % m, e, e2)
    if m in E_SRC: check("e for m=%d (source value)" % m, e, E_SRC[m])
    if n == 1: check("e = 2(p-1), m=%d" % m, e, 2 * (p - 1))

print("== Table 3 (tab:miller): log rd(k_m) rounded up to 10 decimals; 2c sqrt(pi)/(d B) with the rounded B")
ctx.prec = 200
MILLER = {23: (60, "5.9983367610", "1.2660224223", "0.3068684", "30.1354"),
          29: (80, "6.5023643614", "1.2651137825", "0.2285484", "42.7877"),
          49: (80, "5.4803183790", "1.2651137825", "0.0380603", "152.0639"),
          81: (100, "4.9369737417", "1.2646927462", "0.0438183", "99.8767")}
def ceil_dec(x, d):      # least multiple of 10^-d that is >= the ball x (x not an exact multiple)
    y = x * arb(10) ** d
    f = int(y.floor().unique_fmpz()) if y.floor().unique_fmpz() is not None else None
    return f + 1
const = arb.pi() / 2 + arb.const_euler() + (8 * arb.pi()).log()
print("   pi/2 + gamma + log 8pi =", const.str(15))
for m, (c, lrd, I, B, h) in MILLER.items():
    p, n = FIELDS[m]
    e = sum((j + 1) * (p - 1) * p ** (j - 1) for j in range(1, n + 1))
    x = arb(e) / arb(p ** n) * arb(p).log()
    up = ceil_dec(x, 10)
    check("log rd(k_%d) rounded up (10 decimals)" % m, "%d.%010d" % (up // 10 ** 10, up % 10 ** 10), lrd)
    # the bound that the rounded B gives; the target's h is computed from B before rounding, so it must be <= this one
    hb = 2 * c * arb.pi().sqrt() / (p ** n * arb(fmpq(int(B.replace(".", "")), 10 ** 7)))
    print("   m=%d: 2c sqrt(pi)/(dB) with the rounded B = %s, target h < %s, consistent: %s" % (m, hb.str(9), h, bool(hb > arb(fmpq(int(h.replace(".", "")), 10 ** 4)) - arb("0.002") and arb(fmpq(int(h.replace(".", "")), 10 ** 4)) <= hb + arb("0.0001"))))
    # the partial sum that the stated B needs: Sigma >= B - const + lrd + I
    need = arb(B) - const + arb(lrd) + arb(I)
    print("   m=%d: the partial sum must be >= %s (source: 81: 0.8733014006, 49: 1.4113091085, 29: 2.6238431599)" % (m, need.str(11)))

print("== section 7, first four fields: t = least prime = 1 mod m; primes l not dividing m with l^2 < t; orders; l^f > t")
T_TARGET = {23: (47, [2, 3, 5], [11, 11, 22], "30.1354"), 29: (59, [2, 3, 5, 7], [28, 28, 14, 7], "42.7877"),
            49: (197, [2, 3, 5, 11, 13], [21, 42, 42, 21, 14], "152.0639"), 81: (163, [2, 5, 7, 11], [54, 54, 27, 54], "99.8767")}
for m, (t, ls, fs, hb) in T_TARGET.items():
    p, n = FIELDS[m]
    q = m + 1
    while not isprime(q): q += m
    check("t for m=%d" % m, q, t)
    L = [l for l in primerange(2, isqrt(t) + 2) if l != p and l * l < t]
    check("primes l with l^2 < t, m=%d" % m, L, ls)
    check("orders mod %d" % m, [n_order(l, m) for l in L], fs)
    check("l^f > t for all, m=%d" % m, all(l ** n_order(l, m) > t for l in L), True)
    check("bound < t, m=%d" % m, float(hb) < t, True)

print("== section 7, the other eight fields: order of 2 mod m and 2^f against the bound B")
BOUND = {31: 445.158, 37: 10731.548, 41: 67081.618, 43: 67100.600, 47: 146459.914, 53: 7.7426e9, 59: 7.6823020e10, 125: 9.5691e9}
O2 = {31: 5, 37: 36, 41: 20, 43: 14, 47: 23, 53: 52, 59: 58, 125: 100}
small2 = []
for m in BOUND:
    f = n_order(2, m)
    check("order of 2 mod %d" % m, f, O2[m])
    if 2 ** f <= BOUND[m]: small2.append(m)
check("the m with 2^f <= B", small2, [31, 43])

print("== Table 5 (tab:ell), m <= 47: odd primes l != p with l^f < B")
ELL = {31: (2, 1, {5: 3}, 373), 37: (37, 1, {73: 2}, 10657), 41: (165, 2, {3: 8, 163: 2}, 66749),
       43: (165, 1, {257: 2}, 66221), 47: (293, 1, {281: 2}, 146359)}
TOTAL = {31: 3, 37: 38, 41: 167, 43: 166, 47: 294, 53: 79193043, 59: 58012787, 125: 4550043}
for m, (n1, n2, f2, lmax) in ELL.items():
    B = BOUND[m]
    L = [(l, n_order(l, m)) for l in primerange(3, int(B) + 1) if l != m]
    L = [(l, f) for l, f in L if l ** f < B]
    one = [l for l, f in L if f == 1]; two = {l: f for l, f in L if f >= 2}
    check("m=%d: number with l = 1 mod m" % m, len(one), n1)
    check("m=%d: number with f >= 2" % m, len(two), n2)
    check("m=%d: the primes with f >= 2" % m, two, f2)
    check("m=%d: largest l" % m, max(l for l, f in L), lmax)
    check("m=%d: Table 1, last column" % m, len(L), TOTAL[m])
check("sum 79192515 + 528", 79192515 + 528, TOTAL[53])
check("sum 58012365 + 422", 58012365 + 422, TOTAL[59])
check("sum 4549954 + 89", 4549954 + 89, TOTAL[125])
check("sum 57641 + 4492313", 57641 + 4492313, 4549954)

print("== m = 53: odd primes l != 53 with f >= 2")
def f_ge2(m, p, B):
    out = []
    for l in primerange(3, isqrt(int(B)) + 2):
        if l == p: continue
        f = n_order(l, m)
        if f >= 2 and l ** f < B: out.append((l, f))
    return out
a = f_ge2(53, 53, 10 ** 11); b = f_ge2(53, 53, 7.7426e9)
check("m=53: number with f >= 2 and l^f < 10^11", len(a), 528)
print("   m=53: number with f >= 2 and l^f < 7.7426e9 (the bound B): %d; orders that occur below 10^11: %s" % (len(b), sorted(set(f for l, f in a))))

print("== m = 59")
a = f_ge2(59, 59, 7.6823020e10); b = f_ge2(59, 59, 2.78e5 ** 2); c = f_ge2(59, 59, 8.1e10)
check("m=59: number with f >= 2 and l^f < B", len(a), 422)
print("   m=59: with l^f < (2.78e5)^2: %d; with l^f < 8.1e10: %d; orders that occur: %s" % (len(b), len(c), sorted(set(f for l, f in c))))
check("m=59: divisors of 58", sorted(d for d in range(1, 59) if 58 % d == 0), [1, 2, 29, 58])
l29 = next(l for l in primerange(2, 1000) if l != 59 and n_order(l, 59) == 29)
check("m=59: least prime of order 29", l29, 3)
check("m=59: 3^29 > B", 3 ** 29 > 7.6823020e10, True)
check("m=59: least odd prime of order 58 has l^58 > B", min(l for l in primerange(3, 1000) if l != 59 and n_order(l, 59) == 58) ** 58 > 7.6823020e10, True)

print("== m = 5^3")
B = 9.5691e9
a = f_ge2(125, 5, B)
check("m=125: number with f >= 2 and l^f < B", len(a), 89)
check("m=125: orders that occur", sorted(set(f for l, f in a)), [2, 4])
check("m=125: the primes with f = 4", [l for l, f in a if f == 4], [193, 307])
f2 = [l for l, f in a if f == 2]
check("m=125: number with f = 2, all = 124 mod 125, largest", (len(f2), all(l % 125 == 124 for l in f2), max(f2)), (87, True, 97499))
check("m=125: every odd prime l < 100, l != 5, has f >= 5 and l^f > B", all(n_order(l, 125) >= 5 and l ** n_order(l, 125) > B for l in primerange(3, 100) if l != 5), True)
check("m=125: f >= 5 and l^f < B imply l < 100 (99^5 < B < 100^5)", 99 ** 5 < B < 100 ** 5, True)
check("m=125: l^4 = 1 mod 125 for the 89 primes", all(pow(l, 4, 125) == 1 for l, f in a), True)
check("m=125: orders of 2, 3, 7", [n_order(l, 125) for l in (2, 3, 7)], [100, 100, 20])

print("== Corollary 1.2: the prime powers m <= 59")
pp = sorted(m for m in range(2, 60) if len(factorint(m)) == 1)
known = [2, 4, 8, 16, 32, 64, 128, 3, 9, 27, 5, 25, 7, 11, 13, 17, 19]
new = [23, 29, 31, 37, 41, 43, 47, 49, 53, 59]
check("prime powers <= 59 = (known list minus 2^6, 2^7) + the ten new ones", pp, sorted([x for x in known if x not in (64, 128)] + new))
check("number of prime powers <= 59", len(pp), 25)
check("the twelve fields of Theorem 1.1 minus the ten = {3^4, 5^3}", sorted(set(FIELDS) - set(new)), [81, 125])

print("== section 8: 58 * 2^47 < 2^53, and the general condition (p-1) 2^31 2^16 < 2^53")
check("58 * 2^47 < 2^53", 58 * 2 ** 47 < 2 ** 53, True)
check("52 * 2^47 < 2^53", 52 * 2 ** 47 < 2 ** 53, True)

print("== psi(1) and the sums of the negative terms (sources: paper/k53.tex, paper/k125.tex, kernel2/out/R_k59_1e6_deg4.txt)")
psi4 = [fmpq(156567, 2500000), fmpq(398679, 100000), fmpq(-2373, 2500)]
psi12 = [fmpq(183881567, 1250000), fmpq(-1195938079, 500000), fmpq(853604753, 50000), fmpq(-6857090559, 100000),
         fmpq(102518291, 625), fmpq(-1113212989, 5000), fmpq(1350178311, 10000)]
u2 = fmpq(1, 4)
check("psi_4(1)", sum(b * u2 ** k for k, b in enumerate(psi4)), fmpq(9999993, 10000000))
check("psi_12(1)", sum(b * u2 ** k for k, b in enumerate(psi12)), fmpq(5120000067, 5120000000))
check("m=53: 6.9766e60 + 1.2130e58 <= 6.9888e60", 6.9766e60 + 1.2130e58 <= 6.9888e60, True)
check("m=125: 4.6305e106 + 3.9702e94 <= 4.6306e106", 4.6305e106 + 3.9702e94 <= 4.6306e106, True)
check("m=59: (1.07311e72 + 2.05e66) + (8.67534e67 + 1.03e61) <= 1.0733e72", 1.07311e72 + 2.05e66 + 8.67534e67 + 1.03e61 <= 1.0733e72, True)
check("m=59: lower end of [2.32070748776e73 +/- 3.44e61] >= 2.3207074e73", 2.32070748776e73 - 3.44e61 >= 2.3207074e73, True)
check("m=59: upper end of [7.682301962e10 +/- 2.62] < 7.6823020e10", 7.682301962e10 + 2.62 < 7.6823020e10, True)
check("m=53: 3.15516724645e62 - 4e50 >= 3.1551672e62", 3.15516724645e62 - 4e50 >= 3.1551672e62, True)
check("m=125: 6.19380474943e114 - 3.1e102 >= 6.1938047e114", 6.19380474943e114 - 3.1e102 >= 6.1938047e114, True)
check("m=53: 7.74252248e9 < 7.7426e9", 7.74252248e9 < 7.7426e9, True)
check("m=125: 9.569090556e9 < 9.5691e9", 9.569090556e9 < 9.5691e9, True)
print("   the bound that the ROUNDED columns of Table 4 give (psi(1) hR / (4 (G - NEG))); hR from the sources:")
for m, hR, p1, G, NEG, hb in ((53, 9.55514842504206e72, 0.9999993, 3.1551672e62, 6.9888e60, 7.7426e9),
                              (59, 6.80156954607108e84, 0.9999993, 2.3207074e73, 1.0733e72, 7.6823020e10),
                              (125, 2.37076309246444e125, 5120000067 / 5120000000, 6.1938047e114, 4.6306e106, 9.5691e9),
                              (31, 6.17365682741e34, 1, 3.4715515e31, 4.435e28, 445.158), (37, 4.17279488647e44, 1, 9.8147454e39, 9.389e37, 10731.548),
                              (41, 3.77395330770e51, 1, 1.4432763e46, 3.680e44, 67081.618), (43, 8.88865724859e55, 1, 3.3498195e50, 3.813e48, 67100.600),
                              (47, 9.66585379953e62, 1, 1.6690547e57, 1.914e55, 146459.914)):
        v = p1 * hR / (4 * (G - NEG))
        print("   m=%d: %.9g; target h < %.9g; the rounded columns %s the last column" % (m, v, hb, "give" if v <= hb else "DO NOT give"))

print()
print("failed checks:", bad if bad else "none")
sys.exit(1 if bad else 0)
