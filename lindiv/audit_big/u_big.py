#!/usr/bin/env python3
"""Audit (p = 7): the unit condition (gcd condition of Lemma U) for lines with s >= 5 of the certificates.
d_j: c_units7.d_fast (earlier audit: own product formula, own baby-step giant-step) with the zeta of the certificate.
Decision: r <= 5: FLINT gcd;  r >= 5: e_eval (this audit: values at the roots).  For r = 5 both, compared.
usage: u_big.py FILE smin smax i m [nres nmod]      lines with smin <= s <= smax and index i mod m among them;
                                                     with nres nmod only the layers n = nres mod nmod
"""
import sys, time
sys.path.insert(0, "../audit_cert_p7")
from gmpy2 import mpz, powmod
from flint import nmod_poly
import c_units7 as U
import e_eval

P = 7
fn = sys.argv[1]; smin, smax, i0, mod = (int(x) for x in sys.argv[2:6])
nres, nmod = (int(sys.argv[6]), int(sys.argv[7])) if len(sys.argv) > 7 else (0, 1)
t0 = time.time()
nl = nlay = 0; fails = []; mism = 0; by_s = {}; lay_s = {}; nev = 0; nflint = 0; nexc = 0; k = 0
for ln in open(fn):
    ell, s, f, nold, nc, R, exc = U.parse(ln)
    if not smin <= s <= smax:
        continue
    k += 1
    if (k - 1) % mod != i0:
        continue
    nl += 1; by_s[s] = by_s.get(s, 0) + 1
    G = e_eval.field(P, ell)
    if (G.s, G.f) != (s, f):
        fails.append((ell, "s, f")); continue
    for Rr in sorted({R} | set(exc.values())):
        ns = [n for n in range(1, nc) if exc.get(n, R) == Rr and n % nmod == nres]
        if (Rr - 1) % (2 * ell * P ** nc):
            fails.append((ell, "congruence", Rr)); continue
        if not ns:
            continue
        Rm = mpz(Rr)
        z = U.zeta_rule(Rm, nc)
        dl = U.DL(Rm, ell, sum(P ** min(n, s) for n in ns))
        for n in ns:
            nlay += 1; nexc += (n in exc); lay_s[s] = lay_s.get(s, 0) + 1
            zeta = powmod(z, P ** (nc - n - 1), Rm)
            if powmod(zeta, P ** (n + 1), Rm) != 1 or powmod(zeta, P ** n, Rm) == 1:
                fails.append((ell, n, "order of zeta")); continue
            r = min(n, s)
            t1 = time.time()
            d = U.d_fast(Rm, ell, n, r, zeta, dl)
            t2 = time.time()
            verdicts = []
            if r <= 5:
                Dp = nmod_poly(d, ell)
                verdicts.append((not Dp.is_zero()) and Dp.gcd(U.phi_poly(ell, r)).degree() == 0); nflint += 1
            if r >= 5:
                ok, nz, cnt = G.verdict(d, r)
                verdicts.append(ok); nev += 1
            if len(set(verdicts)) != 1:
                mism += 1
            if not all(verdicts):
                fails.append((ell, n, Rr, verdicts))
            if s >= 7:
                print(f"  ell={ell} n={n} r={r} verdicts={verdicts} d_j {t2-t1:.0f} s, decision {time.time()-t2:.0f} s, total {time.time()-t0:.0f} s", file=sys.stderr, flush=True)
    if nl % 10 == 0:
        print(f"  ... {nl} lines, {nlay} layers, {time.time()-t0:.0f} s", file=sys.stderr, flush=True)
print(f"file {fn} s in [{smin},{smax}] part {i0}/{mod} layers {nres} mod {nmod}: lines {nl}, layers {nlay} (exceptional n:R' {nexc}), FAILED {len(fails)}, "
      f"disagreements between FLINT gcd and values at the roots {mism}, decided by FLINT gcd {nflint}, by values at the roots {nev}, "
      f"lines by s {sorted(by_s.items())}, layers by s {sorted(lay_s.items())}, time {time.time()-t0:.0f} s")
if fails:
    print("first failures:", fails[:10])
