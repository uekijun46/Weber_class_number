# Why the production setting misses relations (val/refind_*): T1 (stage-1 remainder > T1), MFB (3 large primes, m >= MFB),
# otherwise rho (cap reached).   python3 losscause.py B1 T1 MFB NAMES...
import sys, pickle, math
B1, T1, MFB = float(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3]); p, VE = 5, 12
small = [q for q in range(2, int(B1)) if q != p and pow(q, 4, 625) == 1 and all(q % d for d in range(2, int(q ** .5) + 1))]
def key(r):
    c, coef, x, lp = r
    lp = () if lp is None else ((lp,) if isinstance(lp, int) else tuple(sorted(lp)))
    return (c, tuple(sorted(coef)), x, lp)
for w in (5, 6, 7, 8):
    tot = {"T1": 0, "MFB": 0, "rho": 0}; nold = 0; lpw = {"T1": [], "MFB": [], "rho": []}
    for name in sys.argv[4:]:
        if not name.startswith("w%d_" % w): continue
        old = {key(r) for r in pickle.load(open("data/%s.pkl" % name, "rb"))}
        new = {key(r) for r in pickle.load(open("val/refind_%s.pkl" % name, "rb"))}
        nold += len(old)
        for c, coef, x, lp in old - new:
            v = 0; y = x
            while y % p == 0 and v < VE: y //= p; v += 1
            rem = math.log2(x) - sum(math.log2(q) for q in small if x % q == 0) - v * math.log2(p)
            m = math.prod(lp)
            cause = "T1" if (v < VE and rem > T1) else ("MFB" if len(lp) == 3 and m >= MFB else "rho")
            tot[cause] += 1; lpw[cause].append(math.log10(max(lp)))
    if nold: print("w=%d: old %d, missed: %s; median log10(largest LP): %s" % (w, nold, tot, {k: round(sorted(v)[len(v) // 2], 2) for k, v in lpw.items() if v}))
