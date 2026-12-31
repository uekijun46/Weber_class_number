#!/usr/bin/env python3
"""Audit v4: small arithmetic checks for the note "Class number one for some layers ..."
(PDF of 2027-01-01).  Written by the auditor; uses no program of the repository.
Exact integer arithmetic only, except where a line says "float".
No assert is used: every check prints OK or MISMATCH, and the mismatches are counted at the end.

Usage: python3 check_arith.py [path of the local copy of the public repository class-number-one]
"""
import sys, math, re, os
from fractions import Fraction
from itertools import count

REPO = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/class-number-one'
NBAD = 0

def report(name, got, want):
    global NBAD
    ok = (got == want)
    if not ok:
        NBAD += 1
    print(f"{'OK      ' if ok else 'MISMATCH'} {name}: computed {got}" + ('' if ok else f", note {want}"))

def is_prime(n):
    """Deterministic Miller-Rabin for n < 3.3e24 (bases: the first 13 primes)."""
    if n < 2:
        return False
    small = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41)
    for q in small:
        if n % q == 0:
            return n == q
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2; s += 1
    for a in small:
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True

def order(a, m):
    a %= m
    if math.gcd(a, m) != 1:
        return None
    k, x = 1, a
    while x != 1:
        x = x * a % m; k += 1
    return k

FIELDS = {  # label: (p, n, g)
    '23': (23, 1, 5), '29': (29, 1, 2), '7^2': (7, 2, 3), '3^4': (3, 4, 2),
    '31': (31, 1, 3), '37': (37, 1, 2), '41': (41, 1, 6), '43': (43, 1, 3),
    '47': (47, 1, 5), '53': (53, 1, 2), '59': (59, 1, 2), '5^3': (5, 3, 2),
}

print('== A. generators g of (Z/p^{n+1})^x (Section 2) ==')
for lab, (p, n, g) in FIELDS.items():
    M = p ** (n + 1)
    report(f'p^n={lab}: order of g={g} mod {M}', order(g, M), (p - 1) * p ** n)

def split(q, p, n):
    return q != p and pow(q, p - 1, p ** (n + 1)) == 1

