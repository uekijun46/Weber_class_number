# For relations (pickles): the stage-1 remainder of k125s.c, rem = log2|N| - sum_{q | N, q split, q < B1} log2 q - min(v_p, VE) log2 p
# (each prime credited once, as in k125s.c), to choose T1.  Elements with v_p >= VE always survive (rem = -1 here).
#   python3 remstat.py B1 FILES...
import sys, pickle, math, glob, collections
B1 = float(sys.argv[1]); p, M, VE = 5, 625, 12
split = lambda q: q != p and pow(q, 4, M) == 1
small = [q for q in range(2, int(B1)) if split(q) and all(q % d for d in range(2, int(q ** .5) + 1))]
byw = collections.defaultdict(list)
for pat in sys.argv[2:]:
    for fn in glob.glob(pat):
        for c, coef, x, lp in pickle.load(open(fn, "rb")):
            v = 0; y = x
            while y % p == 0 and v < VE: y //= p; v += 1
            rem = -1.0 if v >= VE else math.log2(x) - sum(math.log2(q) for q in small if x % q == 0) - v * math.log2(p)
            byw[len(coef)].append(rem)
for w in sorted(byw):
    r = sorted(byw[w]); n = len(r)
    print("w=%d relations %d: fraction with rem <= T:" % (w, n), " ".join("%d:%.3f" % (T, sum(1 for x in r if x <= T) / n) for T in (130, 140, 150, 160, 170, 180, 190, 200)))
