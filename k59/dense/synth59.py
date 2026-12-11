#!/usr/bin/env python3
# ESTIMATE ONLY (not mathematics): size of the dense remainder of step (b) of span_fast.py for a k_p core, p a parameter.
# Generalises k53pipe/gen_fake.py + k53pipe/synth_prove.py (both hard-code p = 53); uses k53pipe/span_fast2.py's prove()
# (steps (a), (b) unchanged, stop after (b)).
#   python3 synth59.py p R OUT_DUMP [--seed s] [--real] [--wmin w] [--core n] [--rows a,b] REL.pkl[.gz] ...
# Without --real: R fake relations as in gen_fake.py (copy a random template relation: c, coef, the real p- and
# factor-base part of |N|; replace its large primes by labels drawn uniformly among ~nsplit(b) labels of the same
# quarter-octave band b; labels are primes >= 1e6 that are NOT split primes).  Templates: relations of weight >= wmin.
# With --real: the given relations themselves (R ignored).  Then as synth_prove.py: S = fexport's set (2-core w.r.t. large
# primes, factor-base factorization, span_export's removal), entries random (x^j for exponent 1, random 0/1 vector with k
# ones for exponent k), steps (a), (b) of span_fast2.prove with --core n (default 120) and --rows a,b (default 4,400).
# Prints the size of the remainder (primes x rows) when the unit pivots run out (or n is reached).
import sys, os, time, math, random, resource, pickle, gzip
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'k53pipe'))
import numpy as np
import flint
from flint import fmpz_poly
from k53fast import lps, split_primes, lp_labels, strip_p_lp, FBDivisors, factor_fb, core_singleton, core_smax
args = sys.argv[1:]; opt = {}
for k in ["--seed", "--wmin", "--core", "--rows"]:
    if k in args: i = args.index(k); opt[k] = args[i + 1]; del args[i:i + 2]
real = "--real" in args
if real: args.remove("--real")
p, R, dump = int(args[0]), int(float(args[1])), args[2]; files = args[3:]
seed = int(opt.get("--seed", 1)); wmin = int(opt.get("--wmin", 0))
os.environ["SPAN_DUMP"] = dump
import span_fast2 as span_fast
span_fast.PROGRESS = 5000
from verify import K
T0 = time.time(); rss = lambda: resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024
def log(*a): print("[%7.1f s, %5.0f MB]" % (time.time() - T0, rss()), *a, flush=True)
rels = []
for f in sorted(files): rels += pickle.load(gzip.open(f) if f.endswith('.gz') else open(f, 'rb'))
log("loaded %d relations" % len(rels))
if not real:
    band = lambda q: int(4 * math.log2(q))
    def nsplit(b):
        a, bb = 2 ** (b / 4), 2 ** ((b + 1) / 4)
        return max(1, int((bb - a) / math.log((a + bb) / 2) / (p - 1)))
    _np = {}
    def next_prime(x):
        if x not in _np:
            y = x | 1
            while not flint.fmpz(y).is_prime(): y += 2
            _np[x] = y
        return _np[x]
    tmpl = []
    for c, coef, x, lp in rels:
        if len(coef) < wmin: continue
        y = x
        for l in lps(lp): y //= l
        tmpl.append((c, coef, y, [band(l) for l in lps(lp)]))
    del rels
    rng = np.random.default_rng(seed); fake = []
    for t in rng.integers(0, len(tmpl), R):
        c, coef, y, bands = tmpl[t]; labs = []
        for b in bands:
            while True:
                lo = max(int(math.ceil(2 ** (b / 4))), 10 ** 6); step = max(1, int((2 ** ((b + 1) / 4) - lo) / nsplit(b)))
                lab = next_prime(lo + int(rng.integers(nsplit(b))) * step)
                if lab not in labs: break
            labs.append(lab)
        fake.append((c, coef, y * math.prod(labs), None if not labs else (labs[0] if len(labs) == 1 else tuple(labs))))
    rels = fake; del fake, tmpl
    log("fake relations %d (templates of weight >= %d)" % (len(rels), wmin))
lab = [lp_labels(r, p) for r in rels]; a = core_singleton(lab); idx = np.nonzero(a)[0]
st = [strip_p_lp(rels[i][2], rels[i][3], p) for i in idx]; fs = factor_fb([y for y, f in st], FBDivisors(split_primes(p, 10 ** 6)))
facs = [dict(list(st[t][1].items()) + list(fs[t].items())) for t in range(len(idx)) if fs[t] is not None]
sets = [[q for q in f if q != p] for f in facs]; S = core_smax(sets)
facs = [f for f, s in zip(facs, S) if s]
del rels, lab, st, fs, sets
ncov = len(set(q for f in facs for q in f if q < 10 ** 6 and q != p))
log("core S: rows %d, primes %d, split primes < 1e6 in S: %d of %d" % (len(facs), len(set(q for f in facs for q in f if q != p)), ncov, len(split_primes(p, 10 ** 6))))
F = K(p, 1); A = span_fast.Ring(p); rnd = random.Random(5); rows = []
for f in facs:
    row = {}
    for q, k in f.items():
        if q == p: continue
        e = [0] * p
        for j in rnd.sample(range(p), k): e[j] = 1
        v = A.red(fmpz_poly(e))
        if v != A.zero: row[q] = v
    if row: rows.append(row)
del facs
log("rows built: %d" % len(rows))
T, g = span_fast.prove(F, rows, int(opt.get("--core", 120)), tuple(int(v) for v in opt.get("--rows", "4,400").split(",")))
d = pickle.load(open(dump, "rb"))
log("RESULT p=%d %s R=%d: T %d primes; remainder %d primes x %d rows" % (p, "real" if real else "fake", R, len(T), len(d["cols"]), len(d["rows"])))