print()
print('== B. the two examples (after Definition 4.1 and after Definition 4.7) ==')
def norm_exact(p, n, g, c, coeffs):
    """Exact norm of c + sum a_i eta_i in k_{p^n}, by the Chinese remainder theorem over
    primes L = 1 mod p^{n+1}; the bound is that of Lemma 2.1(5)."""
    M, d = p ** (n + 1), p ** n
    bound = (abs(c) + (p - 1) * sum(abs(a) for a in coeffs.values())) ** d
    H = sorted({pow(g, d * k, M) for k in range(p - 1)})
    mods, res = [], []
    prod = 1
    L = 1
    while prod <= 2 * bound:
        L += M
        if not is_prime(L):
            continue
        # element z of order M in F_L
        for b in range(2, 1000):
            z = pow(b, (L - 1) // M, L)
            if pow(z, M // p, L) != 1:
                break
        rho = [sum(pow(z, pow(g, i, M) * a % M, L) for a in H) % L for i in range(d)]
        val = 1
        for j in range(d):
            val = val * (c + sum(a * rho[(i + j) % d] for i, a in coeffs.items())) % L
        mods.append(L); res.append(val); prod *= L
    # CRT
    x, m = 0, 1
    for r, L in zip(res, mods):
        t = (r - x) * pow(m, -1, L) % L
        x += m * t; m *= L
    if x > m // 2:
        x -= m
    return x, len(mods), len(H)

x, nm, nh = norm_exact(23, 1, 5, 0, {1: -1, 16: 1, 17: -1, 19: -1, 20: 1})
print(f'   k_23: N(-eta_1+eta_16-eta_17-eta_19+eta_20) = {x}  ({nm} CRT primes, |H| = {nh})')
report('k_23 example: |N| = 7669*246319*1047779', abs(x), 7669 * 246319 * 1047779)
for q in (7669, 246319, 1047779):
    report(f'   {q} prime and split in k_23', (is_prime(q), split(q, 23, 1)), (True, True))
x, nm, nh = norm_exact(31, 1, 3, -2, {0: 1, 2: 1, 17: 1, 25: -1})
print(f'   k_31: N(-2+eta_0+eta_2+eta_17-eta_25) = {x}  ({nm} CRT primes, |H| = {nh})')
report('k_31 example: N = -85903*478139*926633', x, -85903 * 478139 * 926633)
for q in (85903, 478139, 926633):
    report(f'   {q} prime and split in k_31', (is_prime(q), split(q, 31, 1)), (True, True))

def grep_line(path, pat):
    try:
        with open(path) as f:
            return [l.rstrip('\n') for l in f if re.search(pat, l)]
    except OSError as e:
        return [f'(cannot open: {e})']
l23 = grep_line(os.path.join(REPO, 'step1/data/k23/rows_1000000_25000000.txt'), r'^1047779 ')
print('   row for q=1047779 in the k_23 certificate of the public repository:', l23)
report('k_23 example is the row for q = 1047779', l23, ['1047779 | 0 | 1:-1 16:1 17:-1 19:-1 20:1 | 7669^1 246319^1 1047779^1'])
l31 = grep_line(os.path.join(REPO, 'step1/data/k31/span_cert.txt'), r'85903\^1 478139\^1 926633\^1')
print('   row in the k_31 certificate of the public repository:', l31)
report('k_31 example is a row of span_cert.txt', l31, ['-2 | 0:1 2:1 17:1 25:-1 | 85903^1 478139^1 926633^1'])

print()
print('== C. Section 7 ==')
miller_bound = {'23': Fraction('30.1354'), '29': Fraction('42.7877'), '7^2': Fraction('152.0639'), '3^4': Fraction('99.8767')}
note_t = {'23': 47, '29': 59, '7^2': 197, '3^4': 163}
note_orders = {'23': {2: 11, 3: 11, 5: 22}, '29': {2: 28, 3: 28, 5: 14, 7: 7},
               '7^2': {2: 21, 3: 42, 5: 42, 11: 21, 13: 14}, '3^4': {2: 54, 5: 54, 7: 27, 11: 54}}
for lab in ('23', '29', '7^2', '3^4'):
    p, n, g = FIELDS[lab]; d = p ** n
    t = next(x for x in count(d + 1, d) if is_prime(x))
    report(f'p^n={lab}: least prime = 1 mod p^n', t, note_t[lab])
    report(f'   bound {float(miller_bound[lab])} < t', miller_bound[lab] < t, True)
    ords = {l: order(l, d) for l in range(2, t) if is_prime(l) and l != p and l * l < t}
    report(f'   primes l with l^2 < t and their orders', ords, note_orders[lab])
    report(f'   l^f > t for all of them', all(l ** f > t for l, f in ords.items()), True)

B = {'31': Fraction('444.9206'), '37': Fraction('10656.72'), '41': Fraction('65647.61'), '43': Fraction('66467.43'),
     '47': Fraction('144939.68'), '53': Fraction('7.7426e9'), '59': Fraction('7.6823020e10'), '5^3': Fraction('9.5691e9')}
note_ord2 = {'31': 5, '37': 36, '41': 20, '43': 14, '47': 23, '53': 52, '59': 58, '5^3': 100}
exc = []
for lab in B:
    p, n, g = FIELDS[lab]; d = p ** n
    f = order(2, d)
    report(f'p^n={lab}: order of 2', f, note_ord2[lab])
    if not (2 ** f > B[lab]):
        exc.append(lab)
report('values with 2^f < B', exc, ['31', '43'])

print()
print('== D. Proposition 6.4, Table 5, last column of Table 1 ==')
tested = {'31': Fraction('445.158'), '37': Fraction('10731.548'), '41': Fraction('67081.618'),
          '43': Fraction('67100.600'), '47': Fraction('146459.914')}
note_t5 = {'31': (2, {5: 3}, 373), '37': (37, {73: 2}, 10657), '41': (165, {3: 8, 163: 2}, 66749),
           '43': (165, {257: 2}, 66221), '47': (293, {281: 2}, 146359)}
for lab, X in tested.items():
    p, n, g = FIELDS[lab]; d = p ** n
    report(f'p^n={lab}: tested bound > B', X > B[lab], True)
    one, ge2, largest = 0, {}, 0
    for l in range(3, int(X) + 1, 2):
        if l == p or not is_prime(l):
            continue
        f = order(l, d)
        if l ** f < X:
            largest = max(largest, l)
            if f == 1:
                one += 1
            else:
                ge2[l] = f
    report(f'   (#l=1 mod p^n, primes with f>=2, largest l) below {float(X)}', (one, ge2, largest), note_t5[lab])
    # the same count with B instead of the tested bound (for information)
    oneB = sum(1 for l in range(d + 1, int(B[lab]) + 1, d) if is_prime(l))
    print(f'      for information: primes l = 1 mod p^n below B itself: {oneB}')

def divisors(m):
    return [k for k in range(1, m + 1) if m % k == 0]
# p^n = 53
ordset = sorted({order(a, 53) for a in range(1, 53)})
report('p^n=53: possible orders', ordset, [1, 2, 4, 13, 26, 52])
cand = [l for l in range(3, 1000, 2) if is_prime(l) and l != 53 and l ** 13 < B['53']]
report('   odd primes l != 53 with l^13 < B', cand, [3, 5])
report('   orders of 3 and 5 mod 53', (order(3, 53), order(5, 53)), (52, 52))
report('   3^52 > B and 5^52 > B', (3 ** 52 > B['53'], 5 ** 52 > B['53']), (True, True))
bad = [l for l in range(3, 400000, 2) if is_prime(l) and l != 53 and order(l, 53) >= 13 and l ** order(l, 53) < Fraction(10) ** 11]
report('   odd primes with f >= 13 and l^f < 10^11 (none expected)', bad, [])
f2 = [l for l in range(3, 316228, 2) if is_prime(l) and l != 53 and order(l, 53) in (2, 4) and l ** order(l, 53) < 10 ** 11]
report('   number of primes with f in {2,4} and l^f < 10^11', len(f2), 528)
print('      of these, f = 4:', [l for l in f2 if order(l, 53) == 4])
# p^n = 59
ordset = sorted({order(a, 59) for a in range(1, 59)})
report('p^n=59: possible orders', ordset, [1, 2, 29, 58])
least29 = next(l for l in count(2) if is_prime(l) and l != 59 and order(l, 59) == 29)
report('   least prime of order 29', least29, 3)
report('   3^29 > B', 3 ** 29 > B['59'], True)
bad = [l for l in range(3, 400000, 2) if is_prime(l) and l != 59 and order(l, 59) >= 29 and l ** order(l, 59) < B['59']]
report('   odd primes with f in {29,58} and l^f < B (none expected)', bad, [])
f2 = [l for l in range(3, 300000, 2) if is_prime(l) and l != 59 and order(l, 59) == 2 and l * l < B['59']]
report('   number of primes with f = 2 and l^2 < B', len(f2), 422)
f2b = [l for l in range(3, 300000, 2) if is_prime(l) and l != 59 and order(l, 59) == 2 and l * l < Fraction('8.1e10')]
print(f'      for information: with l^2 < 8.1e10 instead of B: {len(f2b)}')
# p^n = 5^3
bad = [l for l in range(3, 100, 2) if is_prime(l) and l != 5 and order(l, 125) >= 5 and l ** order(l, 125) < B['5^3']]
report('p^n=5^3: odd primes l<100 with f >= 5 and l^f < B (none expected)', bad, [])
report('   f >= 5 and l^f < B imply l < 100', int(B['5^3']) < 100 ** 5, True)
f24 = [l for l in range(3, 100000, 2) if is_prime(l) and l != 5 and order(l, 125) in (2, 4) and l ** order(l, 125) < B['5^3']]
report('   number of primes with f in {2,4} and l^f < B', len(f24), 89)
f24b = [l for l in range(3, 100000, 2) if is_prime(l) and l != 5 and order(l, 125) in (2, 4) and l ** order(l, 125) < 10 ** 10]
print(f'      for information: with l^f < 10^10 instead of B: {len(f24b)}')
report('   bounds of the remarks exceed B: 10^11 > B_53, 8.1e10 > B_59, 10^10 > B_125',
       (10 ** 11 > B['53'], Fraction('8.1e10') > B['59'], 10 ** 10 > B['5^3']), (True, True, True))
t1 = {'31': (2, 1, 3), '37': (37, 1, 38), '41': (165, 2, 167), '43': (165, 1, 166), '47': (293, 1, 294),
      '53': (79192515, 528, 79193043), '59': (58012365, 422, 58012787), '5^3': (4549954, 89, 4550043)}
for lab, (a, b, s) in t1.items():
    report(f'Table 1 last column, p^n={lab}: {a}+{b}', a + b, s)
report('Proposition 4.4: 8160 + 16041617', 8160 + 16041617, 16049777)
report('Proposition 4.4(3): 29834 + 1', 29834 + 1, 29835)

print()
print('== E. coverage statements of Section 1 ==')
earlier = {2, 3, 4, 8, 16, 9, 5, 7, 27, 32, 64, 25, 11, 13, 17, 19, 128, 23}   # the list of Section 1.2
theorem = {29, 31, 37, 41, 43, 47, 49, 53, 59, 81, 125}
def prime_power(m):
    for q in range(2, m + 1):
        if is_prime(q) and m % q == 0:
            while m % q == 0:
                m //= q
            return m == 1
    return False
pp19 = {m for m in range(2, 20) if prime_power(m)}
report('prime powers <= 19 not in the list of Section 1.2', sorted(pp19 - earlier), [])
report('list of Section 1.2 = {prime powers <= 19} + {25,27,32,64,128} + {23}', earlier == pp19 | {25, 27, 32, 64, 128} | {23}, True)
primes59 = {q for q in range(2, 60) if is_prime(q)}
report('primes p <= 59 covered neither by Section 1.2 nor by Theorem 1.1', sorted(primes59 - earlier - theorem), [])
report('primes p <= 59 covered only through [CK26]', sorted(q for q in primes59 if q in earlier and q == 23), [23])
report('abstract: {p prime, 29 <= p <= 59} + {49, 81, 125} = Theorem 1.1', {q for q in primes59 if q >= 29} | {49, 81, 125} == theorem, True)
report('number of degrees in Theorem 1.1', len(theorem), 11)
report('twelve fields = 4 (Miller) + 8 (Friedman)', (len(theorem | {23}), len({23, 29, 49, 81}), len((theorem | {23}) - {23, 29, 49, 81})), (12, 4, 8))

print()
print('== F. discriminants, Table 3 (float comparison, not a proof) ==')
gamma = 0.57721566490153286
const = math.pi / 2 + gamma + math.log(8 * math.pi)
t3 = {'23': (60, 5.9983367610, 1.2660224223, 0.3068684, 30.1354), '29': (80, 6.5023643614, 1.2651137825, 0.2285484, 42.7877),
      '7^2': (80, 5.4803183790, 1.2651137825, 0.0380603, 152.0639), '3^4': (100, 4.9369737417, 1.2646927462, 0.0438183, 99.8767)}
for lab, (c, lrd, I, Bv, h) in t3.items():
    p, n, g = FIELDS[lab]; d = p ** n
    e = sum((j + 1) * (p - 1) * p ** (j - 1) for j in range(1, n + 1))
    # conductor-discriminant formula, independently: characters of (Z/p^{n+1})^x/H by conductor
    e2 = sum((j + 1) * (p ** j - p ** (j - 1)) for j in range(1, n + 1))
    lr = e / d * math.log(p)
    print(f'   p^n={lab}: e={e} (check {e2}), log rd = {lr:.10f} (table: <= {lrd}), table value is an upper bound: {lr <= lrd}, excess {lrd - lr:.2e}')
    hb = 2 * c * math.sqrt(math.pi) / (d * Bv)
    print(f'      2c sqrt(pi)/(d B_table) = {hb:.4f} (table h < {h}); the table value is computed before rounding, so it may be smaller by rounding: diff {hb - h:.2e}')
    print(f'      prime sum implied by the table: B + log rd + I - const >= {Bv + lrd + I - const:.7f}')
print('   k_23: aggregate_output.txt of the public repository gives prime sum >= 2.1990442041 for c=60;',
      f'const - logrd - I + sum = {const - 5.9983367610 - 1.2660224223 + 2.1990442041:.7f} (table B >= 0.3068684)')

print()
print('== G. Minkowski bound for p^n in {2, 3, 2^2} (float, for the sentence of Section 1.2) ==')
for name, d, D in (('k_2 = Q(sqrt 2)', 2, 8), ('k_3 (conductor 9)', 3, 81), ('k_4 = Q(zeta_16)^+', 4, 2048)):
    mb = math.factorial(d) / d ** d * math.sqrt(D)
    print(f'   {name}: degree {d}, discriminant {D}, Minkowski bound {mb:.4f}')
print('   k_3: residue degree of 2 = order of 2 in (Z/9)^x/{+-1} =', next(k for k in range(1, 7) if pow(2, k, 9) in (1, 8)))
print('   k_4: residue degree of 3 = order of 3 in (Z/16)^x/{+-1} =', next(k for k in range(1, 9) if pow(3, k, 16) in (1, 15)))

print()
print('== H. polynomials psi_4, psi_12 at s = 1 (u = 1/2), Remark 4.12 ==')
u2 = Fraction(1, 4)
psi4 = Fraction(156567, 2500000) + Fraction(398679, 100000) * u2 - Fraction(2373, 2500) * u2 ** 2
print('   psi_4(1) =', psi4, '=', float(psi4), ' positive:', psi4 > 0)
b = [Fraction(183881567, 1250000), -Fraction(1195938079, 500000), Fraction(853604753, 50000),
     -Fraction(6857090559, 100000), Fraction(102518291, 625), -Fraction(1113212989, 5000), Fraction(1350178311, 10000)]
psi12 = sum(bk * u2 ** k for k, bk in enumerate(b))
print('   psi_12(1) =', psi12, '=', float(psi12), ' positive:', psi12 > 0)
report('58 * 2^47 < 2^53', 58 * 2 ** 47 < 2 ** 53, True)
report('28943 and 29493 primes below 2^31 can reach 269981 and 275109 digits',
       (28943 * 31 * math.log10(2) > 269981, 29493 * 31 * math.log10(2) > 275109), (True, True))

print()
print('== I. split primes: small counts (sieve) ==')
def primes_upto(N):
    import numpy as np
    s = np.ones(N + 1, dtype=bool); s[:2] = False
    for i in range(2, int(N ** 0.5) + 1):
        if s[i]:
            s[i * i::i] = False
    return np.nonzero(s)[0]
try:
    import numpy as np
    P = primes_upto(50_000_000)
    def nsplit(p, n, lo, hi, incl=False):
        M = p ** (n + 1)
        H = np.array(sorted({pow(g0, p ** n * k, M) for g0 in [FIELDS[[l for l in FIELDS if FIELDS[l][:2] == (p, n)][0]][2]] for k in range(p - 1)}))
        Q = P[(P >= lo) & ((P <= hi) if incl else (P < hi))]
        return Q[np.isin(Q % M, H)]
    report('k_23: split q < 5e7', len(nsplit(23, 1, 0, 50_000_000)), 130425)
    report('k_23: split q < 3e4', len(nsplit(23, 1, 0, 30_000)), 150)
    report('k_29: split q < 1e5', len(nsplit(29, 1, 0, 100_000)), 327)
    s49 = nsplit(7, 2, 0, 22_000_000, incl=True)
    report('k_49: split q <= 2.2e7', len(s49), 28381)
    report('k_49: least split prime', int(s49[0]), 19)
    report('k_81: split q < 1e7', len(nsplit(3, 4, 0, 10_000_000)), 8160)
    report('k_31: split q < 1e6', len(nsplit(31, 1, 0, 1_000_000)), 2498)
    report('k_31: least split q >= 1e6', int(nsplit(31, 1, 1_000_000, 2_000_000)[0]), 1000849)
    report('k_53: split q < 1e6', len(nsplit(53, 1, 0, 1_000_000)), 1457)
    report('k_53: least split q >= 1e6', int(nsplit(53, 1, 1_000_000, 2_000_000)[0]), 1000003)
    report('k_59: split q < 1e6', len(nsplit(59, 1, 0, 1_000_000)), 1317)
    report('k_59: least split q >= 1e6', int(nsplit(59, 1, 1_000_000, 2_000_000)[0]), 1001023)
    report('k_125: split q < 1e7', len(nsplit(5, 3, 0, 10_000_000)), 5333)
    report('k_125: least split q >= 1e7', int(nsplit(5, 3, 10_000_000, 12_000_000)[0]), 10002943)
    report('k_125: split q < 31620443', len(nsplit(5, 3, 0, 31_620_443)), 15677)
except Exception as e:  # numpy missing or memory
    print('   sieve part not run:', repr(e))
    P = None

print()
print('== J. Table 2 from the certificates of the public repository (parsing only; norms are not recomputed) ==')
t2 = {'31': (24689, 2498, 10 ** 6, 2, (3, 8), 'step1/data/k31/span_cert.txt', 1000849),
      '37': (6039, 3832, 347609, 2, (3, 7), 'step1/data/k37/span_cert.txt', 347609),
      '41': (7800, 4434, 597133, 2, (3, 8), 'step1/data/k41/span_cert.txt', 597133),
      '43': (5371, 3528, 359129, 2, (3, 8), 'step1/data/k43/span_cert.txt', 359129),
      '47': (13107, 9154, 1000793, 2, (3, 8), 'step1/data/k47/span_cert.txt', 1000793),
      '53': (163976, 126761, 10 ** 6, 6, (8, 10), 'step1/data/k53/cert.txt', 6835883),
      '59': (69863, 58566, 10 ** 6, 6, (7, 11), 'step1/data/k59/cert.txt', 3187489),
      '5^3': (407525, 251373, 31620443, 2, (4, 7), 'step1/data/k125/cert.txt', 31620443)}
for lab, (r, nT, Y, cmax, (smin, smax), path, least_out) in t2.items():
    p, n, g = FIELDS[lab]
    rows, T, cm, lo, hi, coefbad, expgt1 = 0, set(), 0, 10 ** 9, 0, 0, 0
    header = None
    try:
        with open(os.path.join(REPO, path)) as f:
            for line in f:
                if line.startswith('#'):
                    header = header or line.strip()
                    continue
                parts = [x.strip() for x in line.split('|')]
                if len(parts) != 3:
                    continue
                rows += 1
                cm = max(cm, abs(int(parts[0])))
                cs = [int(x.split(':')[1]) for x in parts[1].split()]
                coefbad += sum(1 for a in cs if a not in (-1, 1))
                lo, hi = min(lo, len(cs)), max(hi, len(cs))
                for fac in parts[2].split():
                    q, e = fac.split('^')
                    q = int(q)
                    if split(q, p, n):
                        T.add(q)
    except OSError as e:
        print(f'   p^n={lab}: cannot open {path}: {e}')
        continue
    print(f'   p^n={lab}: header "{header}"')
    report(f'   p^n={lab}: r', rows, r)
    report(f'      |T| (split primes that divide a norm in the certificate)', len(T), nT)
    report(f'      max |c|', cm, cmax)
    report(f'      number of nonzero a_i: (min, max)', (lo, hi), (smin, smax))
    report(f'      coefficients a_i outside {{-1, 1}}', coefbad, 0)
    # least split prime not in T
    q = 2
    M = p ** (n + 1)
    while True:
        if q not in T and q != p and pow(q, p - 1, M) == 1 and is_prime(q):
            break
        q += 1
    report(f'      least split prime not in T', q, least_out)
    report(f'      Y is at most this prime (T contains every split prime < Y)', Y <= q, True)

print()
print('number of MISMATCH lines:', NBAD)
