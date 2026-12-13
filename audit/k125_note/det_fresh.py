#!/usr/bin/env python3
"""Audit of paper/k125.tex (task B): ties the residue files R0.txt, R1.txt to the matrices of the dump d_b.npz, with code
independent of det_np_n.py (FLINT nmod_mat for the determinants, own evaluation of the entries).

The dump is rebuilt beforehand by the audited verifier (it is not in the repository):
  python3 -O k125v/span_fast_n.py cert_all_b.txt --rows 4,400 --rows-protect 2 --stop-density 0.5 --primes T.txt --dump d_b.npz
and must have the SHA-256 fe0628b5... of the note.  Then, for the sets 0 and 1:
  (1) the coefficients of det C are reconstructed from the residue file (Lagrange interpolation and CRT, as det_check.py);
  (2) for two fresh primes l = 1 mod 125 below 2^31 (not in the residue files), det C(w^k) mod l is computed from the matrix
      for all 100 units k and compared with the reconstructed polynomial evaluated at w^k;
  (3) U = prod_i sum_j L1(c_ij)^2 is computed from the matrix, and the product of the primes used in the CRT is compared with
      2 * 2 sqrt(U) (Lemma 3.7(2) and Remark 3.9), and the reconstructed coefficients with 2 sqrt(U).
Run: python3 det_fresh.py d_b.npz R0.txt R1.txt
"""
import sys, json, hashlib, math
if hasattr(sys, "set_int_max_str_digits"): sys.set_int_max_str_digits(0)
import numpy as np
from flint import fmpz, nmod_poly, nmod_mat
NG = 0
def check(cond, msg):
    global NG
    print(("OK  " if cond else "NG  ") + msg, flush=True)
    if not cond: NG += 1
U = [k for k in range(1, 125) if k % 5]

dfn, rfiles = sys.argv[1], sys.argv[2:4]
sha = hashlib.sha256(open(dfn, "rb").read()).hexdigest()
check(sha == "fe0628b599e0e739e6dee02ef27b1c43a526da07038683b77ee24525bc3bc977", "dump SHA-256 = fe0628b5... (the value in Section 7)")
z = np.load(dfn, allow_pickle=False)
meta = json.loads(str(z["meta"]))
cols = z["cols"]; rowid = z["rowid"].tolist(); rptr = z["rptr"]; ecol = z["ecol"]; coef = z["coef"]; blocks = z["blocks"]
n = len(cols)
check(n == 313 and blocks.shape[0] == 5, "remaining matrix: %d columns, %d sets" % (n, blocks.shape[0]))
check(meta.get("cert_sha256") == "7c55f2cd0ce485fb6414e9b582e5d976fd806c4b5a4812224d029a07e4fbc7fb", "dump records the certificate SHA-256 7c55f2cd...")
pos = {i: t for t, i in enumerate(rowid)}

def interp(l, w, vals):
    xs = [pow(w, k, l) for k in U]
    full = nmod_poly([1], l)
    for x in xs: full *= nmod_poly([(-x) % l, 1], l)
    P = nmod_poly([0], l)
    for x, v in zip(xs, vals):
        q = full // nmod_poly([(-x) % l, 1], l)
        P += q * (v * pow(int(q(x)), -1, l) % l)
    co = [int(c) for c in P.coeffs()]
    return co + [0] * (100 - len(co))

def reconstruct(fn, K):
    rows = [ln.split() for ln in open(fn) if ln.strip() and not ln.startswith("#")]
    rows = [(int(r[1]), int(r[2]), [int(v) for v in r[3:]]) for r in rows]
    mod = 1; cr = [0] * 100
    for l, w, v in rows[:K]:
        c = interp(l, w, v)
        cr = [a + mod * (((b - a) * pow(mod, -1, l)) % l) for a, b in zip(cr, c)]
        mod *= l
    return [a if a <= mod // 2 else a - mod for a in cr], mod, set(l for l, _, _ in rows)

def fresh_primes(avoid, count):
    out = []; l = (2 ** 31 // 125) * 125 + 1
    while len(out) < count:
        l -= 125
        if l not in avoid and fmpz(l).is_prime(): out.append(l)
    return out

for b, fn, K in ((0, rfiles[0], 37), (1, rfiles[1], 46)):
    d, mod, used = reconstruct(fn, K)
    blk = blocks[b].tolist()
    # matrix entries: list of (row r, column position, coefficient vector)
    ent = []
    for r, i in enumerate(blk):
        t = pos[i]
        for e in range(int(rptr[t]), int(rptr[t + 1])):
            ent.append((r, int(ecol[e]), coef[e].astype(object)))
    # U = prod_i sum_j L1(c_ij)^2
    rowsum = [0] * n
    for r, c, v in ent: rowsum[r] += int(sum(abs(int(x)) for x in v)) ** 2
    Uv = 1
    for s in rowsum: Uv *= s
    bound = math.isqrt(4 * Uv) + 1                     # |c| <= 2 sqrt(U)
    check(mod > 2 * bound, "set %d: product of the %d CRT primes (%d bits) > 2 * 2 sqrt(U) (%d bits)" % (b, K, mod.bit_length(), (2 * bound).bit_length()))
    check(max(abs(x) for x in d) <= bound, "set %d: reconstructed coefficients satisfy |c| <= 2 sqrt(U)" % b)
    ok = True
    for l in fresh_primes(used, 2):
        a = 2
        while True:
            w = pow(a, (l - 1) // 125, l)
            if pow(w, 25, l) != 1: break
            a += 1
        dpoly = nmod_poly([x % l for x in d], l)
        for k in U:
            wk = pow(w, k, l); pw = [pow(wk, e, l) for e in range(100)]
            Mm = nmod_mat(n, n, l)
            for r, c, v in ent:
                Mm[r, c] = int(sum(int(x) * p_ for x, p_ in zip(v, pw) if x)) % l
            if int(Mm.det()) != int(dpoly(wk)): ok = False
    check(ok, "set %d: det C(w^k) mod l from the matrix = reconstructed det C at w^k, for 2 fresh primes l < 2^31 and all 100 k" % b)
print("\nNG count:", NG); sys.exit(1 if NG else 0)
