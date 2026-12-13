#!/usr/bin/env python3
# TIMING ONLY (not mathematics): steps (a), (b) of span_fast_n.py on FAKE rows shaped like a k_{5^3} certificate.
#   python3 synth_ab.py R [--seed s] [--core n] [--rows a,b] [--nlp L] [--dump FILE.npz] [--sets s]
# Each fake row has 2-4 "factor-base" primes (the real split primes of k_{5^3} below 1e7, drawn with probability
# proportional to 1/sqrt(rank)) and 1-3 "large primes" (labels 10^10 + t, t uniform in a pool of L labels).
# Entry: x^j (j uniform mod 125) with probability 0.93, x^j + x^j' (exponent 2) otherwise.  Rows are passed to
# span_fast_n.prove_ab directly (no certificate, no norms).
import sys, os, time, random, resource
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import numpy as np
from flint import fmpz_poly, fmpz
import span_fast_n as S
from span_n import ring_of
from verify import K
args = sys.argv[1:]; opt = {}
for k in ["--seed", "--core", "--rows", "--nlp", "--dump", "--sets", "--stop-density", "--rows-protect"]:
    if k in args: i = args.index(k); opt[k] = args[i + 1]; del args[i:i + 2]
R = int(float(args[0])); seed = int(opt.get("--seed", 1)); NLP = int(float(opt.get("--nlp", 75000)))
rss = lambda: resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024
T0 = time.time()
F = K(5, 3); A = ring_of(125); N = 125
fb = [q for q in range(2, 10 ** 7) if F.split(q) and fmpz(q).is_prime()]
w = np.array([1 / np.sqrt(t + 1) for t in range(len(fb))]); w /= w.sum()
rng = np.random.default_rng(seed); rnd = random.Random(seed)
mono = [A.red(fmpz_poly([0] * j + [1])) for j in range(N)]
rows = []
for r in range(R):
    nf = int(rng.integers(2, 5)); nl = int(rng.integers(1, 4))
    qs = set(int(fb[t]) for t in rng.choice(len(fb), size=nf, replace=False, p=w))
    qs |= set(10 ** 10 + int(t) for t in rng.integers(0, NLP, size=nl))
    row = {}
    for q in qs:
        if rnd.random() < 0.93: row[q] = mono[rnd.randrange(N)]
        else:
            j1, j2 = rnd.sample(range(N), 2); row[q] = mono[j1] + mono[j2]
    rows.append(row)
print("[%6.1f s] %d fake rows built (factor base %d primes, %d large-prime labels); maxrss %.0f MB" % (time.time() - T0, len(rows), len(fb), NLP, rss()), flush=True)
S.TIMING = True; S.T0 = T0
core = int(opt.get("--core", 120)); cap = tuple(int(v) for v in opt.get("--rows", "4,400").split(","))
T, alive, cols, npiv = S.prove_ab(F, rows, core, cap, float(opt['--stop-density']) if '--stop-density' in opt else None, int(opt.get('--rows-protect', 0)))
mx = max((abs(int(v)) for i in alive for e in rows[i].values() for v in e.coeffs()), default=0)
ne = sum(len(rows[i]) for i in alive)
print("[%6.1f s] (a)+(b) done: T %d, pivots %d, remaining %d primes x %d rows, %d entries, max |coef| %d bits; maxrss %.0f MB"
      % (time.time() - T0, len(T), npiv, len(cols), len(alive), ne, mx.bit_length(), rss()), flush=True)
cnt = {q: 0 for q in cols}
for i in alive:
    for q in rows[i]: cnt[q] += 1
print("columns without entries: %d; columns with 1 entry: %d" % (sum(1 for v in cnt.values() if v == 0), sum(1 for v in cnt.values() if v == 1)), flush=True)
if "--dump" in opt and cols:
    cand, blocks, l0 = S.choose_sets(F, rows, alive, cols, int(opt.get("--sets", 2)))
    print("[%6.1f s] %d sets chosen" % (time.time() - T0, len(blocks)), flush=True)
    sha = S.write_dump(opt["--dump"], F, rows, alive, cols, cand, blocks, T, dict(cert="FAKE", cert_sha256="FAKE", pivots=npiv, core=core, rows_opt=list(cap), l0=l0))
    print("[%6.1f s] dump written %s sha256 %s; maxrss %.0f MB" % (time.time() - T0, opt["--dump"], sha, rss()), flush=True)
