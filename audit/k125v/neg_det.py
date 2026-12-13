#!/usr/bin/env python3
# Negative tests of det_np_n.py combine / final / gcd (auditor).  Each test writes residue files and runs the CLI; the
# expected outcome is FAIL unless marked "accept-expected" (tests of the stated limits).  Uses dumps/r110.npz (set 0: K = 14,
# set 1: K = 23 in elem mode) and the honest residue files dumps/R_0.txt, dumps/R_1.txt (indices 0..29).
import sys, os, subprocess, random, json, shutil
sys.path.insert(0, "/home/claude/weber_class_number/k125v")
import numpy as np
import det_np_n as D
from flint import fmpz, fmpz_poly
DN = "/home/claude/weber_class_number/k125v/det_np_n.py"
W = "/home/claude/audit_k125v/neg"; os.makedirs(W, exist_ok=True); os.chdir(W)
DUMP = "/home/claude/audit_k125v/dumps/r110.npz"
dump = D.Dump(DUMP); L = dump.L; h = dump.h; rnd = random.Random(5)
def load(fn):
    lines = open(fn).read().split("\n")[:-1]; hd = lines[0]; res = {}
    for ln in lines[1:]:
        t = ln.split(); res[int(t[0])] = (int(t[1]), int(t[2]), [int(v) for v in t[3:]])
    return hd, res
def write(fn, hd, res, ks=None):
    with open(fn, "w") as f:
        f.write(hd + "\n")
        for k in (sorted(res) if ks is None else ks):
            l, w, v = res[k]; f.write("%d %d %d %s\n" % (k, l, w, " ".join(map(str, v))))
def run(args):
    r = subprocess.run(["python3", "-O", DN, DUMP] + args, capture_output=True, text=True)
    out = (r.stdout + r.stderr).strip().split("\n")
    return r.returncode, [x for x in out if x][-1] if out else ""
hd0, R0 = load("/home/claude/audit_k125v/dumps/R_0.txt"); hd1, R1 = load("/home/claude/audit_k125v/dumps/R_1.txt")
M0 = dump.block_mat(0); Bn0, Bc0 = D.bounds(L, M0); K0 = L.nprimes(Bc0); E = 4
M1 = dump.block_mat(1); Bn1, Bc1 = D.bounds(L, M1); K1 = L.nprimes(Bc1)
true0 = [int(v) for v in open("nmdet_ref0.txt").read().split()] if os.path.exists("nmdet_ref0.txt") else None
# the true coefficients of d for set 0 (honest combine)
Dv, co0, _ = D.combine_values(L, M0, {k: R0[k] for k in range(K0 + E)}, "elem", E, Bn0, Bc0)
results = []
def case(name, expect, args):
    if expect == "ACCEPT" and args[0] == "final": args = ["combine", "0"] + args[1:]
    rc, last = run(args); ok = (rc != 0) if expect == "FAIL" else (rc == 0)
    if expect == "ACCEPT" and args[0] == "combine" and rc == 0:
        v = int(open("nmdet_%s_set0_elem.txt" % h).read().split("\n")[1]); last = "combine accepted |Nm det| = %s (true value of set 0: %s)" % (("%d digits" % len(str(v))) if v > 10**6 else v, "EQUAL" if v == int(Dv) else "DIFFERENT")
    results.append((name, expect, rc, last, ok)); print("%-62s expect %-6s rc %d %s | %s" % (name, expect, rc, "OK " if ok else "!!!", last[:110]), flush=True)
def vals_of(co, k):
    l, w = L.aux(k); return (l, w, D.eval_poly_mod(L, co, l, w))
# 1. two wrong lines among the first K (random values)
r = dict(R0);
for k in rnd.sample(range(K0), 2):
    l, w, v = r[k]; v = list(v); v[rnd.randrange(100)] = (v[0] + 1) % l; r[k] = (l, w, v)
write("t1.txt", hd0, r); case("two wrong lines (random)", "FAIL", ["final", "t1.txt"])
# 2. E-1 = 3 wrong lines that agree with each other (all are residues of d' = d + x^3)
cop = list(co0); cop[3] += 1; r = dict(R0)
for k in [2, K0, K0 + 1]: r[k] = vals_of(cop, k)
write("t2.txt", hd0, r); case("E-1 = 3 consistent wrong lines (d' = d + x^3)", "FAIL", ["final", "t2.txt"])
# 3. E = 4 consistent wrong lines: one base line + 3 extras, d' = d + x^3
r = dict(R0)
for k in [2, K0, K0 + 1, K0 + 2]: r[k] = vals_of(cop, k)
write("t3.txt", hd0, r); case("E = 4 consistent wrong lines (d' = d + x^3)", "FAIL", ["final", "t3.txt"])
# 4. E + 1 consistent wrong lines crafted to pass: d' = d +- P x^0 with P = prod of the K-1 correct base primes
ls = [L.aux(k)[0] for k in range(K0)]; P = 1
for k in range(K0 - 1): P *= ls[k]
cand = [c for c in (co0[0] + P, co0[0] - P) if abs(c) <= Bc0]
print("   set 0: Bc %d bits, P %d bits, admissible shifts: %d" % (int(Bc0).bit_length(), P.bit_length(), len(cand)))
if cand:
    cop = list(co0); cop[0] = cand[0]; r = dict(R0)
    for k in [K0 - 1] + list(range(K0, K0 + E)): r[k] = vals_of(cop, k)
    write("t4.txt", hd0, r); case("E+1 = 5 consistent wrong lines, |c'_0| <= Bc (accept-expected)", "ACCEPT", ["final", "t4.txt"])
    nm_wrong = abs(fmpz_poly(cop).resultant(L.Phi)); print("   accepted value is the norm of d' (wrong): %s" % (nm_wrong != Dv))
