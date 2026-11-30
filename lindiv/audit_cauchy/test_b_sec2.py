"""Task 2b: Psi(T) == T * Q(T^(p^s)) in F_ell[T]/(T^M - 1), both sides from the definitions (sections 0 and 2)."""
import sys, time
import numpy as np
from aud_common import *
cases = [(5,3,2),(5,3,3),(5,3,5),(5,11,2),(5,11,4),(5,13,2),(5,13,3),(5,19,3),(5,31,2),(5,7,4),(5,7,5),(5,7,6),(5,43,4),(5,43,5),
         (5,101,4),(5,101,5),(5,149,4),(5,193,4),(5,251,6),(5,251,7),(5,1249,4),(5,1249,6),(5,4001,2),(5,2,2),
         (7,3,2),(7,3,3),(7,5,2),(7,5,4),(7,13,2),(7,29,2),(7,29,3),(7,43,2),(7,97,4),(7,97,5),(7,31,4),(7,197,4),(7,67,4),(7,79,5),
         (7,19,6),(7,19,7),(7,1019,2),(7,2003,3),
         (3,7,2),(3,19,4),(3,109,6),(11,23,2),(11,3,4),(13,53,2)]
t0 = time.time(); ok = 0; bad = []
for p, ell, n in cases:
    if ell == 2: continue
    s, f = params(p, ell)
    if n < 2 * s - 1:
        print("skip", p, ell, n, s); continue
    M = p ** (n + 1); ps = p ** s; N = n + 1 - s
    for kk in ([1] if p == 3 else [1, p - 2]):          # two choices of w (w and w^-1)
        E = E_reps(p, n, kk)
        psi = psi_coeffs(p, ell, n, s, E)
        q = Q_coeffs(p, ell, n, s, E)
        rhs = np.zeros(M, dtype=np.int64)
        for e, c in enumerate(q):
            rhs[(1 + ps * e) % M] = (rhs[(1 + ps * e) % M] + c) % ell
        good = bool((psi == rhs).all()) and psi.any()
        ok += good
        if not good: bad.append((p, ell, n, kk))
        print(f"p={p} ell={ell} s={s} f={f} n={n} M={M} w^{kk}: kinds {len(kinds(p,ell,n,s,E))} nonzero coeffs {int((psi!=0).sum())} {'OK' if good else 'MISMATCH'}")
print(f"sec.2 identity: {ok} OK, mismatches {bad}; {time.time()-t0:.0f}s")
