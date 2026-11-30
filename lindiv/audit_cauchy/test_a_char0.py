"""Step (2) of the proof of Theorem S, the characteristic 0 identity, checked with complex floating point:
   sum_c chibar0(c) R0(zeta0^c) == - tau(chibar0) * B_{1,psi},   psi = chi0 * omega^-1,  B_{1,psi} = (1/F) sum_{a<F} psi(a) a,
and  (2 - psi^-1(2)) B_{1,psi} == - sum_{0<a<F/2} psi(a)   (Lemma R, step 3; taken as given, rechecked anyway)."""
import cmath, math
from aud_common import *
def run(p, ell, n, k=1):
    M = p ** (n + 1); F = ell * M; pn = p ** n
    D = Delta(p, n); jl = {}
    x = 1
    for j in range(pn):
        for d in D: jl[d * x % M] = j
        x = x * (1 + p) % M
    chi = lambda a: 0 if a % p == 0 else cmath.exp(2j * math.pi * k * jl[a % M] / pn)
    g = prim_root(ell); dl = {pow(g, a, ell): a for a in range(ell - 1)}
    om = lambda a: 0 if a % ell == 0 else cmath.exp(2j * math.pi * dl[a % ell] / (ell - 1))     # a faithful character mod ell
    psi = lambda a: chi(a) * (om(a).conjugate() if a % ell else 0)
    z0 = cmath.exp(2j * math.pi / M)
    lhs = 0
    for c in range(1, M):
        if c % p == 0: continue
        zc = z0 ** c
        R0 = sum(om(b).conjugate() * zc ** b for b in range(1, ell)) / (1 - zc ** ell)
        lhs += chi(c).conjugate() * R0
    tau = sum(chi(c).conjugate() * z0 ** c for c in range(1, M))
    B = sum(psi(a) * a for a in range(1, F)) / F
    e1 = abs(lhs + tau * B)
    e2 = abs((2 - psi(2).conjugate()) * B + sum(psi(a) for a in range(1, (F + 1) // 2)))
    return e1, e2, abs(lhs)
for a in [(5, 7, 1), (5, 11, 1), (5, 3, 2), (5, 11, 2, 3), (7, 3, 1), (7, 5, 1, 2), (7, 29, 1), (7, 13, 2, 5), (3, 7, 1), (3, 7, 2), (3, 5, 3), (11, 23, 1), (5, 7, 3, 7)]:
    e1, e2, sz = run(*a)
    print(a, f"|lhs + tau*B| = {e1:.2e}   |(2-psibar(2))B + sum_(a<F/2) psi(a)| = {e2:.2e}   (|lhs| = {sz:.3f})")
