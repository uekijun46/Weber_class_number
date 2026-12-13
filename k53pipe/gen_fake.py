#!/usr/bin/env python3
# FAKE relation data for TIMING ONLY (not mathematics): the analyze.py model, written out as relation pickles.
#   python3 gen_fake.py R OUT.pkl [--seed s] TRIAL.pkl ...
# Each fake relation copies a random trial relation (c, coef, and the factor-base part of |N|, which are real) and replaces
# its large primes by labels drawn as in analyze.py: uniformly among ~nsplit(b) "split primes" of the same quarter-octave
# band b (label = the next prime after lo + idx * step, lo = max(2^(b/4), 1e6); so labels are primes >= 1e6 but NOT split
# primes).  |N| is set to (real p- and factor-base part) * (labels).  --LP x --NLP k: use only templates with <= k large
# primes, all < x.
import sys, pickle, math, glob
import numpy as np
sys.path.insert(0, __file__.rsplit("/", 1)[0] if "/" in __file__ else ".")
from k53fast import load, lps, strip_p_lp

args = sys.argv[1:]; seed = 1; LP = float("inf"); NLP = 99
if "--seed" in args: i = args.index("--seed"); seed = int(args[i + 1]); del args[i:i + 2]
if "--LP" in args: i = args.index("--LP"); LP = float(args[i + 1]); del args[i:i + 2]
if "--NLP" in args: i = args.index("--NLP"); NLP = int(args[i + 1]); del args[i:i + 2]
import flint
R = int(float(args[0])); out = args[1]; p = 53
rels = load([f for a in args[2:] for f in sorted(glob.glob(a))])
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
    if len(lps(lp)) > NLP or any(l >= LP for l in lps(lp)): continue
    y = x
    for l in lps(lp): y //= l
    tmpl.append((c, coef, y, [band(l) for l in lps(lp)]))
rng = np.random.default_rng(seed)
fake = []
for t in rng.integers(0, len(tmpl), R):
    c, coef, y, bands = tmpl[t]
    labs = []
    for b in bands:
        while True:
            lo = max(int(math.ceil(2 ** (b / 4))), 10 ** 6); step = max(1, int((2 ** ((b + 1) / 4) - lo) / nsplit(b)))
            lab = next_prime(lo + int(rng.integers(nsplit(b))) * step)
            if lab not in labs: break
        labs.append(lab)
    x = y * math.prod(labs)
    fake.append((c, coef, x, None if not labs else (labs[0] if len(labs) == 1 else tuple(labs))))
pickle.dump(fake, open(out, "wb"))
print("fake relations %d written to %s (TIMING ONLY)" % (R, out))
