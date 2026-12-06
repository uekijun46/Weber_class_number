# Numerical check (float, NOT a proof) of the trace form of k_{5^3} used for the norm bound in k125s.c:
#   Tr(eta_a eta_b) = 500 [a = b] - 125 [a = b mod 25, a != b],  Tr(eta_a) = 0,
# hence Tr(alpha^2)/125 = c^2 + 5 sum a_i^2 - sum_{r mod 25} S_r^2 <= c^2 + 5 sum a_i^2   (alpha = c + sum a_i eta_i).
# The exact statement follows from Tr(zeta^m) = phi(125)... (see span_n.py header); this script only confirms the numbers.
import sys, math
sys.path.insert(0, "ref")
from field import Field
from mpmath import mp, mpf, cos, pi
mp.prec = 200
F = Field(5, 3); N = F.N; M = F.M
E = [[sum(cos(2 * pi * e * pow(F.g, j, M) / M) for e in ex) for ex in F.exps] for j in range(1)]
eta = [sum(cos(2 * pi * e / M) for e in ex) for ex in F.exps]
# conjugates: sigma_j(eta_i) = eta_{i+j}
bad = 0
for a in range(N):
    tr = sum(eta[(a + j) % N] for j in range(N))
    if abs(tr) > 1e-40: bad += 1
for a in range(0, N, 7):
    for b in range(N):
        t = sum(eta[(a + j) % N] * eta[(b + j) % N] for j in range(N))
        want = 500 if a == b else (-125 if (a - b) % 25 == 0 else 0)
        if abs(t - want) > 1e-30: bad += 1
print("gram125: mismatches", bad)
sys.exit(1 if bad else 0)
