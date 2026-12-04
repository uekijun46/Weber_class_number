"""Audit (p = 11): (1) Lemma L11 construction + Lemma D hypotheses for many random ell at n = n_1;
(2) the definition-level difference for ell = 2663 (s = 3) at n_1, n_1 + 1.   usage: l11_more.py random|def2663"""
import sys, random
from l11 import sf, n1, construct, check_lemmaD, rhs_lemmaD, St_def, phi_poly
from flint import nmod_poly
from cert11 import sieve

if sys.argv[1] == "random":
    rng = random.Random(99)
    pr = [int(q) for q in sieve(10 ** 6) if q > 2 and q != 11]
    by = {}
    for q in pr:
        by.setdefault(sf(q)[0], []).append(q)
    ells = rng.sample(by[1], 200) + rng.sample(by[2], 60) + rng.sample(by[3], 30) + by[4][:10] + by[5]
    bad = 0; worst = 0
    for ell in ells:
        s, f = sf(ell)
        for n in (n1(ell, s),):
            s, a1, a2, rep = construct(ell, n)
            repD, _ = check_lemmaD(ell, n, s, a1, a2)
            ok = all(v for k, v in rep.items() if isinstance(v, bool)) and all(v for k, v in repD.items() if isinstance(v, bool))
            ok &= rep['D_sup/kappa'] <= 1 and rep['base_sup/kappa'] <= 1
            worst = max(worst, rep['D_sup/kappa'], rep['base_sup/kappa'])
            if not ok:
                bad += 1; print("FAIL", ell, n, rep, repD)
    print(f"random ells: {len(ells)} (s counts {[sum(1 for l in ells if sf(l)[0]==k) for k in range(1,6)]}), failures {bad}, worst sup/kappa {worst:.3f}")
else:
    ell = 2663; s, f = sf(ell); top = n1(ell, s)
    for n in (top, top + 1):
        s, a1, a2, rep = construct(ell, n)
        repD, (E1, y1, h1, e1) = check_lemmaD(ell, n, s, a1, a2)
        S1 = St_def(ell, n, s, a1); S2 = St_def(ell, n, s, a2)
        dd = [(x - y) % ell for x, y in zip(S1, S2)]
        g = nmod_poly(S1, ell).gcd(nmod_poly(S2, ell)).gcd(phi_poly(s, ell))
        print(ell, n, "diff from definition = RHS:", dd == rhs_lemmaD(ell, s, n, E1, y1, e1), "gcd(S1,S2,Phi)=1:", g.degree() == 0, flush=True)
