"""Arithmetic claims of class_number_one.tex, own code (sympy, mpmath).  Printed, not asserted."""
from fractions import Fraction as Fr
from math import gcd
import mpmath as mp
from sympy import isprime, primerange, n_order, primitive_root

mp.mp.dps = 40
F = {23: (23, 1), 29: (29, 1), 31: (31, 1), 37: (37, 1), 41: (41, 1), 43: (43, 1), 47: (47, 1),
     49: (7, 2), 53: (53, 1), 59: (59, 1), 81: (3, 4), 125: (5, 3)}
def ok(b): return 'OK' if b else 'MISMATCH'

print("== generators g (line 162): g generates (Z/M)^x ?")
gclaim = {23: 5, 31: 3, 43: 3, 49: 3, 41: 6, 47: 5}
for m, (p, n) in F.items():
    M = p ** (n + 1); g = gclaim.get(m, 2)
    print(f"m={m} M={M} g={g}: order {n_order(g, M)} = phi(M) {(p-1)*p**n}: {ok(n_order(g, M) == (p-1)*p**n)}; least primitive root {primitive_root(M)}")

print("== discriminant exponent and log rd (Lemma 2.1(1), Table 3)")
rd_claim = {23: '5.9983367610', 29: '6.5023643614', 49: '5.4803183790', 81: '4.9369737417'}
for m, (p, n) in F.items():
    N = p ** n
    e = sum((j + 1) * (p - 1) * p ** (j - 1) for j in range(1, n + 1))
    # recount from characters: characters of the cyclic group of order N, conductor p^(j+1) for order p^j
    e2 = sum((p ** j - p ** (j - 1)) * (j + 1) for j in range(1, n + 1))
    lrd = mp.mpf(e) / N * mp.log(p)
    s = f"m={m}: e={e} (recount {e2}) log rd = {mp.nstr(lrd, 15)}"
    if m in rd_claim:
        s += f"  claim <= {rd_claim[m]}: {ok(lrd <= mp.mpf(rd_claim[m]) and mp.mpf(rd_claim[m]) - lrd < mp.mpf('1e-10'))}"
    print(s)

print("== Table 3: 2c sqrt(pi)/(dB) with the rounded B (should be slightly above or equal to the last column)")
for m, c, B, h in [(23, 60, '0.3068684', '30.1354'), (29, 80, '0.2285484', '42.7877'), (49, 80, '0.0380603', '152.0639'),
                   (81, 100, '0.0438183', '99.8767')]:
    d = m
    val = 2 * c * mp.sqrt(mp.pi) / (d * mp.mpf(B))
    print(f"m={m}: 2c sqrt(pi)/(dB) = {mp.nstr(val, 10)}, table {h}")
print("pi/2 + gamma + log 8 pi =", mp.nstr(mp.pi / 2 + mp.euler + mp.log(8 * mp.pi), 12))

print("== Section 7, first four fields")
for m, t_claim, lst in [(23, 47, {2: 11, 3: 11, 5: 22}), (29, 59, {2: 28, 3: 28, 5: 14, 7: 7}),
                        (49, 197, {2: 21, 3: 42, 5: 42, 11: 21, 13: 14}), (81, 163, {2: 54, 5: 54, 7: 27, 11: 54})]:
    p, n = F[m]
    t = next(q for q in primerange(2, 10**4) if q % m == 1)
    ells = {l: n_order(l, m) for l in primerange(2, 10**3) if l * l < t and m % l}
    print(f"m={m}: t={t} ({ok(t == t_claim)}); l with l^2<t and orders {ells} ({ok(ells == lst)}); "
          f"all l^f > t: {all(l ** f > t for l, f in ells.items())}")

print("== order of 2 (line 803) and 2^f vs B")
Bs = {31: 444.9206, 37: 10656.72, 41: 65647.61, 43: 66467.43, 47: 144939.68, 53: 7.7426e9, 59: 7.6823020e10, 125: 9.5691e9}
for m in Bs:
    f = n_order(2, m)
    print(f"m={m}: ord 2 = {f}, 2^f > B: {2 ** f > Bs[m]}")

print("== Table 5 for m <= 47 (bounds of Remark 5.5 / Prop 6.4 proof, and the new ones)")
old = {31: 445.158, 37: 10731.548, 41: 67081.618, 43: 67100.600, 47: 146459.914}
claims = {31: (2, 1), 37: (37, 1), 41: (165, 2), 43: (165, 1), 47: (293, 1)}
for m in old:
    for lab, B in (('old', old[m]), ('new', Bs[m])):
        L = [l for l in primerange(3, int(B) + 2) if m % l and l ** n_order(l, m) < B]
        one = [l for l in L if l % m == 1]; more = [(l, n_order(l, m)) for l in L if l % m != 1]
        print(f"m={m} {lab} B={B}: l=1 mod m: {len(one)}, f>=2: {more}, largest l {max(L)}"
              + (f"  claim {claims[m]}: {ok((len(one), len(more)) == claims[m])}" if lab == 'old' else ''))

