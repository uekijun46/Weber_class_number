"""Table 2 for m <= 47 from the certificates in the working tree: r, |T| (primes in factorizations that split),
max |c|, a_i in {-1,0,1}, support range, and Y (least split prime not in T).  Printed, not asserted."""
import os
from sympy import isprime
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
C = {31: 'first_layers/k31_1/span_cert.txt', 37: 'relations/k37_1/span_cert.txt', 41: 'relations/k41_1/span_cert.txt',
     43: 'relations/k43_1/span_cert.txt', 47: 'relations/k47_1/span_cert2.txt'}
claim = {31: (24689, 2498, 2, (3, 8), 10**6), 37: (6039, 3832, 2, (3, 7), 347609), 41: (7800, 4434, 2, (3, 8), 597133),
         43: (5371, 3528, 2, (3, 8), 359129), 47: (13107, 9154, 2, (3, 8), 1000793)}
for m, fn in C.items():
    M = m * m
    rows = [l for l in open(os.path.join(ROOT, fn)) if l.strip() and not l.startswith('#')]
    T = set(); cmax = 0; avals = set(); sup = []
    for l in rows:
        c, a, f = [x.strip() for x in l.split('|')]
        cmax = max(cmax, abs(int(c)))
        aa = [int(t.split(':')[1]) for t in a.split()]
        avals |= set(aa); sup.append(len(aa))
        for t in f.split():
            q = int(t.split('^')[0])
            if q != m and pow(q, m - 1, M) == 1: T.add(q)
    q = 2
    while not (q != m and isprime(q) and pow(q, m - 1, M) == 1 and q not in T): q += 1
    got = (len(rows), len(T), cmax, (min(sup), max(sup)), q)
    print(f"m={m}: r, |T|, max|c|, support, least split prime not in T = {got}; a_i values {sorted(avals)}; "
          f"table {claim[m]}: {'OK' if got == claim[m] or (m == 31 and got[:4] == claim[m][:4]) else 'MISMATCH'}")
