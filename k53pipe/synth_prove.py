#!/usr/bin/env python3
# TIMING ONLY (not mathematics): span_fast.prove() on rows shaped like a fake k_53 core.
#   python3 synth_prove.py FAKE.pkl [--core n] [--rows a,b] [--maxrows R]
# The rows of S (fexport's set, without the ideal check) get random entries: x^j (j random) for exponent 1, a random
# 0/1 vector with k ones for exponent k.  The determinant result is meaningless; the times and the memory are the point.
import sys, time, random, resource
sys.path.insert(0, __file__.rsplit("/", 1)[0] if "/" in __file__ else ".")
import numpy as np
from flint import fmpz_poly
from k53fast import load, lps, split_primes, lp_labels, strip_p_lp, FBDivisors, factor_fb, core_singleton, core_smax
import span_fast
span_fast.PROGRESS=1000
from verify import K
args = sys.argv[1:]; opt = {}
for k in ["--core", "--rows", "--maxrows", "--units"]:
    if k in args: i = args.index(k); opt[k] = args[i + 1]; del args[i:i + 2]
p = 53; T0 = time.time()
if opt.get("--units") == "all": span_fast.UNITS = "all"
rss = lambda: resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024
rels = load(args)
lab = [lp_labels(r, p) for r in rels]; a = core_singleton(lab); idx = np.nonzero(a)[0]
st = [strip_p_lp(rels[i][2], rels[i][3], p) for i in idx]; fs = factor_fb([y for y, f in st], FBDivisors(split_primes(p, 10 ** 6)))
facs = [dict(list(st[t][1].items()) + list(fs[t].items())) for t in range(len(idx)) if fs[t] is not None]
sets = [[q for q in f if q != p] for f in facs]; S = core_smax(sets)
facs = [f for f, s in zip(facs, S) if s]
if "--maxrows" in opt: facs = facs[:int(opt["--maxrows"])]
del rels, lab, st, fs
print("[%6.1f s] fake core rows %d" % (time.time() - T0, len(facs)), flush=True)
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
print("[%6.1f s] rows built: %d, maxrss %.0f MB" % (time.time() - T0, len(rows), rss()), flush=True)
class TS:
    def __init__(s, f): s.f = f; s.nl = True
    def write(s, x):
        for part in x.splitlines(True):
            if s.nl: s.f.write("[%6.1f s] " % (time.time() - T0))
            s.f.write(part); s.nl = part.endswith("\n")
    def flush(s): s.f.flush()
sys.stdout = TS(sys.stdout)
T, g = span_fast.prove(F, rows, int(opt.get("--core", 120)), tuple(int(v) for v in opt.get("--rows", "4,400").split(",")))
print("prove done: |T| %d, gcd %s; maxrss %.0f MB" % (len(T), g if g < 10 ** 6 else "big", rss()), flush=True)