print("== f >= 2 for m = 53 (l^f < 1e11), 59 (l^f < B), 125 (l^f < B)")
for m, B in [(53, 1e11), (53, 7.7426e9), (59, 7.6823020e10), (125, 9.5691e9)]:
    fs = {}
    for l in primerange(3, int(B ** 0.5) + 2):
        if m % l == 0 or l % m == 1:
            continue
        f = n_order(l, m)
        if l ** f < B:
            fs.setdefault(f, []).append(l)
    print(f"m={m} B={B}: counts by f: {{{', '.join(f'{f}: {len(v)}' for f, v in sorted(fs.items()))}}}, total {sum(map(len, fs.values()))}"
          + (f"; f=4 primes {fs.get(4)}" if m == 125 else '') + (f"; max {max(max(v) for v in fs.values())}" if fs else ''))
print("m=53: orders of 3, 5, 7:", [n_order(l, 53) for l in (3, 5, 7)])
print("m=59: least prime of order 29:", next(l for l in primerange(3, 100) if n_order(l, 59) == 29), "3^29 =", 3 ** 29)
print("m=125: odd l != 5, l < 100, with l^f < B and f >= 5:",
      [l for l in primerange(3, 100) if l != 5 and n_order(l, 125) >= 5 and l ** n_order(l, 125) < 9.5691e9])
print("m=125: 99^5, 100^5 vs B:", 99 ** 5, 100 ** 5)
print("m=125: every l in the 89 with l^4 = 1 mod 125?",
      all(pow(l, 4, 125) == 1 for l in primerange(3, 10**5) if l != 5 and l % 125 != 1 and l ** n_order(l, 125) < 9.5691e9))

print("== psi(1)")
u = Fr(1, 2)
psi4 = Fr(156567, 2500000) + Fr(398679, 100000) * u**2 - Fr(2373, 2500) * u**4
b = [Fr(183881567, 1250000), Fr(-1195938079, 500000), Fr(853604753, 50000), Fr(-6857090559, 100000),
     Fr(102518291, 625), Fr(-1113212989, 5000), Fr(1350178311, 10000)]
psi12 = sum(bk * u ** (2 * k) for k, bk in enumerate(b))
print("psi4(1) =", psi4, float(psi4), " psi12(1) =", psi12, float(psi12))

print("== Table 1 last column = sums of Table 5")
for m, a, c, tot in [(31, 2, 1, 3), (37, 37, 1, 38), (41, 165, 2, 167), (43, 165, 1, 166), (47, 293, 1, 294),
                     (53, 79192515, 528, 79193043), (59, 58012365, 422, 58012787), (125, 4549954, 89, 4550043)]:
    print(f"m={m}: {a}+{c} = {a + c} vs {tot}: {ok(a + c == tot)}")
print("57641 + 4492313 =", 57641 + 4492313)
print("== line 833: 58 * 2^47 < 2^53:", 58 * 2**47 < 2**53, " (58*2^47 = %d, 2^53 = %d)" % (58 * 2**47, 2**53))

print("== Corollary 1.2: prime powers <= 59")
pp = sorted({q ** k for q in primerange(2, 60) for k in range(1, 7) if q ** k <= 59})
known = {2, 4, 8, 16, 32, 64, 3, 9, 27, 5, 25, 7, 11, 13, 17, 19}
new = {23, 29, 31, 37, 41, 43, 47, 49, 53, 59}
print(pp, len(pp), " equal to (known - {64}) | new:", set(pp) == (known - {64}) | new)

print("== Lemma 2.1(5) bound (|eta_i| <= p-1): numerically for p = 7, n = 2")
p, n = 7, 2; M = p ** (n + 1); N = p ** n; g = 3
H = [x for x in range(1, M) if pow(x, p - 1, M) == 1]
eta = [sum(mp.cos(2 * mp.pi * pow(g, i, M) * a / M) for a in H) for i in range(N)]
print("max |eta_i| =", mp.nstr(max(abs(x) for x in eta), 8), "<= p-1 =", p - 1)

print("== Remark 4.12 / Table 2: t and |T|-t (pivots) from the records")
for m, T, t, piv in [(53, 126761, 862, 125899), (59, 58566, 823, 57743), (125, 251373, 313, 251060)]:
    print(f"m={m}: |T| - t = {T - t}, pivots recorded {piv}: {ok(T - t == piv)}")
