"""Floating-point LP for psi with a positivity margin (only used to CHOOSE psi; the bound is then proved by bound.py).

maximize G_M^psi - zeta_K(2 sigma) t   s.t. psi(1) = 1,
   -g^psi(N^2/D) N^{2 sigma} <= t           on the grid N >= Y0,
   g^psi(N^2/D) >= eps |g^1(N^2/D)|           on the grid N >= 10^{z0 + Delta}, z0 = zero of g^1 (baseline).
Usage: lpm.py FIELDTAG D eps Delta [step]     FIELDTAG: 47 | 53@1e6 | 53@3e5 ...
"""
import sys, math, pickle, numpy as np
sys.path.insert(0, '/home/claude/kernel')
from kern import *
from fam import *
from scipy.optimize import linprog


def get_field(tag):
    if tag == '47': return field_kp_file(47, '/home/claude/weber_class_number/relations/k47_1/span_primes2.txt', hR=9.66585379953e62)
    kind, Y = tag.split('@'); Y = float(Y)
    if kind == '53': return field_estimate(('p', 53, 1), Y)
    raise ValueError(tag)


def lp_margin(st, cols, sigma, eps, z0, cmax_coef=1e4):
    l10 = st.l10; mask = l10 >= st.logY0
    lN = l10[mask] * math.log(10)
    V = st.V[mask][:, cols]; S = st.S[mask]; V0 = st.V[mask][:, 0]
    scale = math.log(abs(st.G[0]))
    step = (l10[1] - l10[0]) * math.log(10)
    w = np.exp(S + 2 * sigma * (lN + step) - scale)
    A = -V * w[:, None]
    Si = S[1:-1]
    Km = V[:-2] * np.exp(S[:-2] - Si)[:, None]; K0 = V[1:-1]; Kp = V[2:] * np.exp(S[2:] - Si)[:, None]
    D2 = Kp - 2 * K0 + Km
    A2 = -(K0 - D2 / 8) * np.exp(Si + 2 * sigma * (lN[1:-1] + step) - scale)[:, None]
    A = np.vstack([A, A2])
    r = np.abs(A).max(axis=1); keep = r > 1e-40
    A = A[keep]; r = np.maximum(r[keep], 1.0)
    zk = st.F.zetaK(2 * sigma)
    m = len(cols)
    cobj = np.concatenate([-st.G[cols] / math.exp(scale), [zk]])
    Aub = np.hstack([A / r[:, None], -(1 / r)[:, None]]); bub = np.zeros(len(A))
    # margin rows: -V coef <= -eps |V0|
    mm = l10[mask] >= z0
    if eps > 0 and mm.any():
        Vm = V[mm]; nr = np.abs(Vm).max(axis=1) + np.abs(V0[mm])
        Am = np.hstack([-Vm / nr[:, None], np.zeros((mm.sum(), 1))]); bm = -eps * np.abs(V0[mm]) / nr
        Aub = np.vstack([Aub, Am]); bub = np.concatenate([bub, bm])
    Aeq = np.concatenate([st.at1[cols], [0.0]])[None, :]; beq = [1.0]
    bounds = [(-cmax_coef, cmax_coef)] * m + [(0, None)]
    res = linprog(cobj, A_ub=Aub, b_ub=bub, A_eq=Aeq, b_eq=beq, bounds=bounds, method='highs')
    if res.status != 0: return None
    coef = np.zeros(len(st.names)); coef[cols] = res.x[:m]
    return coef


if __name__ == '__main__':
    tag = sys.argv[1]; Ds = [int(x) for x in sys.argv[2].split(',')]; epss = [float(x) for x in sys.argv[3].split(',')]
    Delta = float(sys.argv[4])
    step = float(sys.argv[5]) if len(sys.argv) > 5 else 1 / 256
    F = get_field(tag)
    basis, names, at1 = make_basis([], [], [], polydeg=2 * max(Ds))
    st = Setup(F, basis, names, at1, lam_max=0.0, cmax=20.0, step=step, lo10=math.log10(F.Y0) - 0.01)
    fine = Setup(F, basis, names, at1, lam_max=0.0, cmax=20.0, step=step / 4, lo10=math.log10(F.Y0) - 0.001)
    K0 = st.V[:, 0]; idx = np.nonzero((st.l10 >= st.logY0) & (K0 > 0))[0]
    z0 = st.l10[idx[0]]
    print(F.name, 'baseline zero at 10^%.3f' % z0, 'margin from 10^%.3f' % (z0 + Delta), flush=True)
    for D in Ds:
        for eps in epss:
            best = None
            for s in [0.505, 0.51, 0.52, 0.55, 0.6]:
                for cm in [1e2, 1e3, 1e4]:
                    cf = lp_margin(st, list(range(D + 1)), s, eps, z0 + Delta, cmax_coef=cm)
                    if cf is None: continue
                    r = fine.evaluate(cf)
                    if r['Rlow'] > 0 and (best is None or r['Rlow'] > best[0]['Rlow']): best = (r, cf, s, cm)
            if best is None:
                print(f"deg {2*D} eps {eps}: no candidate", flush=True); continue
            r, cf, s, cm = best
            print(f"deg {2*D} eps {eps} Delta {Delta}: log10 B = {r['log10B']:.4f} (G-only {r['log10B_Gonly']:.4f}), neg/G = {r['neg']/r['G']:.3e}, sigma {r['sigma']}, LP sigma {s}, box {cm}")
            print("coef:", ",".join(f"{c:.6g}" for c in cf[:D + 1]))
            print("sign profile:", [x for x in fine.sign_profile(cf) if x[2] - x[1] > 0])
            Kf = fine.V[:, :D + 1] @ cf[:D + 1]; mm = fine.l10 >= z0 + Delta
            print("min K/|K0| beyond z0+Delta (fine grid):", float(np.min(Kf[mm] / np.abs(fine.V[mm, 0]))), flush=True)
