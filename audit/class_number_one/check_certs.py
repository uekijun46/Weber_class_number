# Audit of paper/class_number_one.tex: the rows of Table 2 that can be read off the stored certificates without the verifier.
# Reads the certificates of k_53 and k_{5^3} from the data branches (git show), checks the SHA-256 of section 8,
# and counts r, |T|, max |c|, the range of the support, and whether T contains every split prime below Y.
# It does NOT recompute norms, the sets J_q, the pivot steps or the determinants.
# For m = 31, ..., 47 it reads the certificates in the working tree in the same way.
# Usage: python3 check_certs.py     (run inside the repository; needs the remote branches origin/k53-data and origin/k125-data)
import sys, os, subprocess, gzip, hashlib
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from check_primes import small_primes, split_primes          # own sieve; importing runs nothing else (guarded below)

bad = []
def check(name, got, want):
    ok = (got == want)
    print(("OK       " if ok else "MISMATCH ") + name + ": got " + str(got) + (", target has " + str(want) if not ok else ""), flush=True)
    if not ok: bad.append(name)

def scan(text, p, n):
    M = p ** (n + 1); rows = 0; cmax = 0; smin = 10 ** 9; smax = 0; T = set(); coef = set(); nonsplit = set(); maxexp = 0
    for line in text.splitlines():
        if not line or line.startswith("#"): continue
        c, co, fa = [x.strip() for x in line.split("|")]
        rows += 1; cmax = max(cmax, abs(int(c)))
        co = [w.split(":") for w in co.split()]
        smin = min(smin, len(co)); smax = max(smax, len(co)); coef.update(int(a) for i, a in co)
        for w in fa.split():
            q, e = w.split("^"); q = int(q)
            if q == p: continue
            if pow(q, p - 1, M) == 1: T.add(q); maxexp = max(maxexp, int(e))
            else: nonsplit.add(q)
    return rows, cmax, smin, smax, T, coef, nonsplit, maxexp

root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
SP = small_primes(320000)

def from_branch(spec):
    return subprocess.run(["git", "-C", root, "show", spec], check=True, capture_output=True).stdout

JOBS = [  # m, p, n, source, sha256 or None, r, |T|, Y, |c| <=, support range, number of split primes below Y
    (31, 31, 1, "file:first_layers/k31_1/span_cert.txt", None, 24689, 2498, 10 ** 6, 2, (3, 8), 2498),
    (37, 37, 1, "file:relations/k37_1/span_cert.txt", None, 6039, 3832, 347609, 2, (3, 7), None),
    (41, 41, 1, "file:relations/k41_1/span_cert.txt", None, 7800, 4434, 597133, 2, (3, 8), None),
    (43, 43, 1, "file:relations/k43_1/span_cert.txt", None, 5371, 3528, 359129, 2, (3, 8), None),
    (47, 47, 1, "file:relations/k47_1/span_cert2.txt", None, 13107, 9154, 1000793, 2, (3, 8), None),
    (53, 53, 1, "git:origin/k53-data:k53data/cert_k53_163976.txt.gz", "83daf04c443412375f9822c04f689ecd30351e389daf142b41827b5f625c6045", 163976, 126761, 10 ** 6, 6, (8, 10), 1457),
    (125, 5, 3, "git:origin/k125-data:k125data/cert_k125_407525.txt.gz", "7c55f2cd0ce485fb6414e9b582e5d976fd806c4b5a4812224d029a07e4fbc7fb", 407525, 251373, 31620443, 2, (4, 7), 15677),
]
# The certificate of k_59 is not stored; it is rebuilt from the relations of the branch k59-data (see README.md of this folder):
#   python3 check_certs.py --k59 /path/to/cert59.txt
if "--k59" in sys.argv:
    JOBS.append((59, 59, 1, "abs:" + sys.argv[sys.argv.index("--k59") + 1], "509a5e1efe6295e7125cee956435fdffdeba48218490bbd2bd83f9ca7dfe8c32", 69863, 58566, 10 ** 6, 6, (7, 11), 1317))
for m, p, n, src, sha, r, nT, Y, cm, sup, nsplit in JOBS:
    print("== m = %d (%s)" % (m, "rebuilt certificate" if src.startswith("abs:") else src))
    try:
        if src.startswith("file:"): raw = open(os.path.join(root, src[5:]), "rb").read()
        elif src.startswith("abs:"): raw = open(src[4:], "rb").read()
        else: raw = gzip.decompress(from_branch(src[4:]))
    except Exception as e:
        print("   not available (%s), skipped" % type(e).__name__); continue
    if sha: check("m=%d: SHA-256 of the certificate" % m, hashlib.sha256(raw).hexdigest(), sha)
    rows, cmax, smin, smax, T, coef, nonsplit, maxexp = scan(raw.decode(), p, n)
    check("m=%d: r" % m, rows, r)
    check("m=%d: |T| (split primes in the stated factorizations)" % m, len(T), nT)
    check("m=%d: max |c|" % m, cmax, cm)
    check("m=%d: support" % m, (smin, smax), sup)
    check("m=%d: coefficients a_i in {-1, 1}" % m, coef <= {-1, 1}, True)
    s = split_primes(p, n, 0, Y + 1, SP)
    below = [int(q) for q in s if q < Y]
    if nsplit is not None: check("m=%d: number of split primes below Y = %d" % (m, Y), len(below), nsplit)
    check("m=%d: T contains every split prime below Y" % m, all(q in T for q in below), True)
    if int(s[-1]) == Y: check("m=%d: Y is a split prime that is not in T" % m, Y not in T, True)
    else: print("   m=%d: Y = %d is a round limit, not a split prime" % (m, Y))
    print("   m=%d: least and largest element of T: %d, %d; primes in the factorizations that are not split (and not p): %d; largest exponent of a split prime: %d"
          % (m, min(T), max(T), len(nonsplit), maxexp))

print()
print("failed checks:", bad if bad else "none")
sys.exit(1 if bad else 0)