# 5. all K+E lines fabricated: residues of d' = 1  -> |Nm| = 1, PASS
r = {k: (L.aux(k)[0], L.aux(k)[1], [1] * L.ph) for k in range(K0 + E)}
write("t5.txt", hd0, r); case("all K+E lines = residues of d' = 1 (fabricated files)", "ACCEPT", ["final", "t5.txt"])
# 5b. same but only the K base lines (extras computed by final itself)
r = {k: (L.aux(k)[0], L.aux(k)[1], [1] * L.ph) for k in range(K0)}
write("t5b.txt", hd0, r); case("only the K base lines fabricated (d' = 1), extras computed", "FAIL", ["final", "t5b.txt"])
# 6. honest lines of set 1 under a header edited to say set 0 (K1 + E lines >= K0 + E)
write("t6.txt", hd0, R1); case("set-1 residues under an edited header 'set 0'", "ACCEPT", ["final", "t6.txt"])
_, Dv1co, _ = D.combine_values(L, M1, {k: R1[k] for k in range(K1 + E)}, "elem", E, Bn1, Bc1)
print("   (|Nm det| of set 1 is %d digits, set 0 is %d digits)" % (len(str(Dv1co)), len(str(Dv))))
# 7. a line with a prime l = 1 mod N that is not aux(k) / not prime / not 1 mod N, and with w of order N/p
r = dict(R0); l, w, v = r[3]; r[3] = (l - 2 * L.N, w, v); write("t7.txt", hd0, r); case("index 3 with another l", "FAIL", ["final", "t7.txt"])
r = dict(R0); r[3] = (l, pow(w, L.p, l), v); write("t7b.txt", hd0, r); case("index 3 with w^p (order N/p)", "FAIL", ["final", "t7b.txt"])
# 8. duplicate index: same values (harmless) and different values
write("t8.txt", hd0, R0, sorted(R0) + [5]); case("duplicate line, same values (accept-expected)", "ACCEPT", ["final", "t8.txt"])
r = dict(R0); l, w, v = r[5]; r2 = dict(R0); r2[5] = (l, w, [(v[0] + 1) % l] + v[1:])
write("t8b_a.txt", hd0, R0); write("t8b_b.txt", hd0, r2, [5]); case("conflicting duplicate across files", "FAIL", ["final", "t8b_a.txt", "t8b_b.txt"])
# 9. values out of range: v + l, negative
r = dict(R0); l, w, v = r[4]; r[4] = (l, w, [v[0] + l] + v[1:]); write("t9.txt", hd0, r); case("value + l", "FAIL", ["final", "t9.txt"])
r = dict(R0); r[4] = (l, w, [v[0] - l] + v[1:]); write("t9b.txt", hd0, r); case("value - l (negative)", "FAIL", ["final", "t9b.txt"])
# 10. index outside the header range
hdx = hd0.replace("0..29", "0..20"); write("t10.txt", hdx, R0); case("line index outside the header range", "FAIL", ["final", "t10.txt"])
# 11. residues from another dump (header hash of another dump)
hdy = hd0.replace(h, "0123456789abcdef"); write("t11.txt", hdy, R0); case("header of another dump", "FAIL", ["final", "t11.txt"])
# 12. --extra 1 with the single extra wrong
r = dict(R0); l, w, v = r[K0]; r[K0] = (l, w, [(v[0] + 1) % l] + v[1:]); write("t12.txt", hd0, r); case("--extra 1, extra line wrong", "FAIL", ["final", "--extra", "1", "t12.txt"])
# 13. norm mode: E+1 crafted lines (product values) consistent with value +- prod of K-1 base primes
Kn = L.nprimes(Bn0); print("   norm mode K = %d (files have 30 lines: only elem-mode tests above)" % Kn)
# 14. wrong line exactly where the CRT value of a coefficient lands at +-Bc (bound edge): coefficient c_0 replaced by Bc0 / Bc0+1
for target, exp in [(int(Bc0), "FAIL"), (int(Bc0) + 1, "FAIL")]:
    # needs all lines consistent with d' (as in 5): then only the bound check decides
    cop = list(co0); cop[0] = target
    r = {k: vals_of(cop, k) for k in range(K0 + E)}; write("t14_%d.txt" % (target - int(Bc0)), hd0, r)
    rc, last = run(["final", "t14_%d.txt" % (target - int(Bc0))])
    print("%-62s rc %d | %s" % ("all lines from d' with c'_0 = Bc%+d" % (target - int(Bc0)), rc, last[:110]))
# 15. gcd trusts combined files: a fabricated combined file with value 1
with open("nmdet_%s_set0_elem.txt" % h, "w") as f: f.write("# det_np_n combined dump %s set 0 mode elem primes 14 extra 4\n1\n" % h)
case("gcd of a fabricated combined file '1' (documented trust)", "ACCEPT", ["gcd", "nmdet_%s_set0_elem.txt" % h])
bad = [x for x in results if not x[4]]
print("SUMMARY: %d cases, %d not as expected" % (len(results), len(bad)))
