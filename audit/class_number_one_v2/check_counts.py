"""Counts of split primes, Y_0, and counts of primes l = 1 (mod m), with an own progression sieve
(apsieve.c).  Independent of the repository programs.  Checks are printed, not asserted."""
import subprocess, sys, os

HERE = os.path.dirname(os.path.abspath(__file__))
SIEVE = os.path.join(HERE, 'apsieve')


def H_res(p, n):
    """Residues mod M = p^(n+1) of the subgroup of order p-1 (x^(p-1) = 1 mod M)."""
    M = p ** (n + 1)
    return M, [x for x in range(1, M) if pow(x, p - 1, M) == 1]


def run(lo, hi, mod, res):
    out = subprocess.run([SIEVE, str(lo), str(hi), str(mod)] + [str(r) for r in res],
                         capture_output=True, text=True, check=True).stdout.split()
    return int(out[0]), int(out[1])


def line(label, got, claim):
    print(f"{label}: computed {got}, note {claim}: {'OK' if got == claim else 'MISMATCH'}")


fields = {23: (23, 1), 29: (29, 1), 31: (31, 1), 37: (37, 1), 41: (41, 1), 43: (43, 1), 47: (47, 1),
          49: (7, 2), 53: (53, 1), 59: (59, 1), 81: (3, 4), 125: (5, 3)}

def split_count(m, lo, hi):
    p, n = fields[m]
    M, res = H_res(p, n)
    c, least = run(lo, hi, M, res)
    # exclude q = p (p is never = 1 mod p): residues are units, so nothing to do
    return c, least

tasks = [
    ("k23 split q < 5e7", 23, 0, 5 * 10**7, 130425),
    ("k23 split q < 3e4", 23, 0, 3 * 10**4, 150),
    ("k29 split q < 1e5", 29, 0, 10**5, 327),
    ("k29 split q < 4e9", 29, 0, 4 * 10**9, 6549261),
    ("k49 split q <= 2.2e7", 49, 0, 22 * 10**6 + 1, 28381),
    ("k81 split q < 1e7", 81, 0, 10**7, 8160),
    ("k81 split q < 3e10", 81, 0, 3 * 10**10, 16049777),
    ("k31 split q < 1e6", 31, 0, 10**6, 2498),
    ("k53 split q < 1e6", 53, 0, 10**6, 1457),
    ("k59 split q < 1e6", 59, 0, 10**6, 1317),
    ("k125 split q < 1e7", 125, 0, 10**7, 5333),
    ("k125 split q < 31620443", 125, 0, 31620443, 15677),
]
for label, m, lo, hi, claim in tasks:
    c, _ = split_count(m, lo, hi)
    line(label, c, claim)

# Y_0: least split prime >= threshold
for label, m, lo, claim in [("Y0 k31 (least split >= 1e6)", 31, 10**6, 1000849),
                            ("Y0 k53", 53, 10**6, 1000003), ("Y0 k59", 59, 10**6, 1001023),
                            ("Y0 k125 (least split >= 1e7)", 125, 10**7, 10002943)]:
    _, least = split_count(m, lo, lo + 10**6)
    line(label, least, claim)
# Y values of Table 2 for 37..47 are split primes?
for m, Y in [(37, 347609), (41, 597133), (43, 359129), (47, 1000793)]:
    p, n = fields[m]
    print(f"Y = {Y} for m = {m}: split prime? {pow(Y, p - 1, p * p) == 1 and all(Y % d for d in range(2, int(Y**0.5) + 1))}")

# primes l = 1 mod m
for label, lo, hi, mod, claim in [("l = 1 mod 53, l < 1e11", 0, 10**11, 53, 79192515),
                                  ("l = 1 mod 59, l < 8.1e10", 0, 81 * 10**9, 59, 58012365),
                                  ("l = 1 mod 125, l < 1e10", 0, 10**10, 125, 4549954),
                                  ("l = 1 mod 125, l < 1e8", 0, 10**8, 125, 57641)]:
    c, _ = run(lo, hi, mod, [1])
    line(label, c, claim)
