"""Own re-check of the relations of Prop 4.4 (1) for k_23 and (3) for k_{7^2}, from the files in the repository
(relations/k23_1/base_cert.txt, rows_*.txt; relations/cert_k7_2.txt).  Norms by Arb balls (python-flint arb),
membership in the prime ideals above 19 by arithmetic in F_{19^6} (flint fq_default), lattice by HNF.
Does not use the repository programs.  Printed, not asserted."""
import sys, os, glob
from flint import arb, ctx, fmpz_mat, fq_default_ctx
from sympy import isprime

ctx.prec = 256
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))

def setup(p, n, g):
    M = p ** (n + 1); N = p ** n
    H = [x for x in range(1, M) if pow(x, p - 1, M) == 1]
    eta = []
    for i in range(N):
        s = arb(0)
        for a in H:
            s += (2 * arb.pi() * (pow(g, i, M) * a % M) / M).cos()
        eta.append(s)
    return M, N, H, eta

def norm(c, a, eta, N):
    prod = arb(1)
    for j in range(N):
        s = arb(c)
        for i, ai in a:
            s += ai * eta[(i + j) % N]
        prod *= s
    ok, val = prod.unique_fmpz() is not None, prod.unique_fmpz()
    return val

def parse(line):
    q, c, rest, fac = [x.strip() for x in line.split('|')]
    a = [(int(t.split(':')[0]), int(t.split(':')[1])) for t in rest.split()]
    f = {}
    for t in fac.split():
        b, e = t.split('^'); f[int(b)] = int(e)
    return int(q), int(c), a, f

def check_rows(p, n, g, files, base, X, A, settled0=()):
    M, N, H, eta = setup(p, n, g)
    split = lambda r: r != p and pow(r, p - 1, M) == 1
    rows = []
    for fn in files:
        for ln in open(fn):
            if ln.startswith('#') or ln.startswith('L ') or not ln.strip():
                continue
            rows.append(parse(ln))
    bad_norm = bad_prime = bad_q = bad_order = 0
    seen = set()
    for q, c, a, f in rows:
        v = norm(c, a, eta, N)
        prodf = 1
        for b, e in f.items(): prodf *= b ** e
        if v is None or abs(int(v)) != prodf or prodf == 0: bad_norm += 1
        if not all(isprime(b) for b in f): bad_prime += 1
        if not split(q) or f.get(q) != 1: bad_q += 1
        seen.add(q)
    # ordering: range style for q >= A (other split primes r < q), base rows have norm +-q
    settled = set(settled0)
    if base:
        for q, c, a, f in rows:
            if q < A and f != {q: 1}: bad_order += 1
    for q, c, a, f in sorted(rows):
        others = [r for r in f if r != q and split(r)]
        if q >= A or not base:
            if base:
                if any(r >= q for r in others): bad_order += 1
            else:
                if any(r not in settled for r in others): bad_order += 1
        settled.add(q)
    allsplit = [q for q in range(2, int(X) + 1) if False]
    return rows, seen, bad_norm, bad_prime, bad_q, bad_order

def count_split_upto(p, n, X, strict=True):
    from check_counts import H_res, run
    M, res = H_res(p, n)
    return run(0, int(X) if strict else int(X) + 1, M, res)[0]

if __name__ == '__main__':
    sys.path.insert(0, os.path.dirname(__file__))
    from check_counts import H_res
    # k_23
    files = [os.path.join(ROOT, 'relations/k23_1/base_cert.txt')] + sorted(glob.glob(os.path.join(ROOT, 'relations/k23_1/rows_*.txt')))
    rows, seen, bn, bp, bq, bo = check_rows(23, 1, 5, files, True, 5e7, 3e4)
    M = 529
    in_range = [q for q in seen if q < 5 * 10**7]
    print(f"k_23: rows {len(rows)}, distinct q {len(seen)}, q < 5e7: {len(in_range)}, split primes < 5e7 by sieve "
          f"{count_split_upto(23, 1, 5 * 10**7)}; wrong norm/factorization {bn}, factor not prime {bp}, "
          f"q not split or exponent != 1: {bq}, order violations {bo}; base rows (q<3e4): {sum(1 for r in rows if r[0] < 3e4)}")
    sys.stdout.flush()
    # k_{7^2}
    fn = os.path.join(ROOT, 'relations/cert_k7_2.txt')
    rows, seen, bn, bp, bq, bo = check_rows(7, 2, 3, [fn], False, 2.2e7, 0, settled0=(19,))
    print(f"k_49: rows {len(rows)}, distinct q {len(seen)}, q <= 2.2e7: {sum(1 for q in seen if q <= 2.2e7)}, "
          f"split primes <= 2.2e7 by sieve {count_split_upto(7, 2, 2.2e7, strict=False)}; wrong norm {bn}, "
          f"not prime {bp}, q bad {bq}, order violations (list order by increasing q, 19 settled first) {bo}")
    # the step for 19
    p, n, g = 7, 2, 3
    Mm, N, H, eta = setup(p, n, g)
    Lline = next(l for l in open(fn) if l.startswith('L '))
    elems = []
    for part in Lline.split('|', 1)[1].split(';'):
        c, rest = part.strip().split(',', 1)
        elems.append((int(c), [(int(t.split(':')[0]), int(t.split(':')[1])) for t in rest.split()]))
    F = fq_default_ctx(19, 6)
    gen = F.gen()
    # element z of order 343 in F_{19^6}
    order = 19 ** 6 - 1
    z = None
    import random
    random.seed(2)
    while z is None:
        x = F([random.randrange(19) for _ in range(6)])
        if x == 0: continue
        y = x ** (order // 343)
        if y ** 49 != 1:
            z = y
    rho = [sum((z ** (pow(g, i, Mm) * a % Mm) for a in H), F(0)) for i in range(N)]
    print("rho_i in F_19:", all(r ** 19 == r for r in rho))
    vecs = []
    okk = True
    for c, a in elems:
        v = norm(c, a, eta, N); v = int(v)
        k = 0; x = abs(v); e7 = 0
        while x % 19 == 0: x //= 19; k += 1
        while x % 7 == 0: x //= 7; e7 += 1
        J = [j for j in range(N) if F(c) + sum((ai * rho[(i + j) % N] for i, ai in a), F(0)) == 0]
        print(f"  element c={c}: N = {v} = +-7^{e7} 19^{k} * {x}; |J| = {len(J)}")
        okk &= (x == 1 and len(J) == k)
        ind = [1 if j in J else 0 for j in range(N)]
        for s in range(N):
            vecs.append(ind[-s:] + ind[:-s] if s else ind[:])
    Mx = fmpz_mat(vecs)
    Hn = Mx.hnf()
    diag = [Hn[i, i] for i in range(N)]
    print(f"19-step: norms of the form +-7^a 19^k with |J| = k: {okk}; {len(vecs)} vectors; HNF diagonal all 1: "
          f"{all(d == 1 for d in diag)}; rank {Mx.rank()}")
