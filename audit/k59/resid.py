# Independent residue of Nm(det) mod l for one set of the dump written by span_fast2.py (SPAN_DUMP):
# exact int64 evaluation (|coefficient| < 2^20 checked, so every sum of 58 products is < 2^56), w from PARI's
# znprimroot (another root of unity of order p than det_np.py's), determinants by PARI (matdet over F_l).
#   python3 resid.py DUMP set l
import sys, pickle, numpy as np, cypari2
pari = cypari2.Pari(); pari.allocatemem(4 * 10**9)
d = pickle.load(open(sys.argv[1], 'rb')); b = int(sys.argv[2]); l = int(sys.argv[3])
p = d['p']; cols = d['cols']; cand = d['cand']; rows = d['rows']; n = len(cols)
if not (pari('isprime(%d)' % l) and l % p == 1): raise SystemExit('l')
w = int(pari('lift(znprimroot(%d)^((%d-1)/%d))' % (l, l, p)))
if pow(w, p, l) != 1 or w == 1: raise SystemExit('w')
blk = cand[b * n:(b + 1) * n]
if len(blk) != n: raise SystemExit('set')
# V[d, e-1] = w^(e d) mod l, e = 1..p-1, d = 0..p-2
V = np.array([[pow(w, e * dd, l) for e in range(1, p)] for dd in range(p - 1)], dtype=np.int64)
M = np.zeros((p - 1, n, n), dtype=np.int64)          # M[e-1] = evaluation at w^e
for r, i in enumerate(blk):
    idx, co = rows[i]
    if not hasattr(co, 'shape'): co = np.array([list(c) + [0] * (p - 1 - len(c)) for c in co], dtype=object)
    co = np.array(co, dtype=np.int64)
    if np.abs(co).max() >= 2 ** 20: raise SystemExit('coefficient too large for int64')
    ev = (co @ V) % l                                  # exact: < 58 * 2^20 * 2^31 < 2^57
    M[:, r, idx] = ev.T
v = 1
for e in range(p - 1):
    A = pari.matrix(n, n, [int(x) for x in M[e].ravel()])
    det = int(pari.lift(pari.matdet(A * pari('Mod(1,%d)' % l))))
    v = v * det % l
print("set %d l %d w %d residue %d" % (b, l, w, v))
