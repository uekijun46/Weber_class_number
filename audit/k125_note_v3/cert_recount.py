#!/usr/bin/env python3
"""Audit of the third draft of paper/k125.tex: the numbers of Proposition 3.8 and of Section 7 that can be read off the
certificate (branch k125-data, k125data/cert_k125_407525.txt.gz, uncompressed).  Own code; no program of the repository
is imported.  This is a count, not a verification of the certificate: norms and prime ideals are not recomputed here.
No assert: failures are counted, exit status 1 if a check fails.

    python3 cert_recount.py CERT.txt
"""
import sys, hashlib, collections
import numpy as np

NG = 0
def chk(name, cond, info=""):
    global NG
    if not cond: NG += 1
    print("%s  %s%s" % ("ok " if cond else "NG ", name, ("   [" + str(info) + "]") if info != "" else ""), flush=True)

fn = sys.argv[1]
raw = open(fn, "rb").read()
chk("sha256 of the certificate is 7c55f2cd...fbc7fb",
    hashlib.sha256(raw).hexdigest() == "7c55f2cd0ce485fb6414e9b582e5d976fd806c4b5a4812224d029a07e4fbc7fb")
H = {1, 182, 443, 624}
def is_split(q): return q % 625 in H

nrel = 0; cs = collections.Counter(); sup = collections.Counter(); avals = set(); occ = collections.Counter()
nlarge = collections.Counter(); nonsplit = collections.Counter(); all5 = []; maxexp = 0; exps5 = collections.Counter()
for line in raw.decode().split("\n"):
    line = line.strip()
    if not line or line.startswith("#"): continue
    c, coefs, facs = line.split("|")
    nrel += 1; cs[int(c)] += 1
    co = [(int(t.split(":")[0]), int(t.split(":")[1])) for t in coefs.split()]
    sup[len(co)] += 1; avals.update(a for i, a in co)
    if len(set(i for i, a in co)) != len(co) or not all(0 <= i < 125 for i, a in co): NG += 1; print("NG  index in", line)
    sp = []
    for t in facs.split():
        r, e = (int(v) for v in t.split("^"))
        if r == 5: exps5[e] += 1; continue
        if is_split(r): sp.append((r, e)); occ[r] += 1; maxexp = max(maxexp, e)
        else: nonsplit[r] += 1
    nlarge[sum(1 for r, e in sp if r > 10 ** 7)] += 1
    if sp and all(e % 5 == 0 for r, e in sp): all5.append(line)
    if not sp: all5.append("(no split prime) " + line)

chk("407525 elements", nrel == 407525, nrel)
chk("c in {-2, ..., 2}", set(cs) <= {-2, -1, 0, 1, 2}, dict(sorted(cs.items())))
chk("a_i in {-1, 1}", avals <= {-1, 1}, sorted(avals))
chk("the number of nonzero a_i is 4, 5, 6, or 7", set(sup) <= {4, 5, 6, 7}, dict(sorted(sup.items())))
T = sorted(occ)
chk("split primes (q = 1, 182, 443, 624 mod 625) in the stated factorizations: 251373", len(T) == 251373, len(T))
chk("least 443, largest 9999822499", (T[0], T[-1]) == (443, 9999822499), (T[0], T[-1]))
chk("every one of them occurs in at least 2 elements", min(occ.values()) >= 2, "minimum %d" % min(occ.values()))
chk("sha256 of this list as 64-bit integers is e46857c6...9e5e8e (the value printed by det_np_n.py)",
    hashlib.sha256(np.array(T, dtype=np.int64).tobytes()).hexdigest() == "e46857c68e72cd5e500b718ba8a3cd0c5bf77c65d5dcac70273f244ecb9e5e8e")
txt = "# field 5 3: split primes of T (step (a) of span_fast_n.py cert_all_b.txt, certificate sha256 %s); principal if step (c) passes\n" % hashlib.sha256(raw).hexdigest() + "".join("%d\n" % q for q in T)
chk("sha256 of the text list with the heading for the name cert_all_b.txt is d76f5cb7...ea7505",
    hashlib.sha256(txt.encode()).hexdigest() == "d76f5cb77baec794e28c0f5df3566afd1bcb539ec0b68bfbbac195beb2ea7505")
txt2 = txt.replace("cert_all_b.txt", "cert_k125_407525.txt")
chk("with another name in the heading this checksum is different", hashlib.sha256(txt2.encode()).hexdigest() != hashlib.sha256(txt.encode()).hexdigest())

# all split primes below 31620443 (own sieve)
n = 32 * 10 ** 6; s = np.ones(n, dtype=bool); s[:2] = False
for p in range(2, int(n ** 0.5) + 1):
    if s[p]: s[p * p::p] = False
P = np.nonzero(s)[0]; split = [int(q) for q in P[np.isin(P % 625, list(H))]]
Tset = set(T)
below = [q for q in split if q < 31620443]
chk("all 15677 split primes below 31620443 occur", len(below) == 15677 and all(q in Tset for q in below), len(below))
chk("all 5333 split primes below 10^7 occur", sum(1 for q in split if q < 10 ** 7) == 5333)
missing = [q for q in split if q not in Tset]
chk("the least split prime that does not occur is 31620443", missing and missing[0] == 31620443, missing[:3])
chk("split primes above 10^7 in one element: at most 3", max(nlarge) <= 3, dict(sorted(nlarge.items())))
chk("4789839557 does not occur", 4789839557 not in Tset)
chk("largest split prime below 10^10", T[-1] < 10 ** 10)
print("    primes that are not split and not 5 in the factorizations: %s" % dict(sorted(nonsplit.items())))
print("    largest exponent of a split prime: %d" % maxexp)
print("    elements all of whose split primes have an exponent divisible by 5 (candidates for a zero vector): %d" % len(all5))
for l in all5[:5]: print("       ", l)
print("NG = %d" % NG)
sys.exit(1 if NG else 0)
