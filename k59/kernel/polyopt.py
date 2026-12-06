"""Polynomial psi(u) = sum_k a_k u^{2k}, u = s - 1/2: LP optimum on a coarse grid, then verification on a fine grid
(step 1/512 decade in N, finer contour quadrature).  Usage: polyopt.py FIELD [degrees...]"""
import sys, math, pickle, numpy as np
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from kern import *
from fam import *
from lp import lp_opt


def get_field(tag):
    if tag == '31': return field_kp_file(31, '/home/claude/wcn-fl/first_layers/k31_1/span_primes.txt', hR=6.17365682741e34)
    if tag == '47': return field_kp_file(47, '/home/claude/wcn-fl/relations/k47_1/span_primes2.txt', hR=9.66585379953e62)
    kind, Y = tag.split('@'); Y = float(Y)
    if kind == '5^3': return field_estimate(('p', 5, 3), Y)
    if kind.isdigit(): return field_estimate(('p', int(kind), 1), Y)
    if kind == '2^8': return field_estimate(('2', 8), Y)
    if kind == '2^7': return field_estimate(('2', 7), Y)
    raise ValueError(tag)


def poly_basis(D):
    return make_basis([], [], [], polydeg=2 * D)


if __name__ == '__main__':
    tag = sys.argv[1]; degs = [int(x) for x in sys.argv[2:]] or [0, 2, 4]
    F = get_field(tag)
    Dmax = max(degs)
    basis, names, at1 = poly_basis(Dmax)
    import os
    SL = float(os.environ.get('STEP_LP', 512)); SC = float(os.environ.get('STEP_CHECK', 2048))
    class _C: pass
    st = _C(); st.c = GM_vals(F, basis[:1])[2]
    print(F.name, 'n', F.n, 'log10 D', round(F.logD / math.log(10), 3), 'log10 hR', round(F.loghR() / math.log(10), 4),
          'Y0', F.Y0, '#gens', len(F.gl), 'c_M', round(st.c, 4), flush=True)
    st = Setup(F, basis, names, at1, lam_max=0.0, cmax=20.0, step=1 / SL, lo10=math.log10(F.Y0) - 0.01)  # LP grid
    fine = Setup(F, basis, names, at1, lam_max=0.0, cmax=20.0, step=1 / SC, lo10=math.log10(F.Y0) - 0.001)  # check grid
    # make the fine G more accurate
    Gf, GS, _ = GM_vals(F, basis, c=st.c, per=20, nw=40); fine.G = Gf * math.exp(GS - fine.Lsc)
    out = {}
    for D in degs:
        cols = list(range(D + 1))
        if D == 0:
            coef = np.zeros(len(names)); coef[0] = 1
        else:
            best = None
            for s in [0.505, 0.51, 0.52, 0.55, 0.6, 0.7]:
                for cm in [1e2, 1e4, 1e6]:
                    cf = lp_opt(st, cols, s, cmax_coef=cm)
                    if cf is None: continue
                    r = fine.evaluate(cf)
                    if r['Rlow'] > 0 and (best is None or r['Rlow'] > best[0]): best = (r['Rlow'], cf)
            if best is None:
                print(f"deg {2*D}: no LP candidate with positive lower bound"); continue
            coef = best[1]
        r = fine.evaluate(coef)
        if D == 0:
            prof0 = fine.sign_profile(coef)
        prof = [x for x in fine.sign_profile(coef)]
        lB = r['log10B']; lBG = r['log10B_Gonly']
        if D == 0: print('   log10 G =', f"{(math.log(r['G']) + r['Lsc'])/math.log(10):.4f}", ' neg/G =', f"{r['neg']/r['G']:.4e}")
        print(f"deg {2*D:2d}: [neg ignored: log10 hR/(4 G/psi1) = {lBG:.4f}]  log10 B = {lB:.4f}  (B = {10**lB:.6g})  G/psi1 = {r['G_over_psi1']:.4e}  neg/psi1 = {r['neg']/r['psi1']:.3e} (units 10^{r['Lsc']/math.log(10):.2f})  sigma {r['sigma']}", flush=True)
        print("   psi coef (u^0,u^2,...):", [float(f"{c:.6g}") for c in coef[:D + 1]])
        print("   sign profile beyond Y0 (fine grid):", [(a, b, c) for a, b, c in prof if c - b > 0.0])
        out[D] = dict(coef=coef[:D + 1], r=r, lB=lB, prof=prof)
    pickle.dump(out, open(f"{__import__('os').path.dirname(__import__('os').path.abspath(__file__))}/poly_{tag.replace('^','').replace('@','_')}.pkl", 'wb'))
