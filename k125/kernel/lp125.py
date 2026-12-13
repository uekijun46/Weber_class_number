"""Float LP (NOT rigorous) for the psi-kernel GS bound of k_{5^3}, with
 - a well-scaled polynomial basis (Chebyshev polynomials in v = (u^2 - a)/b, u = s - 1/2), large box,
 - positivity margin rows g^psi >= eps |g^1| beyond the baseline zero + Delta,
 - cutting planes: after each LP, the kernel is evaluated on a fine grid and violated points are added as rows.
Usage: python3 lp125.py Y D[,D..] [eps,..] [Delta]
"""
import sys, math, time, pickle, numpy as np
sys.path.insert(0, '/home/claude/k125/kernel')
from kern import *
from fam import Setup, SIGMAS
from scipy.optimize import linprog

A0, B0 = 0.16, 0.16          # v = (u^2 - A0)/B0 maps u in [0, 0.566] to [-1, 1]


def cheb_basis(D):
    B, names, at1 = [], [], []
    for k in range(D + 1):
        def f(u, k=k):
            v = (u * u - A0) / B0
            t0, t1 = np.ones_like(v), v
            if k == 0: return t0
            for _ in range(k - 1): t0, t1 = t1, 2 * v * t1 - t0
            return t1
        B.append(f); names.append(f"T{k}")
        at1.append(float(np.real(f(np.array([0.5 + 0j]))[0])))
    return B, names, np.array(at1)


def to_monomial(coef):
    """coefficients in u^0, u^2, u^4, ... of sum_k coef_k T_k((u^2 - A0)/B0)."""
    from numpy.polynomial import chebyshev as C, polynomial as P
    pv = C.cheb2poly(coef)                    # polynomial in v
    # v = (w - A0)/B0, w = u^2
    out = np.zeros(len(coef))
    lin = np.array([-A0 / B0, 1 / B0])
    acc = np.array([1.0])
    for k, c in enumerate(pv):
        out[:len(acc)] += c * acc
        acc = P.polymul(acc, lin)
    return out


def rows_for(st, idx, sigma, scale):
    """neg rows (value and lower envelope) for grid indices idx (into st.l10)."""
    lN = st.l10 * math.log(10); step = (st.l10[1] - st.l10[0]) * math.log(10)
    w = np.exp(st.S[idx] + 2 * sigma * (lN[idx] + step) - scale)
    A = -st.V[idx] * w[:, None]
    ii = idx[(idx > 0) & (idx < len(st.l10) - 1)]
    Si = st.S[ii]
    Km = st.V[ii - 1] * np.exp(st.S[ii - 1] - Si)[:, None]; K0 = st.V[ii]; Kp = st.V[ii + 1] * np.exp(st.S[ii + 1] - Si)[:, None]
    D2 = Kp - 2 * K0 + Km
    A2 = -(K0 - D2 / 8) * np.exp(Si + 2 * sigma * (lN[ii] + step) - scale)[:, None]
    return np.vstack([A, A2])


def solve(st, sigma, eps, z0, box, extra_idx=None, lp_mask=None):
    scale = math.log(abs(st.G[0]))
    mask = st.l10 >= st.logY0
    idx = np.nonzero(mask if lp_mask is None else (mask & lp_mask))[0]
    if extra_idx is not None: idx = np.union1d(idx, extra_idx)
    A = rows_for(st, idx, sigma, scale)
    if not np.all(np.isfinite(A)): raise RuntimeError('nonfinite')
    r = np.abs(A).max(axis=1); keep = r > 1e-40; A = A[keep]; r = np.maximum(r[keep], 1.0)
    zk = st.F.zetaK(2 * sigma); m = st.V.shape[1]
    cobj = np.concatenate([-st.G / math.exp(scale), [zk]])
    Aub = np.hstack([A / r[:, None], -(1 / r)[:, None]]); bub = np.zeros(len(A))
    mm = idx[st.l10[idx] >= z0]
    if eps > 0 and len(mm):
        Vm = st.V[mm]; V0 = st.K1[mm]
        nr = np.abs(Vm).max(axis=1) + np.abs(V0)
        Am = np.hstack([-Vm / nr[:, None], np.zeros((len(mm), 1))]); bm = -eps * np.abs(V0) / nr
        Aub = np.vstack([Aub, Am]); bub = np.concatenate([bub, bm])
    Aeq = np.concatenate([st.at1, [0.0]])[None, :]
    res = linprog(cobj, A_ub=Aub, b_ub=bub, A_eq=Aeq, b_eq=[1.0], bounds=[(-box, box)] * m + [(0, None)], method='highs')
    if res.status != 0: return None
    return res.x[:m]


