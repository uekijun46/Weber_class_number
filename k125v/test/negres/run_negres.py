#!/usr/bin/env python3
# Negative tests of det_np_n.py combine / missing / gcd (residue files).  Run in test/negres after make_rand_dump.py.
import subprocess, sys, os, shutil, glob
D = "../../det_np_n.py"; DUMP = "rd.npz"
def run(*a):
    r = subprocess.run(["python3", "-O", D, DUMP] + list(a), capture_output=True, text=True)
    return r.returncode, (r.stdout + r.stderr).strip().splitlines()[-1] if (r.stdout + r.stderr).strip() else ""
for f in glob.glob("nmdet_*"): os.remove(f)
b = "1"
# honest residues: indices 0..311 in two files with an overlap
print("honest files:", run("res", b, "0", "160", "ra.txt"), run("res", b, "150", "312", "rb.txt"))
ok = []
for mode in ("elem", "norm"):
    rc, msg = run("combine", b, "--mode", mode, "ra.txt", "rb.txt"); ok.append(rc == 0); print("honest %s: exit %d: %s" % (mode, rc, msg))
ve = open(glob.glob("nmdet_*_set1_elem.txt")[0]).read().split("\n")[1]; vn = open(glob.glob("nmdet_*_set1_norm.txt")[0]).read().split("\n")[1]
print("elem and norm values equal:", ve == vn, "(%d digits)" % len(ve)); ok.append(ve == vn)
A = open("ra.txt").read().split("\n"); Bl = open("rb.txt").read().split("\n")
def write(fn, lines): open(fn, "w").write("\n".join(lines))
def mutate_value(line, idx=5, delta=1):
    p = line.split(); l = int(p[1]); p[3 + idx] = str((int(p[3 + idx]) + delta) % l); return " ".join(p)
tests = []
# T1: one value of one line inside the first K (index 2) changed
X = list(A); X[1 + 2] = mutate_value(X[1 + 2]); write("t1.txt", X); tests.append(("T1 one residue value wrong (index 2), elem", ["combine", b, "t1.txt", "rb.txt"]))
tests.append(("T1 one residue value wrong (index 2), norm", ["combine", b, "--mode", "norm", "t1.txt", "rb.txt"]))
# T1b: E = 1 extra residue only, one wrong line among the first K: still detected (deterministic guarantee)
tests.append(("T1b same, --extra 1, elem", ["combine", b, "--extra", "1", "t1.txt", "rb.txt"]))
# T2: required line dropped (index 1)
X = list(A); del X[1 + 1]; write("t2.txt", X); tests.append(("T2 index 1 missing", ["combine", b, "t2.txt", "rb.txt"]))
# T3: header of another set
X = list(A); X[0] = X[0].replace(" set 1 ", " set 2 "); write("t3.txt", X); tests.append(("T3 header of another set", ["combine", b, "t3.txt", "rb.txt"]))
# T4: no header
write("t4.txt", A[1:]); tests.append(("T4 no header", ["combine", b, "t4.txt", "rb.txt"]))
# T5: header of another dump
X = list(A); h = X[0].split()[3]; X[0] = X[0].replace(h, "0" * 16); write("t5.txt", X); tests.append(("T5 header of another dump", ["combine", b, "t5.txt", "rb.txt"]))
# T6: no final newline (truncated)
open("t6.txt", "w").write("\n".join(A).rstrip("\n")); tests.append(("T6 file not terminated", ["combine", b, "t6.txt", "rb.txt"]))
# T7: conflicting duplicate in the overlap (index 155 in both files, different values)
X = list(Bl); X[1 + 5] = mutate_value(X[1 + 5]); write("t7.txt", X); tests.append(("T7 conflicting duplicate", ["combine", b, "ra.txt", "t7.txt"]))
# T8: wrong prime at an index
X = list(A); p = X[1 + 3].split(); p[1] = str(int(p[1]) - 2); X[1 + 3] = " ".join(p); write("t8.txt", X); tests.append(("T8 wrong prime at index 3", ["combine", b, "t8.txt", "rb.txt"]))
# T9: wrong value in an extra residue (elem: K = 4, extra indices 4..7)
X = list(A); X[1 + 5] = mutate_value(X[1 + 5]); write("t9.txt", X); tests.append(("T9 wrong extra residue (index 5), elem", ["combine", b, "t9.txt"]))
# T10: a line with a missing value
X = list(A); X[1 + 0] = " ".join(X[1 + 0].split()[:-1]); write("t10.txt", X); tests.append(("T10 line with 99 values", ["combine", b, "t10.txt", "rb.txt"]))
# T11: all lines of another set (with their own header) given as set 1
tests.append(("T11 files of set 0 given for set 1", ["combine", b, "s0.txt"]))
run("res", "0", "0", "12", "s0.txt")
# T12: missing reports the gap
tests.append(("T12 missing (index 1 removed)", ["missing", b, "--mode", "norm", "t2.txt", "rb.txt"]))
bad = 0
for name, a in tests:
    rc, msg = run(*a)
    expect_fail = not name.startswith("T12")
    good = (rc != 0) if expect_fail else ("1:1:2" in msg)
    bad += not good
    print("%-45s exit %d  %s  -> %s" % (name, rc, msg[:110], "as expected" if good else "UNEXPECTED"))
# gcd: one value (not a power of p) -> exit 1; a combined file of another dump -> FAILED
rc, msg = run("gcd", glob.glob("nmdet_*_set1_elem.txt")[0]); print("gcd of set 1 alone: exit %d %s -> %s" % (rc, msg[:80], "as expected" if rc == 1 else "UNEXPECTED")); bad += rc != 1
X = open(glob.glob("nmdet_*_set1_elem.txt")[0]).read().replace(h, "f" * 16); open("t_comb.txt", "w").write(X)
rc, msg = run("gcd", "t_comb.txt"); print("gcd with a combined file of another dump: exit %d %s -> %s" % (rc, msg[:80], "as expected" if rc == 1 and "FAILED" in msg else "UNEXPECTED")); bad += not (rc == 1 and "FAILED" in msg)
print("NEGATIVE RESIDUE TESTS %s" % ("PASSED" if bad == 0 and all(ok) else "FAILED"))
