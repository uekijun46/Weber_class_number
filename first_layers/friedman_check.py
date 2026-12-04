from flint import arb, acb, ctx, dirichlet_char
import mpmath as mp
ctx.prec = 120; mp.mp.dps = 25
for p in [5, 7, 11]:
    n = p; m = p * p
    chars = [dirichlet_char(m, a) for a in range(1, m) if a % p and int(dirichlet_char(m, a).order()) == p]
    logD = 2 * (p - 1) * arb(p).log(); lpd = n * arb.pi().log() - logD
    rK = acb(1)
    for ch in chars: rK *= ch.l(acb(1))
    hR = (logD / 2).exp() * rK.real / arb(2) ** (n - 1)
    c = 0.75
    def f(t):
        z = acb(c) + acb(0, 1) * acb(mp.mpf(t)); s = 2 * z
        v = s.zeta()
        for ch in chars: v *= ch.l(s)
        w = (-z * lpd).exp() * (4 * z - 1) * z.gamma() ** n * v
        return mp.mpf(w.real.mid().str(25, radius=False))
    I = mp.quad(f, mp.linspace(0, 60, 121))
    S = I / (mp.mpf(2) ** n * mp.pi)
    print(f"k_{p}: 4*sum_all g = {mp.nstr(4*S, 15)}   hR (class number formula) = {hR.str(15)}", flush=True)
