# Post-processing of k125s.c candidates (search only, NOT rigorous): same classification as span_search_c.py for (p, n).
# Writes the pickle format of span_search_c.py (read by span_export_n.py and analyze125.py):
#   list of (c, [(i, a), ...], |N|, lp) with lp None, int or tuple of the large primes.
# Re-checks each line with exact integers: |N| = p^a * (split primes < Y) * (ns primes) * m, m = product of the listed large
# primes (distinct, prime by python-flint, split, < LP, at most NLP); lines that fail are counted as inconsistent and dropped.
# With --norm, also recomputes |N(alpha)| independently (field.norm_fixed, fixed point, 176 bits; NOT rigorous, a cross-check).
#   python3 k125post.py p n Y LP NLP OUT.pkl CAND [CAND ...] [--ns NSB] [--norm]
import sys, os, pickle, math, flint
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "ref"))
args = sys.argv[1:]; NSB = 10 ** 4; NORM = False
if "--ns" in args: k = args.index("--ns"); NSB = int(float(args[k + 1])); del args[k:k + 2]
if "--norm" in args: NORM = True; args.remove("--norm")
p, nl, Y, LP, NLP, out = int(args[0]), int(args[1]), int(float(args[2])), int(float(args[3])), int(args[4]), args[5]
M = p ** (nl + 1); split = lambda q: q != p and pow(q, p - 1, M) == 1
def primes(n):
    s = bytearray([1]) * n; s[:2] = b"\x00\x00"
    for i in range(2, int(n ** .5) + 1):
        if s[i]: s[i * i::i] = bytearray(len(s[i * i::i]))
    return [i for i in range(n) if s[i]]
PR = primes(max(Y, NSB))
fb = [q for q in PR if q < Y and split(q)]
ns = [q for q in PR if q < NSB and q != p and not split(q) and (q < 1000 or pow(q, p - 1, p * p) == 1)] if nl > 1 else []
PFB = math.prod(fb); PNS = math.prod(ns)
F = None
if NORM:
    from field import Field
    F = Field(p, nl)
def strip(y, P):           # remove from y all primes dividing P; returns (rest, removed part)
    g = math.gcd(y, P); r = 1
    while g > 1:
        while y % g == 0: y //= g; r *= g
        g = math.gcd(y, g)
    return y, r
rels = []; bad = 0; nlines = 0; normbad = 0
for fn in args[6:]:
    for line in open(fn):
        if line.startswith("#"): continue
        nlines += 1
        fs = line.split("|"); c = int(fs[0]); coef = [(int(t.split(":")[0]), int(t.split(":")[1])) for t in fs[1].split()]
        x = int(fs[2], 16); m = int(fs[3]); lpl = [int(v) for v in fs[4].split()]
        y = x
        while y % p == 0: y //= p
        y, rfb = strip(y, PFB); y, rns = strip(y, PNS)
        ok = (y == m and m < LP ** NLP and math.prod(lpl) == m and len(set(lpl)) == len(lpl) and len(lpl) <= NLP
              and all(q < LP and split(q) and flint.fmpz(q).is_prime() for q in lpl) and x > 1 and (lpl or rfb > 1))
        if ok and NORM and F.norm_fixed(c, coef) != x: normbad += 1; ok = False
        if not ok: bad += 1; continue
        rels.append((c, coef, x, None if not lpl else (lpl[0] if len(lpl) == 1 else tuple(lpl))))
pickle.dump(rels, open(out, "wb"))
print("lines %d, relations %d (no large prime %d, 1: %d, 2: %d, 3: %d); inconsistent lines %d%s" % (nlines, len(rels),
      sum(1 for r in rels if r[3] is None), sum(1 for r in rels if isinstance(r[3], int)),
      sum(1 for r in rels if isinstance(r[3], tuple) and len(r[3]) == 2), sum(1 for r in rels if isinstance(r[3], tuple) and len(r[3]) == 3),
      bad, ("; norm mismatches %d" % normbad) if NORM else ""))
sys.exit(1 if bad else 0)
