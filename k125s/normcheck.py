# Exact cross-check of the norms computed by k125s.c (K125S_DUMP=1 output: "c | i:a ... | +hex" or "-hex").
# For alpha = c + sum a_i eta_i in k_{5^3}: Res(Phi_625, alpha(x)) = N_{Q(zeta_625)/Q}(alpha) = N_K(alpha)^4 (exact, python-flint),
# |N_K| = its integer 4th root (checked exactly: root^4 == resultant); the sign is the product of the signs of the 125 real
# conjugates (mpmath, 200 bits; a sign check only).   python3 normcheck.py DUMP [max_lines] [seed]
import sys, os, random, flint
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "ref"))
from field import Field
from mpmath import mp, cos, pi
mp.prec = 200
F = Field(5, 3); N, M = F.N, F.M
Phi = flint.fmpz_poly([1 if e % 125 == 0 else 0 for e in range(501)])        # Phi_625(x) = sum_{k<5} x^(125 k)
eta = [sum(cos(2 * pi * e / M) for e in ex) for ex in F.exps]
lines = [l for l in open(sys.argv[1]) if l.strip() and not l.startswith("#") and "|" in l]
mx = int(sys.argv[2]) if len(sys.argv) > 2 else len(lines)
if mx < len(lines): lines = random.Random(int(sys.argv[3]) if len(sys.argv) > 3 else 1).sample(lines, mx)
bad = 0; maxbits = 0
for l in lines:
    fs = l.split("|"); c = int(fs[0]); coef = [(int(t.split(":")[0]), int(t.split(":")[1])) for t in fs[1].split()]
    v = fs[2].strip(); val = int(v[1:], 16) * (-1 if v[0] == "-" else 1)
    co = [0] * M; co[0] = c
    for i, a in coef:
        for e in F.exps[i]: co[e] += a
    r = Phi.resultant(flint.fmpz_poly(co))
    a4 = int(flint.fmpz(r).root(4)) if r >= 0 else None
    sg = 1
    for j in range(N):
        x = c + sum(a * eta[(i + j) % N] for i, a in coef)
        if x < 0: sg = -sg
    ok = a4 is not None and a4 ** 4 == int(r) and sg * a4 == val
    maxbits = max(maxbits, abs(val).bit_length())
    if not ok:
        bad += 1
        if bad <= 5: print("MISMATCH", l.strip(), "exact", sg * (a4 or 0))
print("normcheck %s: %d elements, mismatches %d, largest |N| %d bits" % (sys.argv[1], len(lines), bad, maxbits))
sys.exit(1 if bad else 0)
