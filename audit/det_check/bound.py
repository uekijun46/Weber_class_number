#!/usr/bin/env python3
"""How strong is the check of check_nmdet.py?  Also: the greatest common divisor of the two stored integers.

  python3 bound.py DENSE.pkl NMDET_SET1 NMDET_SET2 K1 K2

For each of the sets b = 1, 2 the program computes, with integers only, a bound H_b of Hadamard type for |Nm det C_b|:
an entry sum_t c_t x^t has absolute value at most s = sum_t |c_t| at every embedding x -> (a root of unity), hence
|det| <= prod_i sqrt(sum_j s_ij^2) at every embedding and |Nm det C_b| <= (prod_i sum_j s_ij^2)^((p-1)/2) = H_b.
(This bound is cruder than the bound of the verifier; it is written here so that this check does not use that program.)

Let D_b be the stored integer.  If D_b is not Nm det C_b, then D_b - Nm det C_b is a nonzero integer of absolute value
at most |D_b| + H_b, so that it has at most F_b = floor(log_2(|D_b| + H_b) / 29) prime factors above 2^29.
check_nmdet.py draws K_b different prime numbers at random from the P prime numbers l = 1 (mod p) in [2^29, 2^30) and
finds D_b = Nm det C_b (mod l) for each of them.  For a wrong D_b, the probability of this is at most (F_b / P)^(K_b).
No assert is used."""
import sys, pickle, math
from flint import fmpz
if hasattr(sys, "set_int_max_str_digits"): sys.set_int_max_str_digits(0)

fn, f1, f2, K = sys.argv[1], sys.argv[2], sys.argv[3], (int(sys.argv[4]), int(sys.argv[5]))
d = pickle.load(open(fn, "rb")); p = d["p"]; cols = d["cols"]; cand = d["cand"]; rows = d["rows"]; n = len(cols)
lo, hi = 2 ** 29, 2 ** 30
P = sum(1 for k in range(lo // p, hi // p) if fmpz(k * p + 1).is_prime())
print(f"p = {p}, n = {n}; prime numbers l = 1 (mod p) of the form l = k p + 1 with {lo // p} <= k < {hi // p}: P = {P}")
D = []
for b, f in ((1, f1), (2, f2)):
    blk = cand[b * n:(b + 1) * n]
    if len(blk) != n: raise SystemExit("FAIL: the set does not exist")
    H2 = 1
    for ri in blk:
        idx, co = rows[ri]; R = 0
        for k in range(len(idx)):
            s = sum(abs(int(v)) for v in (co[k].tolist() if hasattr(co, "shape") else co[k])); R += s * s
        if R == 0: raise SystemExit("FAIL: a zero row")
        H2 *= R
    H = H2 ** ((p - 1) // 2)
    Db = int(open(f).read().split()[2]); D.append(Db)
    F = (abs(Db) + H).bit_length() // 29
    lg = K[b - 1] * (math.log10(F) - math.log10(P))
    print(f"set {b}: D has {len(str(abs(Db)))} digits; H has {len(str(H))} digits; |D| <= H: {abs(Db) <= H}; "
          f"F = {F}; F / P = {F / P:.4f}; (F / P)^{K[b - 1]} <= 10^{math.ceil(lg)}")
g = math.gcd(D[0], D[1]); h = g
while h % p == 0: h //= p
print(f"gcd of the two stored integers = {g}; it is a power of p: {h == 1}")
print("PASS" if h == 1 else "FAIL")
