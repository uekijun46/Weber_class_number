#!/usr/bin/env python3
# Library-level comparison on random (FAKE) rows: span_n.prove (instrumented copy, the reference) against
# span_fast_n.prove_ab + choose_sets + det_np_n.nm_det (both modes), and, for small n, against an exact determinant of the
# integer regular representation (fmpz_mat, n phi x n phi).  Rows: R rows over C columns (labels 10^9 + t), entries 0,
# +-x^j or random polynomials with coefficients in [-B, B]; so step (b) pivots on some units and stops with a dense part.
#   python3 test_random_prove.py p n trials [--C c] [--R r] [--B b] [--core k] [--exact]
import sys, os, random, json, copy, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..")); sys.path.insert(0, os.path.join(HERE, "..", "ref_instr")); sys.path.insert(0, os.path.join(HERE, "..", "ref"))
import io, contextlib
from flint import fmpz_poly, fmpz_mat, fmpz
import span_n_values as REF
import span_fast_n as S, det_np_n
from verify import K
from span import ppower
args = sys.argv[1:]; opt = {}
for k in ["--C", "--R", "--B", "--core", "--seed"]:
    if k in args: i = args.index(k); opt[k] = int(args[i + 1]); del args[i:i + 2]
exact = "--exact" in args
if exact: args.remove("--exact")
p, nl, trials = int(args[0]), int(args[1]), int(args[2])
C = opt.get("--C", 8); R = opt.get("--R", 3 * C); B = opt.get("--B", 3); core = opt.get("--core", 4); seed0 = opt.get("--seed", 1)
F = K(p, nl); A = REF.ring_of(F.N); N = A.N; ph = A.phi; L = det_np_n.Layer(p, nl)
def exact_nm(M):                                       # |det| of the n ph x n ph integer matrix of multiplication (exact)
    n = M.n; ent = {(int(M.rpos[t]), int(M.cpos[t])): fmpz_poly(M.coeffs(t)) for t in range(len(M.rpos))}
    big = [[0] * (n * ph) for _ in range(n * ph)]
    xa = [A.red(fmpz_poly([0] * a + [1])) for a in range(ph)]
    for (i, j), e in ent.items():
        for a in range(ph):                             # row (i, a): x^a * e in the basis x^0..x^(ph-1)
            v = [int(c) for c in A.red(xa[a] * e).coeffs()]
            for b_, c in enumerate(v): big[i * ph + a][j * ph + b_] = c
    return abs(fmpz_mat(big).det())
bad = 0; nval = 0; ndig = []; nexact = 0
for tr in range(trials):
    rnd = random.Random(seed0 * 1000 + tr)
    rows = []
    for r in range(R):
        row = {}
        for q in rnd.sample(range(C), rnd.randint(1, min(C, 4))):
            u = rnd.random()
            if u < 0.4: e = A.mono(rnd.randrange(N), rnd.choice((1, -1)))
            else: e = A.red(fmpz_poly([rnd.randint(-B, B) for _ in range(rnd.randint(1, N))]))
            if e != A.zero: row[10 ** 9 + q] = e
        if row: rows.append(row)
    # reference
    REF._REC.clear(); REF._REC.update(values=[], blocks=[])
    out = io.StringIO(); rows1 = [{q: fmpz_poly(e.coeffs()) for q, e in r.items()} for r in rows]; ok_ref = True
    try:
        with contextlib.redirect_stdout(out): REF.prove(F, rows1, core, (1000000, 0))
    except SystemExit as e: ok_ref = str(e)
    ref = dict(REF._REC)
    # fast
    out2 = io.StringIO(); rows2 = [{q: fmpz_poly(e.coeffs()) for q, e in r.items()} for r in rows]; fast = {"values": [], "blocks": []}; ok_fast = True
    try:
        with contextlib.redirect_stdout(out2):
            T, alive, cols, npiv = S.prove_ab(F, rows2, core, (1000000, 0))
            fast.update(T=T, npiv=npiv, cols=cols, alive=sorted(alive), rows_after_b={i: {q: S.coeffs(e) for q, e in rows2[i].items()} for i in alive})
            if cols:
                cand, blocks, l0 = S.choose_sets(F, rows2, alive, cols, 6)
                fast["all_blocks"] = [list(b) for b in blocks]; fast["cand"] = list(cand); g = fmpz(0)
                for blk in blocks:
                    M = S.block_mat(F, rows2, cols, blk)
                    D1, k1 = det_np_n.nm_det(L, M, "norm"); D2, k2 = det_np_n.nm_det(L, M, "elem")
                    if D1 is None: continue
                    if D1 != D2: print("trial %d: norm/elem modes disagree" % tr); bad += 1
                    if exact and len(cols) * ph <= 600:
                        De = exact_nm(M); nexact += 1
                        if De != D1: print("trial %d: exact determinant disagrees" % tr); bad += 1
                    fast["values"].append(int(D1)); fast["blocks"].append(list(blk)); g = g.gcd(D1)
                    if g != 0 and ppower(int(g), p): break
    except SystemExit as e: ok_fast = str(e)
    # compare
    keys = ["T", "npiv", "cols", "alive", "rows_after_b", "cand", "all_blocks", "blocks", "values"]
    ref2 = json.loads(json.dumps(ref)); fast2 = json.loads(json.dumps(fast))
    diff = [k for k in keys if ref2.get(k) != fast2.get(k)]
    if (ok_ref is True) != (ok_fast is True) or diff:
        print("trial %d: MISMATCH %s ref %s fast %s" % (tr, diff, ok_ref, ok_fast)); bad += 1
    nval += len(fast["values"]); ndig += [len(str(v)) for v in fast["values"]]
print("p %d n %d: %d trials, C %d, R %d, B %d, core %d: %d values compared with span_n.py (digits %s), %d also with the exact integer determinant; %s"
      % (p, nl, trials, C, R, B, core, nval, sorted(set(ndig))[:12], nexact, "ALL EQUAL" if bad == 0 else "%d MISMATCHES" % bad))
sys.exit(1 if bad else 0)
