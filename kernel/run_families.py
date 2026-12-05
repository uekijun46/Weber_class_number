import sys, math, time, pickle, numpy as np
sys.path.insert(0, '/home/claude/kernel')
from kern import *
from fam import *
p = int(sys.argv[1])
fn = {31: '/home/claude/wcn-fl/first_layers/k31_1/span_primes.txt', 47: '/home/claude/wcn-fl/relations/k47_1/span_primes2.txt'}[p]
hR = {31: 6.17365682741e34, 47: 9.66585379953e62}[p]
F = field_kp_file(p, fn, hR=hR)
lc = list(np.round(np.arange(0.25, 6.01, 0.25), 3))
lch = [0.25, 0.5, 1, 2, 3, 4]
ls = list(np.round(np.arange(0.5, 8.01, 0.5), 3))
basis, names, at1 = make_basis(lc, lch, ls, polydeg=8)
st = Setup(F, basis, names, at1, lam_max=8.0)
print(F.name, 'setup time', round(st.time, 1), 'c_M', st.c, 'grid', len(st.l10))
pickle.dump(dict(names=names, at1=at1, G=st.G, V=st.V, S=st.S, l10=st.l10, zk=st.zk, Y0=F.Y0, hR=F.hR()), open(f'/home/claude/kernel/basis_k{p}.pkl', 'wb'))
def e(name):
    c = np.zeros(len(names)); c[names.index(name)] = 1; return c
r = st.evaluate(e('u^0')); print('baseline psi=1:', r, st.sign_profile(e('u^0')))
for fam in ['cos', 'cosh', 'sinc2_']:
    print('family', fam)
    for nm in names:
        if nm.startswith(fam) and not (fam == 'cos' and nm.startswith('cosh')):
            r = st.evaluate(e(nm))
            print(f"  {nm:10s} psi1={r['psi1']:.4f} G/psi1={r['G_over_psi1']:.4e} neg/psi1={r['neg']/r['psi1']:.3e} sig={r['sigma']} B={r['B']:.6g}  signs={st.sign_profile(e(nm))[:6]}")
