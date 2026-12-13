#!/usr/bin/env python3
"""Audit of paper/k125.tex (task B): the certificate cert_k125_407525.txt (branch k125-data, uncompressed) against the
statements of Proposition 3.8, Remark 3.10 and Section 7, with code independent of span_fast_n.py.

  (1) whole file: SHA-256, number of elements, the shape c + sum a_i eta_i (c in [-2, 2], a_i in {-1, 1}, 4..7 indices),
      the primes of the factorizations (5, split primes, other primes with exponent divisible by the residue degree),
      T = set of split primes occurring (count, least, largest), T contains every split prime below 31620443, at most
      three distinct split primes in [1e7, 1e10) per element, no element with 4789839557;
      the SHA-256 of T as written by the Actions run (T.txt with its header) and of T as int64 bytes (the "T sha256" that
      det_np_n.py prints), to explain the two checksums d76f5cb7... (RESULT.md) and e46857c6... (CERT_README.md).
  (2) a random sample of elements (default 1500, seed 2026): |N_{K/Q}(alpha)| recomputed with PARI as the 4th root of the
      resultant of Phi_625 and alpha(zeta), compared with the stated factorization; for every split prime q of the
      factorization, the number of conjugates of a prime ideal above q that contain alpha (own choice of the prime ideal:
      z = the (q^f - 1)/625-th power of PARI's ffprimroot in F_{q^f}), compared with the stated exponent k_q.
Run: python3 cert_check.py CERT.txt [SAMPLE]
"""
import sys, hashlib, random, math
import numpy as np
NG = 0
def check(cond, msg):
    global NG
    print(("OK  " if cond else "NG  ") + msg, flush=True)
    if not cond: NG += 1

fn = sys.argv[1]; nsample = int(sys.argv[2]) if len(sys.argv) > 2 else 1500
M = 625; N = 125
raw = open(fn, "rb").read()
check(hashlib.sha256(raw).hexdigest() == "7c55f2cd0ce485fb6414e9b582e5d976fd806c4b5a4812224d029a07e4fbc7fb", "SHA-256 of the certificate")
lines = raw.decode().splitlines()
check(lines[0].split()[:4] == ["#", "field", "5", "3"], "header '# field 5 3'")
rels = []
for ln in lines:
    if not ln.strip() or ln.startswith("#"): continue
    c_, co_, fa_ = ln.split("|")
    c = int(c_)
    co = [tuple(int(v) for v in t.split(":")) for t in co_.split()]
    fa = [tuple(int(v) for v in t.split("^")) for t in fa_.split()]
    rels.append((c, co, fa))
check(len(rels) == 407525, "number of elements: %d" % len(rels))
check(all(-2 <= c <= 2 for c, _, _ in rels), "c in {-2, ..., 2}")
check(all(a in (-1, 1) for _, co, _ in rels for _, a in co), "a_i in {-1, 1} for the indices listed")
check(all(len(set(i for i, _ in co)) == len(co) and all(0 <= i < N for i, _ in co) for _, co, _ in rels), "indices distinct, in [0, 125)")
from collections import Counter
wc = Counter(len(co) for _, co, _ in rels)
check(set(wc) <= {4, 5, 6, 7}, "number of nonzero a_i: %s" % dict(sorted(wc.items())))

def order_mod(a, m):
    x, k = a % m, 1
    while x != 1: x = x * a % m; k += 1
    return k
def resdeg(q): return order_mod(pow(q, 4, M), M)
from flint import fmpz
allp = sorted(set(q for _, _, fa in rels for q, _ in fa))
check(all(fmpz(q).is_prime() for q in allp), "every factor is a prime number (%d distinct)" % len(allp))
rd = {q: (0 if q == 5 else resdeg(q)) for q in allp}
bad = [(q, e) for _, _, fa in rels for q, e in fa if q != 5 and rd[q] > 1 and e % rd[q]]
check(not bad, "non-split primes r != 5 occur with exponent divisible by the residue degree (violations: %d)" % len(bad))
T = sorted(q for q in allp if q != 5 and rd[q] == 1)
check(len(T) == 251373 and T[0] == 443 and T[-1] == 9999822499, "T: %d split primes, least %d, largest %d" % (len(T), T[0], T[-1]))
nonsplit = [q for q in allp if q != 5 and rd[q] > 1]
print("    non-split primes occurring: %d, largest %d, residue degrees %s" % (len(nonsplit), max(nonsplit) if nonsplit else 0, sorted(Counter(rd[q] for q in nonsplit).items())))
big = [sum(1 for q, _ in fa if q != 5 and rd[q] == 1 and q >= 10 ** 7) for _, _, fa in rels]
check(max(big) <= 3 and max(T) < 10 ** 10, "at most %d distinct split primes in [1e7, 1e10) per element; all split primes < 1e10" % max(big))
check(4789839557 not in set(allp), "4789839557 does not occur")
# split primes below 31620443 (own sieve)
lim = 31620443
s = np.ones(lim, dtype=bool); s[:2] = False
for i in range(2, math.isqrt(lim) + 1):
    if s[i]: s[i * i::i] = False
