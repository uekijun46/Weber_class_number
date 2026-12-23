# Independent recheck of random certificate rows with PARI (cypari2): exact norm (product of the 59 conjugates in
# Z[x]/Phi_{59^2}), primality and splitting of every stated prime, and for every prime q != 59 of the factorization the
# number of conjugates lying in one fixed prime above q (must equal the exponent).  No assert; failures are counted.
import sys, random, time, cypari2
pari = cypari2.Pari(); pari.allocatemem(2*10**9)
pari('read("/tmp/claude-0/audit59/chk/rc.gp")')
print("g =", pari('g'))
cert, nsamp, seed = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
allk = len(sys.argv) > 4 and sys.argv[4] == 'all'
rows = [l for l in open(cert) if not l.startswith('#') and l.strip()]
print("rows", len(rows))
rnd = random.Random(seed); idx = sorted(rnd.sample(range(len(rows)), nsamp))
M = 59*59; bad = 0; Ecache = {}; t0 = time.time(); nq = 0
for n_, r in enumerate(idx):
    cs, co, fa = rows[r].split('|'); c = int(cs)
    I = [int(t.split(':')[0]) for t in co.split()]; A = [int(t.split(':')[1]) for t in co.split()]
    fac = [(int(t.split('^')[0]), int(t.split('^')[1])) for t in fa.split()]
    Nv = int(pari('normK(%d,%s,%s)' % (c, I, A)))
    prod = 1
    for q, k in fac: prod *= q ** k
    ok = abs(Nv) == prod and all(k >= 1 for q, k in fac) and len(set(q for q, k in fac)) == len(fac)
    for q, k in fac:
        if not pari('isprime(%d)' % q): ok = False; print("not prime", q)
        if q == 59: continue
        if pow(q, 58, M) != 1: ok = False; print("not split", q)
        if k >= 2 or allk:
            if q not in Ecache: Ecache[q] = pari('perq(%d)' % q)
            nq += 1
            if int(pari('cnt')(c, pari(str(I)), pari(str(A)), Ecache[q])) != k: ok = False; print("count != exponent", q, k)
    if not ok: bad += 1; print("BAD row", r, rows[r][:200])
    if n_ % 25 == 0: print(n_, r, "sign", 1 if Nv > 0 else -1, "%.0fs" % (time.time() - t0), flush=True)
print("checked %d rows (seed %d), prime-ideal counts checked %d (all exponents: %s), bad %d" % (nsamp, seed, nq, allk, bad))
