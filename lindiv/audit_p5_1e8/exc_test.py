#!/usr/bin/env python3
"""The exceptional entries n:R' of a certificate file: the gcd condition of Lemma U for the layer n with the main prime R
and with R' (auditor's implementation, literal form).  The generator switches to R' when its own (stronger) test fails
for R, so the gcd condition may or may not hold with R.   usage: exc_test.py FILE..."""
import sys
from gmpy2 import powmod
import mylib as L
tot = 0; mainfail = 0; excok = 0
for fn in sys.argv[1:]:
    for ln in open(fn):
        t = ln.split(); k = t.index("|")
        if k == 6:
            continue
        ell, s, f, nold, nc = (int(x) for x in t[:5]); R = int(t[5])
        for w in t[6:k]:
            n, R2 = (int(x) for x in w.split(":"))
            res = []
            for Rr in (R, R2):
                z = L.zeta_base(Rr, nc)
                ww = L.unit_values(Rr, ell, s, n, powmod(z, 5 ** (nc - n - 1), Rr))
                dl = L.Dlog(Rr, ell, len(ww))
                lit = L.unit_test_literal(Rr, ell, s, n, ww, dl)
                comp = L.unit_test_components(Rr, ell, s, f, n, ww) if s <= 3 else None
                res.append((lit, comp))
            tot += 1; mainfail += (not res[0][0]); excok += res[1][0]
            print(f"ell={ell} s={s} f={f} nc={nc} layer {n}: main R: literal {res[0][0]}, components {res[0][1]};  R': literal {res[1][0]}, components {res[1][1]}")
print(f"exceptional entries {tot}: gcd condition fails with the main R for {mainfail}, holds with R' for {excok}")
