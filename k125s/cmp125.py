# Compare two relation pickles as sets of (c, coefficients, |N|, large primes).   python3 cmp125.py A.pkl B.pkl
import sys, pickle
def key(r):
    c, coef, x, lp = r
    lp = () if lp is None else ((lp,) if isinstance(lp, int) else tuple(sorted(lp)))
    return (c, tuple(sorted(coef)), x, lp)
A = {key(r) for r in pickle.load(open(sys.argv[1], "rb"))}; B = {key(r) for r in pickle.load(open(sys.argv[2], "rb"))}
print("A %d, B %d, common %d, only A %d, only B %d -> %s" % (len(A), len(B), len(A & B), len(A - B), len(B - A), "IDENTICAL" if A == B else "DIFFERENT"))
for r in sorted(A - B)[:5]: print(" only A:", r)
for r in sorted(B - A)[:5]: print(" only B:", r)
sys.exit(0 if A == B else 1)
