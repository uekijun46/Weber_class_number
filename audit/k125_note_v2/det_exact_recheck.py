#!/usr/bin/env python3
"""Auditor's check of the floating point step of Remark 3.9/3.10 (second draft of paper/k125.tex): for some STORED
indices of the residue files R0.txt / R1.txt (branch k125-data), recompute the 100 values det C(w^u) mod l (u = 1..124
prime to 5, ascending) from the matrix file in exact integer arithmetic (numpy int64 integer products, no floating
point numbers; FLINT nmod_mat for the determinants) and compare them with the stored values, which det_np_n.py computed
with float64 products.  The first audit compared the reconstructed polynomial with values at 2 NEW primes; this script
compares the stored values themselves.  Own reading of the npz (keys of span_fast_n.write_dump).
No assert: failed checks are counted and the count is printed at the end.

  python3 det_exact_recheck.py DUMP R0.txt R1.txt [k ...]     (k: indices to check in each file; default 0 20 40)
"""
import sys, hashlib, json
import numpy as np
from flint import nmod_mat

ng = 0
def check(ok, msg):
    global ng
    print(("OK  " if ok else "NG  ") + msg, flush=True)
    if not ok: ng += 1

dfn, r0, r1 = sys.argv[1:4]; ks = [int(v) for v in sys.argv[4:]] or [0, 20, 40]
sha = hashlib.sha256(open(dfn, "rb").read()).hexdigest()
check(sha == "fe0628b599e0e739e6dee02ef27b1c43a526da07038683b77ee24525bc3bc977", "dump sha256 %s..." % sha[:16])
z = np.load(dfn, allow_pickle=False); meta = json.loads(str(z["meta"]))
check(int(meta["p"]) == 5 and int(meta["n"]) == 3 and "coef" in z.files, "dump of k_{5^3} with int64 coefficients")
cols = z["cols"]; n = len(cols); rowid = z["rowid"].tolist(); rptr = z["rptr"]; ecol = z["ecol"]; coef = z["coef"]; blocks = z["blocks"].tolist()
pos = {int(i): t for t, i in enumerate(rowid)}
N, ph = 125, 100
us = [u for u in range(1, N) if u % 5]
check(len(us) == ph and coef.shape[1] == ph, "phi = 100")
print("    max |coefficient| over all 5 sets of the dump: %d (meta max_coef_bits %s)" % (int(np.abs(coef).max()), meta.get("max_coef_bits")))

def matrix(b):
    rp, cp, co = [], [], []
    for r, i in enumerate(blocks[b]):
        t = pos[int(i)]
        for e in range(int(rptr[t]), int(rptr[t + 1])):
            rp.append(r); cp.append(int(ecol[e])); co.append(coef[e])
    return np.array(rp), np.array(cp), np.array(co, dtype=np.int64)

def read(fn):
    out = {}
    for line in open(fn):
        if line.startswith("#"): head = line.split(); continue
        p = line.split(); out[int(p[0])] = (int(p[1]), int(p[2]), [int(v) for v in p[3:]])
    return head, out

for b, fn in ((0, r0), (1, r1)):
    head, res = read(fn)
    check(head[3] == sha[:16] and int(head[5]) == b, "%s: header of dump %s, set %s" % (fn.split("/")[-1], head[3], head[5]))
    rp, cp, co = matrix(b)
    mx = int(np.abs(co).max())
    check(mx < 8, "set %d: max |coefficient| = %d (3 bits, as in the Actions log; small path of det_np_n.py)" % (b, mx))
    check(len(rp) == {0: 26647, 1: 47865}[b], "set %d: %d nonzero entries (Actions log: %s)" % (b, len(rp), {0: 26647, 1: 47865}[b]))
    for k in ks:
        if k not in res: continue
        l, w, vals = res[k]
        check(l % N == 1 and pow(w, N, l) == 1 and pow(w, N // 5, l) != 1 and l < 2 ** 47, "set %d index %d: l = %d, w of order 125" % (b, k, l))
        wp = [1] * N
        for t in range(1, N): wp[t] = wp[t - 1] * w % l
        Wm = np.array([[wp[(u * a) % N] for u in us] for a in range(ph)], dtype=np.int64)   # (ph, 100), entries < 2^47
        # |c| <= 7 < 2^3, so every partial sum of a row of co @ Wm is below 100 * 2^3 * 2^47 < 2^57: exact in int64
        ok_range = 100 * 8 * 2 ** 47 < 2 ** 63
        ev = np.mod(co @ Wm, l)                          # (nnz, 100), integer matrix product (no BLAS)
        mine = []
        for j in range(ph):
            D = np.zeros((n, n), dtype=np.int64); D[rp, cp] = ev[:, j]
            mine.append(int(nmod_mat(D.tolist(), l).det()))
        check(ok_range and mine == vals, "set %d index %d: the 100 stored values agree with the exact recomputation" % (b, k))
print("\nNG count: %d" % ng)
