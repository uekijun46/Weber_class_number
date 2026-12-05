import sys, time, math
sys.path.insert(0, '/home/claude/kernel2')
from gpsi import *
from flint import arb, ctx
n = 47; logDa = 47**92
P = P_from_psi([Fr(1)])
Cr = Crude(n, len(P))
Kn = Kernel(n, logDa, P)
for l10, c in [(23.5, 0.3), (30, 0.4), (50, 0.5), (60, 0.75), (70, 1.0), (70, 1.25), (80, 1.5), (90, 2.0)]:
    ell = arb(l10) * arb(10).log()
    t = time.time()
    b = Cr.bound(P, Fr(c), Kn.Lam(ell), n)
    t1 = time.time() - t
    v, K = Kn.value(ell)
    print(l10, c, f"{t1:.2f}s", b.str(5), v.str(8), K, ' log10 crude*N^2 (sigma=1):', float((b.log() + 2*ell).mid())/math.log(10))
