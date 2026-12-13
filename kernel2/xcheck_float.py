"""Cross-check of the Arb residue-series kernel (gpsi.Kernel) against the independent float code kernel/kern.py
(trapezoid rule on the saddle line), and of G_M^psi against kern.GM_vals."""
import sys, math, numpy as np
sys.path.insert(0, '/home/claude/kernel'); sys.path.insert(0, '/home/claude/kernel2')
import kern
from gpsi import Kernel, P_from_psi, Fr
from flint import arb
cases = [('k53', 53, [0.05819, 3.76724], [6.5, 15, 25, 26.6, 26.7, 30, 45, 60, 75]),
         ('k47', 47, [3.70778, -18.3152, 29.9362], [6.5, 15, 22.9, 23.0, 30, 49.05, 60, 66])]
for name, p, a, pts in cases:
    P = P_from_psi([Fr(str(x)) for x in a])
    Kn = Kernel(p, p ** (2 * (p - 1)), P, prec=640, Kmax=80)
    class F0: pass
    F = F0(); F.n = p; F.logD = 2 * (p - 1) * math.log(p)
    psi = lambda u, a=a: sum(c * u ** (2 * k) for k, c in enumerate(a))
    worst = 0
    for l10 in pts:
        ell = l10 * math.log(10)
        V, S = kern.kernel_vals(F, [ell], [psi])
        fl = V[0, 0] * math.exp(S[0])
        v, K = Kn.value(arb(ell))
        rel = abs(fl - float(v.mid())) / abs(float(v.mid()))
        worst = max(worst, rel)
        print(f"{name} 10^{l10}: arb {v.str(10)}  float {fl:.10e}  rel diff {rel:.1e}")
    print(name, 'worst rel diff', f"{worst:.1e}")
