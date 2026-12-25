#!/usr/bin/env python3
"""Audit v3: least split prime of k_53 not in T (from k53-data, k53cert/run_47643229987/k53-tlist/primes.txt)."""
from sympy import primerange
T = set()
for line in open('work/k53_primes.txt'):
    s = line.strip()
    if s and not s.startswith('#'):
        T.add(int(s.split()[0]))
print('|T| =', len(T), 'PASS' if len(T) == 126761 else 'FAIL', '(table 126761)')
def split(q): return q != 53 and pow(q, 52, 53**2) == 1
least = next(q for q in primerange(2, 10**8) if split(q) and q not in T)
print('least split prime not in T =', least, 'PASS' if least == 6835883 else 'FAIL', '(caption 6835883)')
print('all elements split primes:', 'PASS' if all(split(q) for q in T) else 'FAIL')
