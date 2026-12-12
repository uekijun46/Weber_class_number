#!/usr/bin/env python3
"""Auditor's check of Remark 3.10 (second draft of paper/k125.tex) against the verifier at commit 938defbb of k53-search.
Exact integer arithmetic only.  No assert: failed checks are counted and the count is printed at the end.

  python3 float_bounds.py REPO        (REPO: a git checkout that has the commit 938defbb)
"""
import sys, subprocess, hashlib, re, math
from flint import fmpz

ng = 0
def check(ok, msg):
    global ng
    print(("OK  " if ok else "NG  ") + msg)
    if not ok: ng += 1

repo = sys.argv[1] if len(sys.argv) > 1 else "."
def show(path, rev="938defbb"):
    return subprocess.run(["git", "-C", repo, "show", "%s:%s" % (rev, path)], capture_output=True, check=True).stdout

# 1. the programs of Section 7 at commit 938defbb
for path, pre in (("relations/span_export_n.py", "a6011858"), ("k125v/span_fast_n.py", "a8039a71"), ("k125v/det_np_n.py", "c1345412")):
    h = hashlib.sha256(show(path)).hexdigest()
    check(h.startswith(pre), "%s at 938defbb: sha256 %s (note: %s...)" % (path, h[:16], pre))
wf = show(".github/workflows/k125_verify.yml").decode()
check("cd relations" in wf and "python3 span_export_n.py 5 3" in wf, "k125_verify.yml runs relations/span_export_n.py")
check("$V/span_fast_n.py" in wf and "$V/det_np_n.py" in wf and "V=$GITHUB_WORKSPACE/k125v" in wf, "k125_verify.yml runs k125v/span_fast_n.py and k125v/det_np_n.py")

# 2. where floating point numbers occur in the two verifier programs
sf = show("k125v/span_fast_n.py").decode(); dn = show("k125v/det_np_n.py").decode()
for name, src in (("span_fast_n.py", sf), ("det_np_n.py", dn)):
    for k, line in enumerate(src.splitlines(), 1):
        if re.search(r"float64|astype\(np\.float|float\(", line) and not line.lstrip().startswith("#"):
            print("    %s:%d: %s" % (name, k, line.strip()[:150]))
f_sf = [k for k, line in enumerate(sf.splitlines(), 1) if "np.float64" in line]
f_dn = [k for k, line in enumerate(dn.splitlines(), 1) if "np.float64" in line and not line.lstrip().startswith(("#", "16-bit", "and float64"))]
check(f_sf == [116, 122], "span_fast_n.py: np.float64 only in check_norms (lines %s)" % f_sf)
check(f_dn == [161, 168, 177], "det_np_n.py: np.float64 only in eval_entries (lines %s)" % f_dn)
# the only other float: float(opt['--stop-density']) (a parameter of the pivot steps, not an inequality)

# 3. the bounds of Remark 3.10
B53 = 2 ** 53
# 3a. the test of the norms: terms a_i * eta_bar, |a_i| <= 1, eta_bar in [0, l), l < 2^31, at most 7 nonzero a_i
check(7 * (2 ** 31 - 1) < 2 ** 34, "7 (2^31 - 1) = %d < 2^34 = %d" % (7 * (2 ** 31 - 1), 2 ** 34))
check(2 ** 34 < B53, "2^34 < 2^53")
# the verifier's own (weaker) bound in check_norms: sum|a_i| <= 2^21, so partial sums < 2^21 2^31 = 2^52
check(re.search(r"if sa <= 2 \*\* 21 and abs\(c\) < 2 \*\* 40: fast\.append\(t\)", sf) is not None, "check_norms: fast (float) path only if sum|a_i| <= 2^21 and |c| < 2^40")
# the primes of norm_primes: l = 1 mod 625 below 2^31, descending; number needed for bmax = 30 (|c| <= 2, sum|a_i| <= 7)
M = 625; bmax = 2 + 4 * 7; target = 2 * bmax ** 125
ls = []; l = (2 ** 31 // M) * M + 1; prod = 1
while prod <= target:
    l -= M
    if fmpz(l).is_prime(): ls.append(l); prod *= l
check(all(x % M == 1 and 2 ** 30 < x < 2 ** 31 for x in ls), "verifier's norm primes for bmax = 30: %d primes in [%d, %d], all = 1 mod 625 and in (2^30, 2^31)" % (len(ls), min(ls), max(ls)))
# 3b. the computation modulo l (det_np_n.eval_entries, small path): |c| < 2^SB, limbs of W < 2^16, 100 terms
ph = 100
SB = 0
while ph * (2 ** (SB + 1) - 1) * (2 ** 16 - 1) < B53: SB += 1      # the loop of det_np_n.Layer
check(SB == 30, "SB computed as in det_np_n.Layer for phi = 100: %d" % SB)
v = ph * (2 ** 30 - 1) * (2 ** 16 - 1)
check(v < 71 * 10 ** 14 < B53, "100 (2^30 - 1)(2^16 - 1) = %d < 7.1e15 < 2^53 = %d" % (v, B53))
check(ph * (2 ** 31 - 1) * (2 ** 16 - 1) >= B53, "SB = 31 would not satisfy the bound (so 2^30 is the cut of the small path)")
# the big path (not used for C_0, C_1: their coefficients have 3 bits, Actions log): terms < (2^16)^2
check(ph * (2 ** 16 - 1) ** 2 < B53 and (2 ** 16 - 1) ** 2 <= (2 ** 30 - 1) * (2 ** 16 - 1), "big path: 100 (2^16-1)^2 < 2^53, and (2^16-1)^2 <= (2^30-1)(2^16-1)")
check("small = M.co64 is not None and M.maxabs < 2 ** L.SB" in dn, "det_np_n.eval_entries: small path iff every |coefficient| < 2^SB (a branch, not a FAILED check)")
check('need(int(W.max()) < 2 ** 47 and int(W.min()) >= 0, "W range")' in dn, "det_np_n.eval_entries: W in [0, 2^47) is checked (need)")
check('need(self.ph * (2 ** 16 - 1) ** 2 < F53, "big path bound")' in dn, "det_np_n.Layer: big path bound is checked (need); the small-path bound holds by the choice of SB")
print("\nNG count: %d" % ng)
