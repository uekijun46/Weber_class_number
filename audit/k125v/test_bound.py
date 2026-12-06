#!/usr/bin/env python3
# The elem-mode coefficient bound of det_np_n.bounds (Bc) against the exact coefficients of d = det C in A = Z[x]/(Phi_N):
# exact det by PARI matdet over Q[x]/(Phi_N) (t_POLMOD), random and structured matrices.  Also checks the norm bound Bn and
# the trace identity Tr(e conj e) = N sum c^2 - m sum S_r^2 against sum_k |e(zeta^k)|^2 (arb).
import sys, random, math
sys.path.insert(0, "/home/claude/weber_class_number/k125v")
import det_np_n as D
import cypari2
from flint import fmpz_poly, acb, arb, ctx
pari = cypari2.Pari(); pari.allocatemem(10**9)
def fail(m): raise SystemExit("TEST FAILED: " + m)
rnd = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
worst = {}
ntests = 0
for (p, nl) in [(3, 2), (5, 2), (3, 3), (5, 3), (7, 2), (3, 4)]:
    L = D.Layer(p, nl); N, ph, m = L.N, L.ph, L.m
    Phi = pari.polcyclo(N, 'x')
    ctx.prec = 200
    zs = [acb(arb(2 * k) / N).exp_pi_i() for k in L.us]
    # trace identity on random elements
    for _ in range(20):
        co = [rnd.randint(-50, 50) for _ in range(ph)]
        s = arb(0)
        for z in zs:
            v = acb(0)
            for a, c in enumerate(co): v += c * z ** a
            s += abs(v) ** 2
        t = L.tr(co)
        if not (s.contains(t) or abs(s - t) < 1e-20): fail("trace identity p=%d n=%d" % (p, nl))
        if t < m * sum(c * c for c in co): fail("Tr >= m sum c^2 violated")
    for trial in range(60 if ph <= 54 else 25):
        n = rnd.choice([1, 2, 3, 4, 5] if ph <= 20 else [1, 2, 3])
        kind = rnd.choice(["dense", "sparse", "units", "struct", "big"])
        mat = []
        for i in range(n):
            row = []
            for j in range(n):
                if kind == "dense": co = [rnd.randint(-3, 3) for _ in range(ph)]
                elif kind == "big": co = [rnd.randint(-10**6, 10**6) for _ in range(ph)]
                elif kind == "sparse": co = [rnd.choice([0] * 8 + [1, -1, 2]) for _ in range(ph)]
                elif kind == "units":
                    e = fmpz_poly([0] * rnd.randrange(N) + [rnd.choice([1, -1])]) % L.Phi; co = [int(v) for v in e.coeffs()]
                else:                                       # 0/1 sums of x^j over J (relation rows), reduced
                    J = rnd.sample(range(N), rnd.randint(1, N)); e = sum((fmpz_poly([0] * jj + [1]) for jj in J), fmpz_poly([])) % L.Phi
                    co = [int(v) for v in e.coeffs()]
                co = co + [0] * (ph - len(co)); row.append(co)
            mat.append(row)
        rp, cp, arr = [], [], []
        for i in range(n):
            for j in range(n):
                if any(mat[i][j]): rp.append(i); cp.append(j); arr.append(mat[i][j])
        import numpy as np
        if not arr: continue
        M = D.Mat(n, ph, rp, cp, co64=np.array(arr, dtype=np.int64))
        Bn, Bc = D.bounds(L, M)
        if Bn is None: continue
        P = pari.matrix(n, n, [pari.Mod(pari.Pol(list(reversed(c)), 'x'), Phi) for r in mat for c in r])
        d = pari.lift(pari.matdet(P))
        dc = [int(pari.polcoef(d, a, 'x')) for a in range(ph)]
        nm = abs(int(pari.polresultant(Phi, d))) if any(dc) else 0
        mx = max(abs(c) for c in dc)
        if mx > Bc: fail("coefficient %d > Bc %d (p=%d n=%d %s)" % (mx, Bc, p, nl, kind))
        if nm > Bn: fail("norm > Bn")
        # det_np_n.nm_det in both modes against PARI
        for mode in ("elem", "norm"):
            v, K = D.nm_det(L, M, mode)
            if int(v) != nm: fail("nm_det %s mode %d != PARI %d (p=%d n=%d %s)" % (mode, int(v), nm, p, nl, kind))
        r = (mx / int(Bc)) if Bc else 0
        if r > worst.get((p, nl), (0,))[0]: worst[(p, nl)] = (r, kind, n)
        ntests += 1
print("OK: %d matrices, all |c_a| <= Bc, |Nm| <= Bn, nm_det (elem, norm) == PARI; worst ratio max|c_a|/Bc: %s" % (ntests, {k: (round(v[0], 4), v[1], v[2]) for k, v in worst.items()}))
