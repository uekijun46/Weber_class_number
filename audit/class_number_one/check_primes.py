# Audit of paper/class_number_one.tex: counts of prime numbers, recomputed with an own sieve (numpy), not with the repository's programs.
#   - split primes of k_m (q^(p-1) = 1 mod p^(n+1)) below the limits of the target
#   - Y_0 = least split prime above the limit (m = 31, 53, 59, 5^3) and least split prime outside T (m = 31, ..., 47; T read from the repository)
#   - primes l = 1 mod m below the limits of Table 5 (m = 53, 59, 5^3)
#   - primes below 2000 (10^5, 10^4) that are not split, by residue degree (numbers stated in the source notes)
# Usage: python3 check_primes.py [--big]     (--big also counts k_29 below 4e9, k_{3^4} below 3e10 and l = 1 mod 53, 59 up to 1e11, 8.1e10)
import sys, os, time
import numpy as np
from math import isqrt

bad = []
def check(name, got, want):
    ok = (got == want)
    print(("OK       " if ok else "MISMATCH ") + name + ": got " + str(got) + (", target/source has " + str(want) if not ok else ""), flush=True)
    if not ok: bad.append(name)

def small_primes(n):
    s = np.ones(n + 1, dtype=bool); s[:2] = False
    for i in range(2, isqrt(n) + 1):
        if s[i]: s[i * i::i] = False
    return np.nonzero(s)[0]