def check(st, coef, z0, eps):
    """indices where the margin/positivity is violated on the (fine) grid."""
    K = st.V @ coef
    mask = (st.l10 >= z0)
    bad = np.nonzero(mask & (K < eps * np.abs(st.K1) * 0.999))[0]
    return bad


if __name__ == '__main__':
    Y = float(sys.argv[1]); Ds = [int(x) for x in sys.argv[2].split(',')]
    epss = [float(x) for x in sys.argv[3].split(',')] if len(sys.argv) > 3 else [0.0, 0.01, 0.05]
    Delta = float(sys.argv[4]) if len(sys.argv) > 4 else 0.05
    F = field_estimate(('p', 5, 3), Y)
    Dm = max(Ds)
    basis, names, at1 = cheb_basis(Dm)
    t0 = time.time()
    # one fine grid; LP uses every SUB-th point plus cutting planes
    FINE = int(__import__('os').environ.get('FINE', 2048)); SUB = int(__import__('os').environ.get('SUB', 8))
    st = Setup(F, basis + [lambda u: np.ones_like(u)], names + ['one'], np.concatenate([at1, [1.0]]), lam_max=0.0, cmax=20.0,
               step=1 / FINE, lo10=math.log10(F.Y0) - 1 / FINE)
    st.K1 = st.V[:, -1].copy(); st.V = st.V[:, :-1]; st.G = st.G[:-1]; st.at1 = at1; st.names = names
    print(F.name, 'grid', len(st.l10), 'setup %.0fs' % (time.time() - t0), 'log10 hR %.4f' % (F.loghR() / math.log(10)), flush=True)
    K0 = st.K1; idx = np.nonzero((st.l10 >= st.logY0) & (K0 > 0))[0]; zb = st.l10[idx[0]]
    print('baseline zero at 10^%.3f' % zb, flush=True)
    sub = np.zeros(len(st.l10), bool); sub[::SUB] = True
    res = {}
    for D in Ds:
        cols = list(range(D + 1))
        for eps in epss:
            best = None
            for s in [float(x) for x in __import__('os').environ.get('SIGS','0.501,0.51,0.52').split(',')]:
                for box in [float(x) for x in __import__('os').environ.get('BOXES','1e4,1e7').split(',')]:
                    stD = st
                    # restrict columns
                    class V: pass
                    sv = V(); sv.__dict__.update(st.__dict__); sv.V = st.V[:, cols]; sv.G = st.G[cols]; sv.at1 = st.at1[cols]; sv.names = names[:D + 1]
                    extra = np.array([], dtype=int); cf = None
                    for it in range(12):
                        cf = solve(sv, s, eps, zb + Delta, box, extra_idx=extra, lp_mask=sub)
                        if cf is None: break
                        bad = check(sv, cf, zb + Delta, eps)
                        if len(bad) == 0: break
                        extra = np.union1d(extra, np.unique(np.concatenate([bad, np.clip(bad - 1, 0, None), np.clip(bad + 1, None, len(st.l10) - 1)])))
                    if cf is None: print(f'   [D {D} eps {eps} s {s} box {box:g}: infeasible/failed]', flush=True); continue
                    full = np.zeros(Dm + 1); full[cols] = cf
                    r = st.evaluate(full)
                    print(f'   [D {D} eps {eps} s {s} box {box:g}: it {it} extra {len(extra)} log10B {r["log10B"]:.4f} t {time.time()-t0:.0f}s]', flush=True)
                    if r['Rlow'] > 0 and (best is None or r['log10B'] < best[0]['log10B']): best = (r, cf, s, box, it, len(extra))
            if best is None:
                print(f"deg {2*D} eps {eps}: no candidate", flush=True); continue
            r, cf, s, box, it, ne = best
            mono = to_monomial(cf)
            print(f"deg {2*D} eps {eps} Delta {Delta}: log10 B = {r['log10B']:.4f} (G-only {r['log10B_Gonly']:.4f}) G/psi1 = {r['G_over_psi1']:.3f} neg/G = {r['neg']/r['G']:.2e} sigma {r['sigma']} [LP s {s} box {box:g} iters {it} extra {ne}]", flush=True)
            print('   monomial coef (u^0,u^2,..):', ', '.join(f"{c:.10g}" for c in mono))
            full = np.zeros(Dm + 1); full[cols] = cf
            prof = st.sign_profile(full)
            print('   sign profile:', [x for x in prof][:10], flush=True)
            res[(D, eps)] = dict(r=r, cheb=cf, mono=mono, prof=prof)
    pickle.dump(res, open(f'/home/claude/k125/kernel/lp125_{Y:g}.pkl', 'wb'))
