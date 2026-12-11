#!/usr/bin/env python3
"""More instances of Lemma 3.3 of paper/lindiv.tex (larger n): exhaustive search for pairs (alpha, alpha') with the
hypotheses, difference from the definition of c_j.  Uses lemma33 from check_formula.py (importing it reruns its checks;
that output is discarded here)."""
import io, contextlib
buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    import check_formula as cf
from common import sf
tw = 0; tf = 0
for p, l, n in [(5,7,5),(5,7,6),(5,11,4),(5,11,5),(5,19,5),(7,5,5),(7,13,4),(7,13,5),(7,29,5),(11,5,4),(11,5,5),(11,23,5),(13,3,4),(13,3,5),(13,5,4)]:
    s, f = sf(p, l)
    fo, wr = cf.lemma33(p, l, n, limit=25); tw += wr; tf += fo
    print(f"Lemma 3.3: p={p} l={l} n={n} (s,f)=({s},{f}): pairs {fo}, wrong differences {wr}", flush=True)
print("pairs:", tf, "total wrong:", tw)
