"""LP over psi in a finite basis: maximize G_M^psi - zeta_K(2 sigma) * t  s.t. psi(1) = 1,
(-K_psi(N)) N^{2 sigma} <= t on the grid N >= Y0.  Then re-evaluate with fam.Setup.evaluate."""
import sys, math, pickle, numpy as np
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from kern import *
from fam import *
from scipy.optimize import linprog


def lp_opt(st, cols, sigma, cmax_coef=1e4, Ymin=None, curv=True):
    l10 = st.l10; mask = l10 >= (st.logY0 if Ymin is None else Ymin)
    lN = l10[mask] * math.log(10)
    V = st.V[mask][:, cols]; S = st.S[mask]
    scale = math.log(abs(st.G[0]))
    # K_i (scaled by N_{i+1}^{2 sigma} / e^scale) as rows linear in coef
    w = np.exp(S + 2 * sigma * (lN + (l10[1] - l10[0]) * math.log(10)) - scale)
    A = -V * w[:, None]
    if curv:  # lower envelope between grid points: K_i - (K_{i+1} - 2K_i + K_{i-1})/8 >= -t (same weight)
        Si = S[1:-1]
        Km = V[:-2] * np.exp(S[:-2] - Si)[:, None]; K0 = V[1:-1]; Kp = V[2:] * np.exp(S[2:] - Si)[:, None]
        D2 = Kp - 2 * K0 + Km
        A2 = -(K0 - D2 / 8) * np.exp(Si + 2 * sigma * (lN[1:-1] + (l10[1] - l10[0]) * math.log(10)) - scale)[:, None]
        A = np.vstack([A, A2])
    if not np.all(np.isfinite(A)): raise RuntimeError('non-finite LP row')
    r = np.abs(A).max(axis=1)
    keep = r > 1e-40  # rows with all entries < 1e-40: violation <= 1e-34 (box <= 1e6), negligible vs G = 1
    A = A[keep]; r = np.maximum(r[keep], 1.0)
    zk = math.exp(st.lzk[sigma]) if sigma in st.lzk else st.F.zetaK(2 * sigma)
    m = len(cols)
    # variables x = (coef, t);  min -(G.coef)/e^scale + zk t
    cobj = np.concatenate([-st.G[cols] / math.exp(scale), [zk]])
    Aub = np.hstack([A / r[:, None], -(1 / r)[:, None]]); bub = np.zeros(len(A))
    Aeq = np.concatenate([st.at1[cols], [0.0]])[None, :]; beq = [1.0]
    bounds = [(-cmax_coef, cmax_coef)] * m + [(0, None)]
    r = linprog(cobj, A_ub=Aub, b_ub=bub, A_eq=Aeq, b_eq=beq, bounds=bounds, method='highs')
    if r.status != 0: return None
    coef = np.zeros(len(st.names)); coef[cols] = r.x[:m]
    return coef


if __name__ == '__main__':
    p = int(sys.argv[1])
    fn = {31: '/home/claude/wcn-fl/first_layers/k31_1/span_primes.txt', 47: '/home/claude/wcn-fl/relations/k47_1/span_primes2.txt'}[p]
    hR = {31: 6.17365682741e34, 47: 9.66585379953e62}[p]
    F = field_kp_file(p, fn, hR=hR)
    lc = [0.25, 0.5, 0.75, 1, 1.25, 1.5, 2, 2.5, 3, 3.5, 4]
    lch = [0.25, 0.5, 1, 1.5, 2, 3, 4]
    ls = [0.5, 1, 1.5, 2, 2.5, 3, 3.5, 4]
    basis, names, at1 = make_basis(lc, lch, ls, polydeg=8)
    st = Setup(F, basis, names, at1, lam_max=4.0, cmax=20.0)
    print(F.name, 'grid', len(st.l10), 'Y0', F.Y0, 'nan rows', int(np.sum(~np.all(np.isfinite(st.V), axis=1))))
    base = np.zeros(len(names)); base[0] = 1
    rb = st.evaluate(base); print('baseline', {k: (f"{v:.5g}" if isinstance(v, float) else v) for k, v in rb.items()})
    fams = {
        'poly(u^2,u^4)': [0, 1, 2],
        'poly(..u^8)': [0, 1, 2, 3, 4],
        'cos': [i for i, nm in enumerate(names) if nm.startswith('cos') and not nm.startswith('cosh')] + [0],
        'sinc2': [i for i, nm in enumerate(names) if nm.startswith('sinc2')] + [0],
        'cosh': [i for i, nm in enumerate(names) if nm.startswith('cosh')] + [0],
        'all': list(range(len(names))),
    }
    results = {}
    for fname, cols in fams.items():
        best = None
        for s in [0.52, 0.55, 0.6, 0.7, 0.8]:
            for cm in [10, 100, 1e4]:
                coef = lp_opt(st, cols, s, cmax_coef=cm)
                if coef is None: continue
                r = st.evaluate(coef)
                if best is None or (r['B'] > 0 and r['B'] < best[0]['B']): best = (r, coef, s, cm)
        r, coef, s, cm = best
        results[fname] = (r, coef)
        nz = {names[i]: round(coef[i], 5) for i in np.nonzero(np.abs(coef) > 1e-9)[0]}
        print(f"{fname:14s} B={r['B']:.6g} (baseline {rb['B']:.6g}, ratio {r['B']/rb['B']:.4f})  G/psi1={r['G_over_psi1']:.4e} neg/psi1={r['neg']/r['psi1']:.3e} sig={r['sigma']} [LP sig {s}, box {cm}]")
        print('     coef', nz)
        prof = st.sign_profile(coef)
        print('     sign profile (log10 N):', [x for x in prof if x[2] - x[1] > 0.01][:12])
    pickle.dump(dict(names=names, results=results, base=rb), open(f'/home/claude/k59/kernel/lp_k{p}.pkl', 'wb'))
