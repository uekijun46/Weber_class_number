"""Task 2a: search for a counterexample to Theorem S.  usage: test_a_scan.py p lmin lmax Fmax [nmin_offset]
For each odd prime ell != p in [lmin,lmax) and n from 2s-1+off while ell*p^(n+1) <= Fmax:
   zS = #chi (order p^n) with S(chi)=0 ; zP = deg gcd(Psi, Phi_M).  Counterexample to Thm S: zS>0 and zP==0."""
import sys, time
from sympy import primerange
from aud_common import *
p, lmin, lmax, Fmax = (int(x) for x in sys.argv[1:5])
off = int(sys.argv[5]) if len(sys.argv) > 5 else 0
t0 = time.time(); ncase = 0; nz = 0; bad = 0; ns2 = 0; mism = 0
for ell in primerange(max(3, lmin), lmax):
    if ell == p: continue
    s, f = params(p, ell)
    n = max(1, 2 * s - 1 + off)
    while ell * p ** (n + 1) <= Fmax:
        zS = count_S_zeros(p, ell, n); zP = count_Psi_zeros(p, ell, n, s)
        ncase += 1; ns2 += (s >= 2)
        oS = zS / (f * p ** (n - s)); oP = zP / (f * p ** (n + 1 - s))
        flag = ""
        if zS > 0 and zP == 0:
            bad += 1; flag = "COUNTEREXAMPLE"
        if zS or zP:
            nz += 1
            print(f"p={p} ell={ell} s={s} f={f} n={n} (n>=2s: {n>=2*s}): S-zeros {zS} (orbits {oS}), Psi-zero degree {zP} (orbits {oP}) {flag}", flush=True)
        if s == 1 and oS != oP:
            mism += 1; print("   s=1 orbit count mismatch", p, ell, n, flush=True)
        n += 1
print(f"p={p} ell in [{lmin},{lmax}) Fmax={Fmax}: cases {ncase} (s>=2: {ns2}), cases with a zero {nz}, counterexamples {bad}, s=1 mismatches {mism}; {time.time()-t0:.0f}s")
