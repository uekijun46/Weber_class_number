# Yield / filtering model for k_{5^3} relations (search data only; nothing here is rigorous).  Adapted from k53/analyze.py.
#   python3 analyze125.py [--LP x] [--NLP k] [--Y fb] [--COV c] [--sim R1,R2,...] [--seed s] FILES.pkl ...
# 1. statistics; ideal keys as in relations/span_export_n.py (same ideal up to the Galois group -> one row);
#    relations with a prime ideal of exponent > 1 are dropped (as span_export_n.py does)
# 2. singleton removal on the actual distinct-ideal data
# 3. scale-up model: synthetic relations with the same "shape" (number of split primes per quarter-octave band, copied from a
#    random distinct-ideal relation), prime identities uniform among the split primes of the band (real split primes below COV,
#    synthetic labels above); iterated singleton removal and peeling; coverage = split primes below COV in the core.
import sys, pickle, math, random, collections, glob
import numpy as np
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))   # k125s copy: field.py next to this file
from field import Field
args = sys.argv[1:]; opt = {}
for k in ["--LP", "--NLP", "--sim", "--seed", "--Y", "--COV"]:
    if k in args: i = args.index(k); opt[k] = args[i + 1]; del args[i:i + 2]
LPmax = float(opt.get("--LP", 1e10)); NLPmax = int(opt.get("--NLP", 3)); Y = int(float(opt.get("--Y", 1e6)))
COV = int(float(opt.get("--COV", 1e7)))
p, nl = 5, 3; F = Field(p, nl); N = F.N; M = F.M; rnd = random.Random(int(opt.get("--seed", 1)))
rels = []
for fn in args:
    for f in sorted(glob.glob(fn)): rels += pickle.load(open(f, "rb"))
lps = lambda lp: () if lp is None else ((lp,) if isinstance(lp, int) else tuple(lp))
rels = [r for r in rels if len(lps(r[3])) <= NLPmax and all(q < LPmax for q in lps(r[3]))]


def sieve(n):
    s = np.ones(n, dtype=bool); s[:2] = False
    for i in range(2, int(n ** .5) + 1):
        if s[i]: s[i * i::i] = False
    return np.nonzero(s)[0]


PR = sieve(max(Y, COV) + 1)
P4 = np.ones(len(PR), dtype=np.int64); b = PR % M; e = 4
while e:
    if e & 1: P4 = P4 * b % M
    b = b * b % M; e >>= 1
splitall = [int(q) for q, v in zip(PR, P4) if v == 1 and q != p]
fb = [q for q in splitall if q < Y]
ns = [int(q) for q in PR[PR < 10 ** 6] if q != p and q not in set(splitall)] if False else None
fbset = set(fb)


def factor(x, lp):
    fac = {}
    for r in [p] + list(lps(lp)):
        while x % r == 0: x //= r; fac[r] = fac.get(r, 0) + 1
    for q in fb:
        if x == 1: break
        if x % q == 0:
            while x % q == 0: x //= q; fac[q] = fac.get(q, 0) + 1
    # remaining: non-split primes (principal under H(3)); trial division by small primes
    q = 2
    while x > 1 and q < 10 ** 4:
        if x % q == 0:
            if F.split(q): return None
            while x % q == 0: x //= q; fac[q] = fac.get(q, 0) + 1
        q += 1 if q == 2 else 2
    return fac if x == 1 else None


Rq = {}
rows = []; seen = set(); nexp = 0; nfail = 0
for c, coef, x, lp in rels:
    fac = factor(x, lp)
    if fac is None: nfail += 1; continue
    pat = []; ok = True
    for q, k in fac.items():
        if q == p or not F.split(q): continue
        if q not in Rq: Rq[q] = F.periods_mod(q, rnd)
        R = Rq[q]; J = [j for j in range(N) if (c + sum(a * R[(i + j) % N] for i, a in coef)) % q == 0]
        if len(J) != k: ok = False; break
        pat.append((q, J))
    if not ok: nexp += 1; continue
    if not pat: continue
    key = min(tuple(sorted((q, tuple(sorted((j - t) % N for j in J))) for q, J in pat)) for t in range(N))
    if key in seen: continue
    seen.add(key); rows.append(sorted(q for q, J in pat))
