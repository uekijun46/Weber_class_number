"""Task 2a, s >= 2 only: primes ell < lmax with s >= 2, n from 2s while ell*p^(n+1) <= Fmax."""
import sys, time
from sympy import primerange
from aud_common import *
p, lmax, Fmax = (int(x) for x in sys.argv[1:4]); t0 = time.time(); nc = 0; bad = 0; zz = []; per_s = {}
for ell in primerange(3, lmax):
    if ell == p: continue
    s, f = params(p, ell)
    if s < 2: continue
    n = 2 * s
    while ell * p ** (n + 1) <= Fmax:
        zS = count_S_zeros(p, ell, n); zP = count_Psi_zeros(p, ell, n, s); nc += 1; per_s[s] = per_s.get(s, 0) + 1
        if zS or zP: zz.append((ell, s, n, zS, zP))
        if zS and not zP: bad += 1
        n += 1
print(f"p={p} s>=2, ell<{lmax}, F<={Fmax}, n>=2s: cases {nc} by s {sorted(per_s.items())}; cases with a zero {zz}; counterexamples {bad}; {time.time()-t0:.0f}s")
