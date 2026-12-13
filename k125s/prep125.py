# Precomputation for k125s.c (search only, NOT rigorous): aux primes l = 1 mod M (< 2^31), images of eta_i mod l,
# factor base (split primes q < Ymax, i.e. q^(p-1) = 1 mod M), and the non-split primes removed from the norms
# (exactly the list `ns` of span_search_c.py: q < NSB, q != p, not split, and q < 1000 or q^(p-1) = 1 mod p^2),
# each with its residue degree f in k_{p^n} (used only for the early-abort estimate).
#   python3 prep125.py p n Ymax OUT [--ns NSB]      (NSB default 1e4, as span_search_c.py)
import sys, random, numpy as np, flint
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__file__), "ref"))
from field import Field
args = sys.argv[1:]; NSB = 10 ** 4
if "--ns" in args: k = args.index("--ns"); NSB = int(float(args[k + 1])); del args[k:k + 2]
p, nl, Ymax, out = int(args[0]), int(args[1]), int(float(args[2])), args[3]
F = Field(p, nl); N = F.N; M = F.M; rnd = random.Random(12345)
ls = []; l = (2 ** 31 // M) * M + 1
while len(ls) < 24:
    l -= M
    if flint.fmpz(l).is_prime(): ls.append(l)
s = np.ones(max(Ymax, NSB) + 1, dtype=bool); s[:2] = False
for i in range(2, int(len(s) ** .5) + 1):
    if s[i]: s[i * i::i] = False
pr = np.nonzero(s)[0]
fb = [int(q) for q in pr if q < Ymax and q != p and pow(int(q), p - 1, M) == 1]
def resdeg(q):            # residue degree of q in k_{p^n}: order of q^(p-1) in (Z/M)^*  (the subgroup H has order p-1)
    x = pow(q, p - 1, M); f = 1; y = x
    while y != 1: y = y * x % M; f += 1
    return f
ns = [int(q) for q in pr if q < NSB and q != p and not F.split(int(q)) and (q < 1000 or pow(int(q), p - 1, p * p) == 1)] if nl > 1 else []
with open(out, "w") as f:
    f.write("%d %d %d %d %d %d %d %d\n" % (p, nl, N, M, len(ls), len(fb), len(ns), Ymax))
    for l in ls: f.write("%d %s\n" % (l, " ".join(map(str, F.periods_mod(l, rnd)))))
    f.write(" ".join(map(str, fb)) + "\n")
    f.write(" ".join("%d %d" % (q, resdeg(q)) for q in ns) + "\n")
print("aux primes", len(ls), "factor base", len(fb), "below", Ymax, "; non-split primes removed:", len(ns), "below", NSB)