pr = np.nonzero(s)[0]
sp = [int(q) for q in pr if q != 5 and pow(int(q), 4, M) == 1]
Ts = set(T)
check(len(sp) == 15677 and all(q in Ts for q in sp), "T contains all %d split primes below 31620443" % len(sp))
check(31620443 not in Ts, "31620443 (a split prime) is not in T")
cnt7 = sum(1 for q in sp if q < 10 ** 7)
check(cnt7 == 5333, "in particular the %d split primes below 1e7" % cnt7)
# the two checksums of T
hdr = ("# field 5 3: split primes of T (step (a) of span_fast_n.py cert_all_b.txt, certificate sha256 "
       "7c55f2cd0ce485fb6414e9b582e5d976fd806c4b5a4812224d029a07e4fbc7fb); principal if step (c) passes\n")
ttxt = (hdr + "".join("%d\n" % q for q in T)).encode()
h1 = hashlib.sha256(ttxt).hexdigest()
h2 = hashlib.sha256(np.array(T, dtype=np.int64).tobytes()).hexdigest()
check(h1.startswith("d76f5cb77baec794"), "T.txt of the Actions run (header with 'cert_all_b.txt' + one prime per line): %s" % h1)
check(h2.startswith("e46857c68e72cd5e"), "T as int64 bytes (det_np_n.py's 'T sha256', also in CERT_README.md): %s" % h2)

# (2) sample with PARI
import cypari2
pari = cypari2.Pari(); pari.allocatemem(2 * 10 ** 9)
PHI625 = pari("polcyclo(625, x)")
H = [h for h in range(1, M) if pow(h, 4, M) == 1]
eta = []      # eta_i as a polynomial in x = zeta_625
for i in range(N):
    e = [0] * M
    for h in H: e[pow(2, i, M) * h % M] += 1
    eta.append(e)
def alpha_poly(c, co):
    v = [0] * M; v[0] += c
    for i, a in co:
        for k in range(M): v[k] += a * eta[i][k]
    return pari("Pol(%s, x)" % str(list(reversed(v))))
pari("rho(q, f) = my(g = ffprimroot(ffgen(q^f, 't)), z = g^((q^f - 1) / 625)); "
     "vector(125, i, my(s = 0); foreach([1, 182, 443, 624], h, s += z^(lift(Mod(2, 625)^(i - 1) * h))); "
     "if (poldegree(s.pol) > 0, error(\"not in F_q\")); lift(polcoef(s.pol, 0)) % q)");
RHO = pari("rho")
random.seed(2026)
idx = random.sample(range(len(rels)), nsample)
rho_cache = {}
nbad_norm = nbad_J = nq = 0
for t in idx:
    c, co, fa = rels[t]
    res = pari.polresultant(PHI625, alpha_poly(c, co))
    r4 = pari.sqrtnint(abs(res), 4)
    stated = 1
    for q, e in fa: stated *= q ** e
    if not (int(r4) ** 4 == abs(int(res)) and int(r4) == stated): nbad_norm += 1
    for q, k in fa:
        if q == 5 or rd[q] != 1: continue
        if q not in rho_cache:
            f = order_mod(q, M)
            rho_cache[q] = [int(v) for v in RHO(q, f)]
        R = rho_cache[q]; nq += 1
        J = sum(1 for j in range(N) if (c + sum(a * R[(i + j) % N] for i, a in co)) % q == 0)
        if J != k: nbad_J += 1
check(nbad_norm == 0, "sample of %d elements: norms recomputed with PARI agree with the factorizations (disagreements: %d)" % (nsample, nbad_norm))
check(nbad_J == 0, "sample: %d (element, split prime) pairs, number of conjugate prime ideals containing alpha = stated exponent (disagreements: %d)" % (nq, nbad_J))
print("\nNG count:", NG); sys.exit(1 if NG else 0)
