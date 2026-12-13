import sys, time, math
sys.path.insert(0, '/home/claude/kernel2')
from gpsi import *
from flint import arb, ctx
n = 47; logDa = 47**92
P = P_from_psi([Fr(1)])
for prec in [320, 640]:
    Kn = Kernel(n, logDa, P, prec=prec, Kmax=60)
    for l10 in [50, 60, 70, 80, 90]:
        ell = arb(l10 * math.log(10))  # exact double
        t = time.time(); v, K = Kn.value(ell); t1 = time.time() - t
        print(prec, l10, v.str(8, radius=True), K, f"{t1:.3f}s")
