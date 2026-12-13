#!/usr/bin/env python3
# Generator of corrupted certificates (negative tests) and of beta^2 / beta*tau(beta) rows.  Search side, not rigorous:
# every output is checked by the verifiers.   python3 gen_neg.py CERT OUTDIR
#  N1  one coefficient of the first data row changed by +1                      -> must fail (norm)
#  N2  a split prime of the first data row replaced by the next split prime    -> must fail (norm)
#  N3  beta^2 appended (norm correct; beta^2 lies twice in the same prime above each q of beta) -> must fail (ideals)
#  N4  header of another field                                                  -> must fail
#  N5  a non-split prime with an exponent that is not a multiple of its residue degree -> must fail
#  P1  beta * tau(beta) appended (norm correct, two different primes)          -> must pass, same T
#  N6  every row alpha replaced by tau^s(alpha) (random s per row)              -> must pass with the same output
import sys, os, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "ref"))
from mpmath import mp, mpf, cos, pi, matrix, qr_solve, nint
from verify import K, is_prime, parse_coef
cert, outd = sys.argv[1], sys.argv[2]; os.makedirs(outd, exist_ok=True)
lines = open(cert).read().split("\n")
hd = lines[0].split(); p, nl = int(hd[2]), int(hd[3]); F = K(p, nl); N = F.N; M = F.M
data = [i for i, s in enumerate(lines) if s.strip() and not s.startswith("#")]
def parse(s):
    c, co, fa = s.split("|"); return int(c), parse_coef(co), [(int(t.split("^")[0]), int(t.split("^")[1])) for t in fa.split()]
def fmt(c, coef, fac): return "%d | %s | %s" % (c, " ".join("%d:%d" % (i, a) for i, a in coef), " ".join("%d^%d" % (q, k) for q, k in sorted(fac)))
def write(name, ls): open(os.path.join(outd, name), "w").write("\n".join(ls))
# N1
L = list(lines); c, coef, fac = parse(L[data[0]]); coef2 = [(i, a + (1 if t == 0 else 0)) for t, (i, a) in enumerate(coef)]
L[data[0]] = fmt(c, [(i, a) for i, a in coef2 if a], fac); write("N1.txt", L)
# N2
L = list(lines); c, coef, fac = parse(L[data[0]])
t = next(t for t, (q, k) in enumerate(fac) if q != p and F.split(q)); q = fac[t][0]; q2 = q + 1
while not (is_prime(q2) and F.split(q2)): q2 += 1
fac2 = list(fac); fac2[t] = (q2, fac[t][1]); L[data[0]] = fmt(c, coef, fac2); write("N2.txt", L)
# N4
L = list(lines); L[0] = "# field %d %d" % (p, nl + 1); write("N4.txt", L)
# N5: a non-split prime r (residue degree f > 1) with exponent 1 times ... (norm adjusted so only the degree check fails)
L = list(lines); c, coef, fac = parse(L[data[0]])
r = next(r for r in range(3, 10 ** 4) if is_prime(r) and r != p and not F.split(r))
L[data[0]] = fmt(c, coef, fac + [(r, 1)]); write("N5.txt", L)
# conjugates numerically (search side only)
mp.dps = 60 + 3 * N
eta = [sum(cos(2 * pi * e / M) for e in ex) for ex in F.exps]
def conj(c, coef): return [c + sum(a * eta[(i + j) % N] for i, a in coef) for j in range(N)]
# The eta_i satisfy N/p linear relations (sum over each class i = r mod N/p is 0), so a_r = 0 for r < N/p normalizes.
m0 = N // p; idx = list(range(m0, N))
A = matrix(N, 1 + len(idx))
for j in range(N):
    A[j, 0] = 1
    for t, i in enumerate(idx): A[j, 1 + t] = eta[(i + j) % N]
def back(vals):                                       # c + sum_{i >= N/p} a_i eta_(i+j) = vals[j] (least squares, exact if consistent)
    x, res = qr_solve(A, matrix(vals)); xs = [nint(v) for v in x]
    if res > mpf(10) ** -20 or max(abs(v - w) for v, w in zip(x, xs)) > mpf(10) ** -20: return None
    xs = [int(v) for v in xs]; return xs[0], [(i, xs[1 + t]) for t, i in enumerate(idx) if xs[1 + t]]
rnd = random.Random(1)
for s in data[:200]:
    c, coef, fac = parse(lines[s])
    if not any(F.split(q) for q, k in fac): continue
    v = conj(c, coef)
    b2 = back([x * x for x in v]); bt = back([v[j] * v[(j + 1) % N] for j in range(N)])
    if b2 is None or bt is None: continue
    fac2 = [(q, 2 * k) for q, k in fac]
    if F.norm(*b2) != eval("*".join("%d**%d" % (q, k) for q, k in fac2)) or F.norm(*bt) != eval("*".join("%d**%d" % (q, k) for q, k in fac2)): continue
    write("N3.txt", lines + [fmt(b2[0], b2[1], fac2)]); write("P1.txt", lines + [fmt(bt[0], bt[1], fac2)])
    print("N3/P1 from row:", lines[s]); break
else: print("no row usable for N3/P1")
# N6: tau^s(alpha) = c + sum a_i eta_(i+s)
L = list(lines)
for s in data:
    c, coef, fac = parse(L[s]); sh = rnd.randrange(N)
    L[s] = fmt(c, sorted(((i + sh) % N, a) for i, a in coef), fac)
write("N6.txt", L)
print("written to", outd)
