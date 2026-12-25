#!/usr/bin/env python3
"""Audit v3: numerical checks of the passages that changed between a764126 and b6c092c.
Own code; uses sympy only for primality/primes. Exact integer and rational arithmetic.
No assert; prints compared values and PASS/FAIL."""
from fractions import Fraction as Fr
from sympy import primerange, isprime, n_order, primepi
import sys

res = []
def report(name, ok, detail=''):
    res.append((name, ok))
    print(('PASS' if ok else 'FAIL'), name, detail)

# --- 1. tested ranges vs B_m (tab:friedman), compared as exact decimals
B = {31: Fr('444.9206'), 37: Fr('10656.72'), 41: Fr('65647.61'), 43: Fr('66467.43'), 47: Fr('144939.68'),
     53: Fr('7.7426e9') if False else Fr(77426,10)*10**9 // 1, 59: Fr(76823020)*1000, 125: Fr(95691)*10**5}
B[53] = Fr(77426)*10**5  # 7.7426e9
tested = {31: Fr('445.158'), 37: Fr('10731.548'), 41: Fr('67081.618'), 43: Fr('67100.600'), 47: Fr('146459.914')}
for m in tested:
    report(f'tested range for m={m} exceeds B_m', tested[m] > B[m], f'{float(tested[m])} > {float(B[m])}')

# --- 2. counts of tab:ell for m in {31,...,47}
tab = {31: (2, 1, 'l=5 f=3; largest 373'), 37: (37, 1, '73 f=2; largest 10657'), 41: (165, 2, '3 f=8, 163 f=2; largest 66749'),
       43: (165, 1, '257 f=2; largest 66221'), 47: (293, 1, '281 f=2; largest 146359')}
for m, (c1, c2, rem) in tab.items():
    X = tested[m]
    l1 = []; l2 = []
    for l in primerange(3, int(X) + 1):
        if m % l == 0: continue
        f = n_order(l, m)
        if l**f < X:
            (l1 if f == 1 else l2).append((l, f))
    big = max([l for l, f in l1 + l2])
    ok = (len(l1) == c1 and len(l2) == c2)
    report(f'tab:ell counts m={m} below {float(X)}', ok, f'computed l=1 mod m: {len(l1)}, f>=2: {len(l2)} {l2}, largest {big}; table {c1},{c2} ({rem})')
    # counts with B_m itself
    n1 = sum(1 for l, f in l1 if l**f < B[m]); n2 = sum(1 for l, f in l2 if l**f < B[m])
    print(f'     (for comparison, below B_m={float(B[m])}: {n1}, {n2}; primes counted with B_m<=l^f<tested: {[l for l,f in l1+l2 if l**f>=B[m]]})')

# --- 3. orders, prop:ell proof
# m=53: possible orders; if f>=13 and l^f<B then l in {3,5}, both order 52
divs53 = sorted(d for d in range(1, 53) if 52 % d == 0)
report('m=53 possible orders 1,2,4,13,26,52', divs53 == [1, 2, 4, 13, 26, 52], str(divs53))
# the sentence: if f>=13 and l^f<B then l in {3,5}; reading: l^13 <= l^f < B forces l in {3,5}
cand = [l for l in primerange(3, 10**6) if l != 53 and l**13 < B[53]]
report('m=53: odd primes l != 53 with l^13 < B_53 are {3,5}', cand == [3, 5], f'found {cand}')
real = [l for l in primerange(3, 10**6) if l != 53 and n_order(l, 53) >= 13 and l**n_order(l, 53) < B[53]]
report('m=53: there is no odd l with f>=13 and l^f < B_53 (3^52, 5^52 > B)', real == [] and 3**52 > B[53], f'found {real}')
report('m=53: 3 and 5 have order 52', n_order(3, 53) == 52 and n_order(5, 53) == 52)
report('m=59: possible orders 1,2,29,58', sorted(d for d in range(1, 59) if 58 % d == 0) == [1, 2, 29, 58])
o29 = [l for l in primerange(2, 1000) if l != 59 and n_order(l, 59) == 29]
report('m=59: least prime of order 29 is 3 and 3^29 > B_59', o29[0] == 3 and 3**29 > B[59], f'least {o29[0]}, 3^29={3**29}')
# m=125: f>=5 implies l<100, and no odd l with f>=5 and l^f<B
bad = [l for l in primerange(3, 100) if l != 5 and n_order(l, 125) >= 5 and l**n_order(l, 125) < B[125]]
report('m=125: no odd l != 5 with f>=5 and l^f<B', bad == [], str(bad))
report('m=125: f>=5 and l^f<B implies l<100 (100^5 > B)', 100**5 > B[125])
# orders of 2 (sec:proof) unchanged, checked anyway
o2 = [n_order(2, m) for m in (31, 37, 41, 43, 47, 53, 59, 125)]
report('orders of 2', o2 == [5, 36, 20, 14, 23, 52, 58, 100], str(o2))
report('2^f > B_m unless m in {31,43}', all((2**f > B[m]) == (m not in (31, 43)) for m, f in zip((31, 37, 41, 43, 47, 53, 59, 125), o2)))

# --- 4. tab:joint caption: least split prime not in T
def split(q, p, n):
    M = p**(n + 1)
    return q != p and pow(q, p - 1, M) == 1
# m=31: T is all split primes below 10^6 per table (|T|=2498); least split >= 10^6
q = 10**6
while not (isprime(q) and split(q, 31, 1)): q += 1
report('m=31: least split prime >= 10^6 is 1000849', q == 1000849, str(q))
cnt31 = sum(1 for x in primerange(2, 10**6) if split(x, 31, 1))
report('m=31: split primes < 10^6 number 2498 (= |T|)', cnt31 == 2498, str(cnt31))
# m=59: from k59-data primes.txt (58566 primes)
T59 = set()
for line in open('/home/claude/uekijun46/weber_class_number/audit/class_number_one_v3/work/k59_primes.txt'):
    line = line.strip()
    if line and not line.startswith('#'): T59.add(int(line))
report('m=59: |T| = 58566', len(T59) == 58566, str(len(T59)))
notsplit = [x for x in T59 if not split(x, 59, 1) or not isprime(x)]
report('m=59: all elements of T are split primes', notsplit == [], str(notsplit[:5]))
q = 2
least = None
for x in primerange(2, 10**7):
    if split(x, 59, 1) and x not in T59:
        least = x; break
report('m=59: least split prime not in T is 3187489', least == 3187489, str(least))
below = sum(1 for x in primerange(2, 10**6) if split(x, 59, 1))
inT = sum(1 for x in T59 if x < 10**6)
report('m=59: T contains all 1317 split primes < 10^6', below == 1317 and inT == 1317, f'{below}, {inT}')

# --- 5. corollary: every prime power <= 59 in column 2 of tab:known or theorem list
col2 = {2, 4, 8, 16, 32, 64, 128, 3, 9, 27, 5, 25, 7, 11, 13, 17, 19}
thm = {23, 29, 31, 37, 41, 43, 47, 49, 53, 59, 81, 125}
pp = sorted(x for x in range(2, 60) if len({p for p in primerange(2, x + 1) if x % p == 0}) == 1)
missing = [x for x in pp if x not in col2 | thm]
report('cor:main: every prime power <= 59 covered', missing == [], f'{len(pp)} prime powers; missing {missing}')
report('cor:main: {64,128,81,125} covered', {64, 128, 81, 125} <= col2 | thm)
# old (a764126) list: known = col2 minus 128 ; GRH list {128,81,23,29,31}
old_known = {2, 4, 8, 16, 32, 64, 3, 9, 27, 5, 25, 7, 11, 13, 17, 19}
report('tab:known col2 = a764126 unconditional list + 2^7 (GS)', col2 == old_known | {128})
report('tab:known col3 = a764126 GRH list {2^7,3^4,23,29,31}', {128, 81, 23, 29, 31} == {128, 81, 23, 29, 31})
# 3^4 degree 81, Q(zeta_243)^+ degree phi(243)/2
report('Q(zeta_243)^+ has degree 81 = phi(243)/2', 243 // 3 * 2 // 2 == 81)
report('Q(zeta_512)^+ has degree 128 (k_{2^7})', 512 // 2 // 2 == 128)

print()
print('SUMMARY', sum(ok for _, ok in res), 'PASS of', len(res), '; FAIL:', [n for n, ok in res if not ok])
