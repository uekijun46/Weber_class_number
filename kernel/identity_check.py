"""Check R*psi(1) = 4 sum_{all a} g^psi(N a^2/D) for k_5, k_7 (all ideals principal, h=1) with polynomial psi.
Sum over all ideals via the Mellin integral against zeta_K(2z) (flint L-functions), trapezoid in t."""
import sys, math, numpy as np
sys.path.insert(0, '/home/claude/kernel')
from kern import chars_kp
from flint import acb, arb, ctx
ctx.prec = 64
psi_c = [2.68069, -10.63919, 15.6657]  # psi(u) = sum c_k u^{2k}, the p=31 LP optimum
for p in [5, 7]:
    n = p; chars = chars_kp(p)
    logD = 2 * (p - 1) * math.log(p)
    r = acb(1)
    for ch in chars: r *= ch.l(acb(1))
    hR = math.exp(logD / 2) * float(r.real.mid()) / 2 ** (n - 1)
    lpd = n * math.log(math.pi) - logD
    c = 0.75; h = 0.02; T = 60
    tot = 0.0
    for k in range(0, int(T / h) + 1):
        t = k * h; z = acb(c, t); s = 2 * z
        v = s.zeta()
        for ch in chars: v *= ch.l(s)
        u = s - 0.5
        ps = sum(ck * u ** (2 * i) for i, ck in enumerate(psi_c))
        w = (-z * arb(lpd)).exp() * (4 * z - 1) * z.gamma() ** n * v * ps
        tot += float(w.real.mid()) * (0.5 if k == 0 else 1.0)
    S = 2 * tot * h / (2 * math.pi) / 2 ** n
    psi1 = sum(ck * 0.25 ** i for i, ck in enumerate(psi_c))
    print(f"k_{p}: 4*sum_all g^psi = {4*S:.12e}   psi(1)*hR = {psi1*hR:.12e}  ratio {4*S/(psi1*hR):.10f}")
