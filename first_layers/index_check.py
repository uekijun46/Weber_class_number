import mpmath as mp
from flint import arb, acb, ctx, dirichlet_char
mp.mp.dps = 40; ctx.prec = 150
for p in [31, 37, 43]:
    m = p * p; g = 1 + p
    Delta = sorted({pow(a, p, m) for a in range(1, p)})
    def logabs_eta(j, emb):   # log |sigma^j eta| under embedding zeta -> zeta^emb
        s = mp.mpf(0); gj = pow(g, j, m)
        for d in Delta:
            s += mp.log(abs(mp.sin(mp.pi * gj * g * d * emb / m))) - mp.log(abs(mp.sin(mp.pi * gj * d * emb / m)))
        return s
    embs = [pow(g, k, m) for k in range(p)]
    A = mp.matrix([[logabs_eta(j, embs[k]) for k in range(p - 1)] for j in range(p - 1)])
    RC = abs(mp.det(A))
    chars = [dirichlet_char(m, a) for a in range(1, m) if a % p and int(dirichlet_char(m, a).order()) == p]
    rK = acb(1)
    for ch in chars: rK *= ch.l(acb(1))
    hR = mp.mpf(((2 * (p - 1) * arb(p).log() / 2).exp() * rK.real / arb(2) ** (p - 1)).mid().str(30, radius=False))
    print(p, "R(C)/hR =", mp.nstr(RC / hR, 20), " log2 =", mp.nstr(mp.log(RC / hR, 2), 15))
