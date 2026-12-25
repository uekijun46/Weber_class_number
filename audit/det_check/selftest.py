#!/usr/bin/env python3
"""Self-test of check_nmdet.py on a small example: p = 5, a random 6 x 6 matrix over Z[x]/(Phi_5), two sets.
The norm of the determinant is computed here exactly in another way (determinant over Z[x], then the resultant with Phi_5)."""
import os, pickle, random, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
import numpy as np
from flint import fmpz_poly
p, n = 5, 6; rnd = random.Random(1)
Phi = fmpz_poly([1] * p)
rows = {}; cand = []
for r in range(2 * n):
    idx = np.arange(n); co = [[rnd.randrange(-9, 10) for _ in range(p - 1)] for _ in range(n)]
    rows[r] = (idx, co); cand.append(r)
pickle.dump({"p": p, "cols": list(range(n)), "cand": cand, "rows": rows}, open("/tmp/selftest.pkl", "wb"))
def det(M):                                    # Laplace expansion over Z[x]
    if len(M) == 1: return M[0][0]
    s = fmpz_poly([0])
    for j in range(len(M)):
        minor = [row[:j] + row[j + 1:] for row in M[1:]]
        t = M[0][j] * det(minor)
        s = s + t if j % 2 == 0 else s - t
    return s
for b in range(2):
    M = [[fmpz_poly(rows[r][1][j]) for j in range(n)] for r in cand[b * n:(b + 1) * n]]
    dpoly = det(M) % Phi
    Nm = int(Phi.resultant(dpoly))             # Phi is monic: the resultant is the product of dpoly at the roots of Phi
    open(f"/tmp/selftest_nm{b}.txt", "w").write(f"selftest {b} {abs(Nm)}\n")
    print("set", b, "norm of the determinant:", Nm)
    out = subprocess.run([sys.executable, HERE + "/check_nmdet.py", "/tmp/selftest.pkl", str(b), f"/tmp/selftest_nm{b}.txt", "5", "7", "2"], capture_output=True, text=True)
    print(out.stdout.strip().splitlines()[-1])
# a wrong integer must be rejected
open("/tmp/selftest_bad.txt", "w").write("selftest 0 123456789\n")
out = subprocess.run([sys.executable, HERE + "/check_nmdet.py", "/tmp/selftest.pkl", "0", "/tmp/selftest_bad.txt", "3", "7", "0"], capture_output=True, text=True)
print("wrong integer:", out.stdout.strip().splitlines()[-1])
