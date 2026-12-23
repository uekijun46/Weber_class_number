"""Certificates of m = 53 and m = 5^3 on the data branches: SHA-256, the numbers of Table 2 (r, |T|, max |c|,
a_i values, support), the least split prime not in T, and for a random sample of rows an own check of the norm
(Arb), of the factorization and of condition (2) of Definition 4.7 (membership tested in F_{q^f}, flint fq_default).
Printed, not asserted."""
import subprocess, gzip, hashlib, random, sys, os
from flint import fq_default_ctx
from sympy import isprime
sys.path.insert(0, os.path.dirname(__file__))
from check_relations import setup, norm

CASES = {53: ('origin/k53-data:k53data/cert_k53_163976.txt.gz', 53, 1, 2,
              '83daf04c443412375f9822c04f689ecd30351e389daf142b41827b5f625c6045', (163976, 126761, 6, (8, 10), 10**6)),
         125: ('origin/k125-data:k125data/cert_k125_407525.txt.gz', 5, 3, 2,
               '7c55f2cd0ce485fb6414e9b582e5d976fd806c4b5a4812224d029a07e4fbc7fb', (407525, 251373, 2, (4, 7), 31620443))}
random.seed(3)
for m, (ref, p, n, g, sha, claim) in CASES.items():
    raw = gzip.decompress(subprocess.run(['git', 'show', ref], capture_output=True, check=True).stdout)
    print(f"m={m}: SHA-256 {'OK' if hashlib.sha256(raw).hexdigest() == sha else 'MISMATCH'}")
    M = p ** (n + 1); N = p ** n
    split = lambda r: r != p and pow(r, p - 1, M) == 1
    rows = []
    for ln in raw.decode().splitlines():
        if not ln.strip() or ln.startswith('#'): continue
        c, a, f = [x.strip() for x in ln.split('|')]
        a = [(int(t.split(':')[0]), int(t.split(':')[1])) for t in a.split()]
        f = {int(t.split('^')[0]): int(t.split('^')[1]) for t in f.split()}
        rows.append((int(c), a, f))
    T = {q for _, _, f in rows for q in f if split(q)}
    cmax = max(abs(c) for c, _, _ in rows); avals = {x for _, a, _ in rows for _, x in a}
    sup = (min(len(a) for _, a, _ in rows), max(len(a) for _, a, _ in rows))
    q = 2
    while not (split(q) and isprime(q) and q not in T): q += 1
    got = (len(rows), len(T), cmax, sup, q)
    print(f"m={m}: r, |T|, max|c|, support, least split prime not in T = {got}; table {claim}; a_i values {sorted(avals)}")
    # sample
    _, _, H, eta = setup(p, n, g)
    bad_norm = bad_J = checked_q = 0
    sample = random.sample(rows, 150)
    for c, a, f in sample:
        v = norm(c, a, eta, N); prod = 1
        for b, e in f.items(): prod *= b ** e
        if v is None or abs(int(v)) != prod or not all(isprime(b) for b in f): bad_norm += 1
        for qq, e in f.items():
            if not split(qq): continue
            fdeg = 1; x = qq % M
            while x != 1: x = x * qq % M; fdeg += 1
            F = fq_default_ctx(qq, fdeg)
            o = qq ** fdeg - 1
            while True:
                y = F([random.randrange(qq) for _ in range(fdeg)])
                if y == 0: continue
                z = y ** (o // M)
                if z ** (M // p) != 1: break
            rho = [sum((z ** (pow(g, i, M) * h % M) for h in H), F(0)) for i in range(N)]
            J = [j for j in range(N) if F(c) + sum((ai * rho[(i + j) % N] for i, ai in a), F(0)) == 0]
            checked_q += 1
            if len(J) != e: bad_J += 1
    print(f"m={m}: sample of {len(sample)} rows: wrong norm/factorization {bad_norm}; split primes checked {checked_q}, "
          f"condition (2) failing {bad_J}")
    sys.stdout.flush()
