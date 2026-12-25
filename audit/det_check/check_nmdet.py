#!/usr/bin/env python3
"""A separate check of the integers |Nm det C_b| stored by step (c) of the verifier for p = 53, 59.

  python3 check_nmdet.py DENSE.pkl B NMDET_FILE K SEED [J]

DENSE.pkl is the matrix written by span_fast2.py (steps (a), (b)); B is the number of the set; NMDET_FILE holds the stored
integer D (third field of its line).  For K prime numbers l = 1 (mod p), chosen at random in [2^29, 2^30) from SEED, the
program computes prod_e det(C_b at x = w^e) mod l, where w has order p modulo l and e runs over 1, ..., p-1, and compares
the result with D mod l.  These prime numbers are not those of the original computation (which are just below 2^31), the
evaluation is done with 64-bit integers only (no floating point numbers), and for the first J prime numbers (default 1)
the determinants are computed twice: by FLINT (nmod_mat) and by an elimination written here.  No assert is used.

The second line of the output counts the prime factors above 2^29 of an integer of the size of D.  For the strength of
this check the size of Nm det C_b matters as well: see bound.py, which uses a bound of Hadamard type."""
import sys, pickle, random, math
import numpy as np
from flint import nmod_mat
if hasattr(sys, "set_int_max_str_digits"): sys.set_int_max_str_digits(0)

def is_prime(n):                      # deterministic Miller-Rabin for n < 3,215,031,751 (bases 2, 3, 5, 7)
    if n < 2: return False
    for q in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % q == 0: return n == q
    d, s = n - 1, 0
    while d % 2 == 0: d //= 2; s += 1
    for a in (2, 3, 5, 7):
        x = pow(a, d, n)
        if x in (1, n - 1): continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1: break
        else: return False
    return True

def det_own(M, l):                    # determinant modulo l of an int64 matrix with entries in [0, l), l < 2^31, by elimination
    A = M.copy(); n = A.shape[0]; det = 1
    for k in range(n):
        col = A[k:, k]; nz = np.nonzero(col)[0]
        if len(nz) == 0: return 0
        r = k + int(nz[0])
        if r != k:
            A[[k, r]] = A[[r, k]]; det = -det
        piv = int(A[k, k]); det = det * piv % l
        inv = pow(piv, -1, l)
        f = A[k + 1:, k] * inv % l
        A[k + 1:, k:] = (A[k + 1:, k:] - f[:, None] * A[k, k:] % l) % l
    return det % l

def main():
    fn, b, nmfile, K, seed = sys.argv[1], int(sys.argv[2]), sys.argv[3], int(sys.argv[4]), int(sys.argv[5])
    J = int(sys.argv[6]) if len(sys.argv) > 6 else 1
    d = pickle.load(open(fn, "rb")); p = d["p"]; cols = d["cols"]; cand = d["cand"]; rows = d["rows"]; n = len(cols)
    blk = cand[b * n:(b + 1) * n]
    if len(blk) != n: raise SystemExit("FAIL: the set does not exist")
    C = np.zeros((n, n, p - 1), dtype=np.int64); mx = 0
    for i, ri in enumerate(blk):
        idx, co = rows[ri]
        for k, j in enumerate(idx.tolist()):
            c = [int(v) for v in (co[k].tolist() if hasattr(co, "shape") else co[k])]
            if len(c) > p - 1: raise SystemExit("FAIL: an entry has more than p-1 coefficients")
            for t, v in enumerate(c):
                if abs(v) >= 2 ** 62: raise SystemExit("FAIL: a coefficient does not fit")
                C[i, j, t] = v; mx = max(mx, abs(v))
    D = int(open(nmfile).read().split()[2])
    bits = D.bit_length() + 2
    lo, hi = 2 ** 29, 2 ** 30
    print(f"p = {p}, n = {n}, set {b}; largest |coefficient| has {mx.bit_length()} bits; D has {len(str(D))} digits")
    print(f"a nonzero integer below 2^{bits} has at most {bits // 29} prime factors above 2^29")
    rnd = random.Random(seed); done = 0; bad = 0; seen = set()
    while done < K:
        l = rnd.randrange(lo // p, hi // p) * p + 1
        if l in seen or not is_prime(l): continue
        seen.add(l)
        w = next(pow(a, (l - 1) // p, l) for a in range(2, 1000) if pow(a, (l - 1) // p, l) != 1)
        if pow(w, p, l) != 1 or w == 1: raise SystemExit("FAIL: root of unity")
        Cl = C % l                                         # entries in [0, l)
        prod = 1; agree = True
        for e in range(1, p):
            M = np.zeros((n, n), dtype=np.int64); we = pow(w, e, l); wp = 1
            for t in range(p - 1):
                M = (M + Cl[:, :, t] * wp) % l             # every term is below 2^60
                wp = wp * we % l
            dF = int(nmod_mat(n, n, M.ravel().tolist(), l).det())
            if done < J:
                dO = det_own(M, l)
                if dO != dF: agree = False
            prod = prod * dF % l
        ok = (prod == D % l) and agree
        bad += (not ok); done += 1
        print(f"l = {l}: computed {prod}, stored integer mod l {D % l}, {'equal' if prod == D % l else 'DIFFERENT'}"
              + (f"; own elimination and FLINT {'agree' if agree else 'DISAGREE'} on all {p - 1} determinants" if done <= J else ""), flush=True)
    print(("PASS" if bad == 0 else "FAIL") + f": {done - bad} of {done} prime numbers give the stored integer")
    if bad: raise SystemExit(1)
main()
