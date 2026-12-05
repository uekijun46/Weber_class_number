import sys, time, math
sys.path.insert(0, '/home/claude/wcn-fl/first_layers'); sys.path.insert(0, '/home/claude/kernel2')
from gfun import g_residue, g_contour
from gpsi import *
from flint import arb, ctx
n = 47; logD = 2*46*math.log(47)
ctx.prec = 200
logDa = 2*46*arb(47).log()
P = P_from_psi([Fr(1)])
print(P)
Kn = Kernel(n, logDa, P)
for l10 in [6, 15, 22.9, 23, 30, 50, 70, 90]:
    ell = arb(l10) * arb(10).log()
    t = time.time(); v, K = Kn.value(ell); t1 = time.time() - t
    ref = g_residue(n, 2*ell - logDa)
    print(l10, v.str(10), K, f"{t1:.3f}s", ref.str(10))
# contour check at large
for l10 in [50, 70]:
    ell = arb(l10) * arb(10).log()
    print('contour', l10, g_contour(n, 2*ell-logDa, 0.5 if l10 == 50 else 1.0).str(10))