cnt = collections.Counter(len(lps(r[3])) for r in rels)
print("relations %d (by number of large primes %s); unfactored %d, exponent>1 dropped %d; distinct ideals up to Galois %d"
      % (len(rels), dict(sorted(cnt.items())), nfail, nexp, len(rows)))
big = collections.Counter(q for r in rows for q in r if q >= Y)
print("distinct-ideal rows: primes >= Y: %d distinct, >=2: %d; split primes < %g (fb): %d of %d hit; split primes < COV=%g: %d of %d hit"
      % (len(big), sum(1 for v in big.values() if v >= 2), Y, len({q for r in rows for q in r if q < Y}), len(fb), COV,
         len({q for r in rows for q in r if q < COV}), sum(1 for q in splitall if q < COV)))
hist = collections.Counter(int(math.log10(q)) for r in rows for q in r if q >= Y)
print("large primes by decade:", dict(sorted(hist.items())))
NCOV = sum(1 for q in splitall if q < COV)
if "--sim" in opt and rows:
    band = lambda q: int(4 * math.log2(q))
    real = collections.defaultdict(list)
    for q in splitall:
        if q < COV: real[band(q)].append(q)
    def nsplit(b):
        a, bb = 2 ** (b / 4), 2 ** ((b + 1) / 4)
        return max(1, int((bb - a) / math.log((a + bb) / 2) / 125))
    shapes = [[band(q) for q in r] for r in rows]
    nprng = np.random.default_rng(int(opt.get("--seed", 1)))
    bandCOV = band(COV)
    def sim(R):
        idx = nprng.integers(0, len(shapes), R)
        rr = []; cc = []
        for r, t in enumerate(idx):
            for bd in shapes[t]:
                if bd < bandCOV and bd in real: lab = real[bd][nprng.integers(len(real[bd]))]
                elif bd == bandCOV and nprng.random() < len(real.get(bd, [])) / max(1, nsplit(bd)) and bd in real: lab = real[bd][nprng.integers(len(real[bd]))]
                else: lab = (bd << 40) + int(nprng.integers(nsplit(bd)))
                rr.append(r); cc.append(lab)
        rr = np.array(rr, dtype=np.int64); cc = np.array(cc, dtype=np.int64)
        u, ci = np.unique(cc, return_inverse=True)
        key = np.unique(rr * len(u) + ci); rr = key // len(u); ci = key % len(u)
        alive = np.ones(R, dtype=bool)
        while True:
            m = alive[rr]; cn = np.bincount(ci[m], minlength=len(u))
            badr = np.unique(rr[m & (cn[ci] < 2)])
            if len(badr) == 0: break
            alive[badr] = False
        m = alive[rr]; incore = np.zeros(len(u), dtype=bool); incore[ci[m]] = True
        T = incore.copy()
        while True:
            outside = ~T[ci]; per = np.bincount(rr[outside], minlength=R)
            sel = outside & (per[rr] == 1)
            new_ = np.unique(ci[sel]); new_ = new_[~T[new_]]
            if len(new_) == 0: break
            T[new_] = True
        small = (u < COV)
        return int(alive.sum()), int(incore.sum()), int((incore & small).sum()), int((T & small).sum())
    for R in [int(float(v)) for v in opt["--sim"].split(",")]:
        r, c, cov, cov2 = sim(R)
        print("model R=%d: after singleton removal rows %d, cols %d (excess %d), split primes < COV covered %d of %d (with peeling %d)"
              % (R, r, c, r - c, cov, NCOV, cov2), flush=True)