def primes_in_class(a, M, lo, hi, SP):
    """the primes q = a mod M with lo <= q < hi, as a sorted numpy array (int64); gcd(a, M) = 1, 0 < a < M"""
    k0 = max(0, -(-(lo - a) // M)); k1 = -(-(hi - a) // M)          # q = a + M k, k0 <= k < k1
    if k1 <= k0: return np.zeros(0, dtype=np.int64)
    K = k1 - k0; s = np.ones(K, dtype=bool)
    first = a + M * k0
    if first == 1: s[0] = False
    lim = isqrt(hi)
    for r in SP:
        r = int(r)
        if r > lim: break
        if M % r == 0: continue
        k = (-first * pow(M, -1, r)) % r                             # first + M k = 0 mod r
        if first + M * k == r: k += r                                # r itself is a prime
        s[k::r] = False
    return first + M * np.nonzero(s)[0].astype(np.int64)

def split_classes(p, n):
    M = p ** (n + 1)
    return M, [a for a in range(1, M) if a % p and pow(a, p - 1, M) == 1]

def split_primes(p, n, lo, hi, SP):
    M, H = split_classes(p, n)
    return np.sort(np.concatenate([primes_in_class(a, M, lo, hi, SP) for a in H]))

def count_split(p, n, lo, hi, SP):
    M, H = split_classes(p, n)
    return sum(len(primes_in_class(a, M, lo, hi, SP)) for a in H)

def res_degree(q, p, n):
    M = p ** (n + 1); x = pow(q, p - 1, M); f = 1
    while x != 1: x = pow(x, p, M); f *= p
    return f

def main():
    big = "--big" in sys.argv
    SP = small_primes(320000)
    root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")

    print("== split primes: Table 1, Proposition 4.4, proof of Proposition 5.6, and the source notes")
    t0 = time.time()
    s23 = split_primes(23, 1, 0, 5 * 10 ** 7, SP)
    check("k_23: split primes below 5e7", len(s23), 130425)
    check("k_23: split primes below 3e4", int((s23 < 30000).sum()), 150)
    s49 = split_primes(7, 2, 0, 22000001, SP)
    check("k_{7^2}: split primes <= 2.2e7", len(s49), 28381)
    check("k_{7^2}: least split primes", [int(x) for x in s49[:4]], [19, 1373, 1697, 1733])
    s29 = split_primes(29, 1, 0, 10 ** 5, SP)
    check("k_29: split primes below 1e5", len(s29), 327)
    check("k_29: least split primes", [int(x) for x in s29[:4]], [41, 137, 467, 571])
    s81 = split_primes(3, 4, 0, 10 ** 7, SP)
    check("k_{3^4}: split primes below 1e7", len(s81), 8160)
    check("k_{3^4}: least split primes", [int(x) for x in s81[:4]], [487, 971, 1459, 2917])
    check("8160 + 16041617", 8160 + 16041617, 16049777)
    check("327 + 6548934", 327 + 6548934, 6549261)
    check("29834 + 1", 29834 + 1, 29835)

    LIM = {31: 10 ** 6, 53: 10 ** 6, 59: 10 ** 6}
    CNT = {31: 2498, 53: 1457, 59: 1317}
    Y0 = {31: 1000849, 53: 1000003, 59: 1001023}
    SPL = {}
    for p in (31, 37, 41, 43, 47, 53, 59):
        SPL[p] = split_primes(p, 1, 0, 2 * 10 ** 6, SP)
    for p in (31, 53, 59):
        s = SPL[p]
        check("k_%d: split primes below 1e6" % p, int((s < 10 ** 6).sum()), CNT[p])
        check("k_%d: least split prime above 1e6 (Y_0)" % p, int(s[s > 10 ** 6][0]), Y0[p])
    check("k_31: least split primes", [int(x) for x in SPL[31][:3]], [229, 439, 521])
    check("k_53: least split primes", [int(x) for x in SPL[53][:3]], [521, 1009, 1153])
    check("k_59: least split primes", [int(x) for x in SPL[59][:2]], [53, 137])
    s125 = split_primes(5, 3, 0, 4 * 10 ** 7, SP)
    check("k_{5^3}: split primes below 1e6", int((s125 < 10 ** 6).sum()), 619)
    check("k_{5^3}: split primes below 1e7", int((s125 < 10 ** 7).sum()), 5333)
    check("k_{5^3}: split primes below 31620443", int((s125 < 31620443).sum()), 15677)
    check("k_{5^3}: least split prime above 1e7 (Y_0)", int(s125[s125 > 10 ** 7][0]), 10002943)
    check("k_{5^3}: least split primes", [int(x) for x in s125[:3]], [443, 1249, 1693])
    check("k_{5^3}: 31620443 is a split prime", bool((s125 == 31620443).any()), True)
    print("   time %.0f s" % (time.time() - t0))

    print("== the sets T of m = 31, ..., 47 (files of the repository) and Y = least split prime outside T (Table 2, Table 4)")
    TF = {31: ("first_layers/k31_1/span_primes.txt", 2498, 1000849), 37: ("relations/k37_1/span_primes.txt", 3832, 347609),
          41: ("relations/k41_1/span_primes.txt", 4434, 597133), 43: ("relations/k43_1/span_primes.txt", 3528, 359129),
          47: ("relations/k47_1/span_primes2.txt", 9154, 1000793)}
    B6 = {37: 2049, 41: 1865, 43: 1832, 47: 1671}
    for p, (fn, nT, Y) in TF.items():
        path = os.path.join(root, fn)
        if not os.path.exists(path):
            print("   (file %s not found, skipped)" % fn); continue
        T = set()
        for line in open(path):
            if line.startswith("#"): continue                              # the first line is a heading
            for w in line.replace(",", " ").split():
                if w.isdigit(): T.add(int(w))
        check("k_%d: |T| in %s" % (p, fn), len(T), nT)
        check("k_%d: every element of T is a split prime" % p, all(q != p and pow(q, p - 1, p * p) == 1 for q in T), True)
        s = SPL[p]
        out = [int(q) for q in s if int(q) not in T]
        check("k_%d: least split prime outside T" % p, out[0], Y)
        if p in B6: check("k_%d: elements of T below 1e6 (source table)" % p, sum(1 for q in T if q < 10 ** 6), B6[p])
    check("k_47: number of split primes below 1e6 = 1671 (T contains all of them)", int((SPL[47] < 10 ** 6).sum()), 1671)

    print("== primes that are not split, by residue degree (numbers in the proofs of the source notes)")
    P2000 = [int(q) for q in SP if q < 2000]
    for p, want in ((53, 297), (59, 299)):
        check("k_%d: inert primes below 2000" % p, sum(1 for q in P2000 if q != p and pow(q, p - 1, p * p) != 1), want)
    for p in (31, 37, 41, 43, 47):
        print("   k_%d: inert primes below 2000: %d" % (p, sum(1 for q in P2000 if q != p and pow(q, p - 1, p * p) != 1)))
    check("k_{5^3}: primes below 1e5 of residue degree 5", sum(1 for q in SP if q < 10 ** 5 and q != 5 and res_degree(int(q), 5, 3) == 5), 297)
    check("k_{5^3}: primes below 1e4 of residue degree 25", sum(1 for q in SP if q < 10 ** 4 and q != 5 and res_degree(int(q), 5, 3) == 25), 199)
    check("k_{5^3}: primes below 2000 of residue degree 125", sum(1 for q in P2000 if q != 5 and res_degree(q, 5, 3) == 125), 244)
    # every prime ideal of norm < Y_0 is in the set P of the proof of Proposition 5.6
    check("first layers: 2^31 > the largest Y_0 (no inert prime ideal has norm below Y_0)", 2 ** 31 > 1001023, True)
    check("k_{5^3}: q^5 < 10002943 implies q < 1e5, and 2^25 > 10002943", (26 ** 5 > 10002943) and (2 ** 25 > 10002943), True)

    print("== primes l = 1 mod m (Table 5)")
    t0 = time.time()
    a = primes_in_class(1, 250, 0, 10 ** 10, SP)             # l = 1 mod 125, l odd
    check("m=5^3: l = 1 mod 125 below 1e8", int((a < 10 ** 8).sum()), 57641)
    check("m=5^3: l = 1 mod 125 in [1e8, 1e10)", int((a >= 10 ** 8).sum()), 4492313)
    check("m=5^3: total", len(a), 4549954)
    del a
    print("   time %.0f s" % (time.time() - t0))
    if big:
        t0 = time.time()
        check("m=59: l = 1 mod 59 below 8.1e10", len(primes_in_class(1, 118, 0, 81 * 10 ** 9, SP)), 58012365)
        print("   time %.0f s" % (time.time() - t0)); t0 = time.time()
        check("m=53: l = 1 mod 53 below 1e11", len(primes_in_class(1, 106, 0, 10 ** 11, SP)), 79192515)
        print("   time %.0f s" % (time.time() - t0)); t0 = time.time()
        check("k_29: split primes below 4e9", count_split(29, 1, 0, 4 * 10 ** 9, SP), 6549261)
        print("   time %.0f s" % (time.time() - t0)); t0 = time.time()
        check("k_{3^4}: split primes below 3e10", count_split(3, 4, 0, 3 * 10 ** 10, SP), 16049777)
        print("   time %.0f s" % (time.time() - t0))
    else:
        print("   (the counts above 1e9 are skipped without --big)")

    print()
    print("failed checks:", bad if bad else "none")
    sys.exit(1 if bad else 0)

if __name__ == "__main__":
    main()
