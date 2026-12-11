# Compare the relations found by k59s.c on one part (start mode, parts from kparts.c) with the relations of an earlier
# complete search of the same weight (e.g. k_53, branch k53-data, all parts of w = 9 and w = 10 were run).  Search side only.
#   python3 check_known.py PARTS.txt j NEW.pkl KNOWN.pkl[.gz] [...]
#   python3 check_known.py stripe:N:w:J j NEW.pkl KNOWN.pkl[.gz] [...]   (part j of the round-robin partition of k53s.c:
#        the canonical supports whose combination (i_1, ..., i_(w-1)) has lexicographic rank t with t mod J = j)
# The supports of part j are the canonical supports from the start of part j (inclusive) to the start of part j+1 (exclusive),
# in the lexicographic order of (i_1, ..., i_(w-1)).  Relations are compared by (c, coefficients) and then |N| and large primes.
# Prints "MATCH" or "DIFFER" (no assert; exit code 0 / 1).
import sys, pickle, gzip
parts, j, newf = sys.argv[1], int(sys.argv[2]), sys.argv[3]
from math import comb
def lexrank(c, n):   # rank of the combination c (increasing, entries in 1..n) among all combinations of its size, lex order
    k = len(c); r = 0; prev = 0
    for i, ci in enumerate(c):
        for v in range(prev + 1, ci): r += comb(n - v, k - i - 1)
        prev = ci
    return r
if parts.startswith('stripe:'):
    N, w, J = map(int, parts.split(':')[1:])
    start = end = None
    def inside(r):
        I = [i for i, a in r[1]]
        if len(I) != w or I[0] != 0: return False
        return lexrank(I[1:], N - 1) % J == j
else:
    rows = [l.split() for l in open(parts) if not l.startswith('#')]
    hdr = [l for l in open(parts) if l.startswith('#')][0]
    w = int(hdr.split('w=')[1].split()[0])
    start = tuple(map(int, rows[j][2].split(',')))
    end = tuple(map(int, rows[j + 1][2].split(','))) if j + 1 < len(rows) else None
    def inside(r):
        I = [i for i, a in r[1]]
        if len(I) != w or I[0] != 0: return False
        s = tuple(I[1:])
        return s >= start and (end is None or s < end)
def load(f): return pickle.load(gzip.open(f) if f.endswith('.gz') else open(f, 'rb'))
key = lambda r: (r[0], tuple(r[1]))
val = lambda r: (r[2], r[3] if not isinstance(r[3], list) else tuple(r[3]))
new = {key(r): val(r) for r in load(newf)}
known = {}
for f in sys.argv[4:]:
    for r in load(f):
        if inside(r): known[key(r)] = val(r)
outside = [k for k in new if not inside((k[0], list(k[1])))]
onlyk = [k for k in known if k not in new]; onlyn = [k for k in new if k not in known]
diffv = [k for k in known if k in new and known[k] != new[k]]
print(f"part {j} (w={w}, start {start}, end {end}): known {len(known)}, new {len(new)}, common {len(known) - len(onlyk)}, "
      f"only known {len(onlyk)}, only new {len(onlyn)}, different |N| or large primes {len(diffv)}, new outside the part {len(outside)}")
ok = not onlyk and not onlyn and not diffv and not outside
print("MATCH" if ok else "DIFFER")
for k in (onlyk + onlyn + diffv)[:5]: print("  e.g.", k)
sys.exit(0 if ok else 1)
