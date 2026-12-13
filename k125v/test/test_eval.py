#!/usr/bin/env python3
# det_np_n.eval_entries / residues against pure Python (exact big integers), on all three paths:
# small (|c| < 2^SB), big with int64 coefficients (2^SB <= |c| < 2^62), big with Python coefficients (|c| >= 2^62).
# Also the extreme cases: all coefficients 2^SB - 1, -(2^SB - 1), 2^SB, 2^62 - 1, -(2^62 - 1), 2^200, and l - 1 after
# reduction (coefficients -1).   python3 test_eval.py [p n]
import sys, os, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import numpy as np
from flint import nmod_mat
import det_np_n as D
p, nl = (int(sys.argv[1]), int(sys.argv[2])) if len(sys.argv) > 2 else (5, 3)
L = D.Layer(p, nl); ph = L.ph; rnd = random.Random(7); bad = 0; nchk = 0
print("p %d n %d: phi %d, small-path bound SB = %d bits" % (p, nl, ph, L.SB))
def py_eval(co, l, w, k): return sum(c * pow(w, k * a, l) for a, c in enumerate(co)) % l
cases = {"small random": lambda: rnd.randint(-2 ** (L.SB - 1), 2 ** (L.SB - 1)), "small max": lambda: 2 ** L.SB - 1,
         "small min": lambda: -(2 ** L.SB - 1), "2^SB": lambda: 2 ** L.SB, "int64 random": lambda: rnd.randint(-2 ** 61, 2 ** 61),
         "2^62-1": lambda: 2 ** 62 - 1, "-(2^62-1)": lambda: -(2 ** 62 - 1), "-1": lambda: -1, "2^200 random": lambda: rnd.randint(-2 ** 200, 2 ** 200)}
for name, gen in cases.items():
    n = 3; ent = [[gen() for a in range(ph)] for t in range(n * n)]
    rp = [t // n for t in range(n * n)]; cp = [t % n for t in range(n * n)]
    mx = max(abs(v) for c in ent for v in c)
    M = D.Mat(n, ph, rp, cp, co64=np.array(ent, dtype=np.int64)) if mx < 2 ** 62 else D.Mat(n, ph, rp, cp, cobig=ent)
    path = "small" if (M.co64 is not None and M.maxabs < 2 ** L.SB) else ("big int64" if M.co64 is not None else "big Python")
    for kidx in (0, 1, 7):
        l, w = L.aux(kidx)
        ks = list(range(ph)); ev = D.eval_entries(L, M, l, w, ks)
        ref = np.array([[py_eval(ent[t], l, w, L.us[k]) for k in ks] for t in range(n * n)], dtype=np.int64)
        ok = bool((ev == ref).all()); bad += not ok; nchk += ev.size
        vals = D.residues(L, M, l, w)
        for k in (0, ph // 2, ph - 1):
            m = nmod_mat(n, n, [py_eval(ent[t], l, w, L.us[k]) for t in range(n * n)], l)
            ok2 = int(m.det()) == vals[k]; bad += not ok2
        if not ok: print("  MISMATCH", name, kidx)
    print("  %-14s path %-10s: evaluations and determinants equal to pure Python" % (name, path) if bad == 0 else "  FAILURES so far %d" % bad)
print("TEST EVAL %s (%d evaluations compared)" % ("PASSED" if bad == 0 else "FAILED", nchk))
sys.exit(1 if bad else 0)
