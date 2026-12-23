"""Own re-check of the base lists of k_29 (327 elements of norm +-q, q < 1e5) and k_{3^4} (8699 relations in
list order, settling all split primes below 1e7).  The range files (q >= 1e5, q >= 1e7) are release files and
are not checked here.  Printed, not asserted."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from check_relations import setup, norm, parse, ROOT
from sympy import isprime
for (p, n, g, fn, lim) in [(29, 1, 2, 'relations/k29_1/base_cert.txt', 10**5), (3, 4, 2, 'relations/k3_4/base_cert.txt', 10**7)]:
    M, N, H, eta = setup(p, n, g)
    split = lambda r: r != p and pow(r, p - 1, M) == 1
    rows = [parse(l) for l in open(os.path.join(ROOT, fn)) if l.strip() and not l.startswith('#')]
    bad = 0; settled = set(); viol = 0
    for q, c, a, f in rows:
        v = norm(c, a, eta, N); prod = 1
        for b, e in f.items(): prod *= b ** e
        if v is None or abs(int(v)) != prod or not all(isprime(b) for b in f) or f.get(q) != 1 or not split(q): bad += 1
        if any(r not in settled for r in f if r != q and split(r)): viol += 1
        settled.add(q)
    allsplit = [q for q in range(2, lim) if split(q) and isprime(q)]
    print(f"m={p}^{n}: rows {len(rows)}, bad rows {bad}, order violations (file order) {viol}, "
          f"split primes below {lim}: {len(allsplit)}, all settled: {set(allsplit) <= settled}, "
          f"norm +-q only: {all(f == {q: 1} for q, c, a, f in rows)}")
