#!/usr/bin/env python3
"""Audit of paper/k125.tex (task B): the last step of Proposition 3.8 recomputed from the residue files R0.txt, R1.txt
(branch k125-data; the same SHA-256 as the files of Actions run 47698608508), with code independent of det_np_n.py.

Each line of a residue file is "k l w v_1 ... v_100": l a prime, w of order 125 mod l, and v_i = det C(w^{u_i}) mod l for
the units u_1 < ... < u_100 modulo 125.  For each l we interpolate (own Lagrange interpolation over F_l) the coefficients of
det C modulo l, combine the first K primes by the CRT (symmetric residues), check the result against the remaining primes
of the file, and compute |Nm(det C)| = |Res(Phi_125, det C)| with PARI.  Then the number of digits and the gcd.
What this does not check: that the residues are the determinants of the matrices of the dump (this needs the dump, which is
not in the repository), and the coefficient bound sqrt(4U) (needs the matrix).  Agreement with the extra primes is a
consistency check, not a proof.
Run: python3 det_check.py R0.txt R1.txt
"""
import sys, hashlib
if hasattr(sys, "set_int_max_str_digits"): sys.set_int_max_str_digits(0)
from flint import fmpz, nmod_poly
NG = 0
def check(cond, msg):
    global NG
    print(("OK  " if cond else "NG  ") + msg, flush=True)
    if not cond: NG += 1

U = [k for k in range(1, 125) if k % 5]
def interp(l, w, vals):
    xs = [pow(w, k, l) for k in U]
    # Lagrange: P = sum v_i prod_{j != i} (X - x_j)/(x_i - x_j)
    full = nmod_poly([1], l)
    for x in xs: full *= nmod_poly([(-x) % l, 1], l)
    P = nmod_poly([0], l)
    for x, v in zip(xs, vals):
        q = full // nmod_poly([(-x) % l, 1], l)
        den = int(q(x))
        P += q * (v * pow(den, -1, l) % l)
    co = [int(c) for c in P.coeffs()]
    return co + [0] * (100 - len(co))

import cypari2
pari = cypari2.Pari()
expect = {"R0": (37, 16956, "8e7732b7d8b297fbe6219935c35fee18cff83528ff28ed43549181af6fb01711"),
          "R1": (46, 22268, "f27942c655efc948a868dddefde600f79e56231b2dfc405f136e4a989432a682")}
vals = []
for fn in sys.argv[1:3]:
    tag = "R0" if "R0" in fn else "R1"
    K, digits, sha = expect[tag]
    raw = open(fn, "rb").read()
    check(hashlib.sha256(raw).hexdigest() == sha, "%s: SHA-256 equals the one printed by Actions run 47698608508" % tag)
    rows = [ln.split() for ln in raw.decode().splitlines() if ln and not ln.startswith("#")]
    rows = [(int(r[0]), int(r[1]), int(r[2]), [int(v) for v in r[3:]]) for r in rows]
    check(all(len(v) == 100 for _, _, _, v in rows), "%s: %d lines with 100 values" % (tag, len(rows)))
    ok = all(fmpz(l).is_prime() and l % 125 == 1 and l < 2 ** 47 and pow(w, 125, l) == 1 and pow(w, 25, l) != 1 for _, l, w, _ in rows)
    check(ok, "%s: every l is a prime = 1 mod 125 below 2^47, w has order 125" % tag)
    check(len(set(l for _, l, _, _ in rows)) == len(rows), "%s: the primes l are distinct" % tag)
    co = [interp(l, w, v) for _, l, w, v in rows]
    mod = 1; cr = [0] * 100
    for (_, l, _, _), c in zip(rows[:K], co[:K]):
        new = []
        for a, b in zip(cr, c):
            # CRT of a mod `mod` and b mod l
            t = ((b - a) * pow(mod, -1, l)) % l
            new.append(a + mod * t)
        cr = new; mod *= l
    sym = [a if a <= mod // 2 else a - mod for a in cr]
    extra_ok = all(all((s - c) % l == 0 for s, c in zip(sym, cl)) for (_, l, _, _), cl in zip(rows[K:], co[K:]))
    check(len(rows) - K == 4 and extra_ok, "%s: coefficients from the first %d primes agree modulo the %d further primes" % (tag, K, len(rows) - K))
    mx = max(abs(a) for a in sym)
    print("    %s: largest coefficient %d bits, product of the %d primes %d bits" % (tag, mx.bit_length(), K, mod.bit_length()))
    d =pari("Pol(%s, x)" % str(list(reversed(sym))))
    nm = abs(int(pari.polresultant(pari("polcyclo(125, x)"), d)))
    check(len(str(nm)) == digits, "%s: |Nm det| has %d digits" % (tag, len(str(nm))))
    vals.append(nm)
import math
g = math.gcd(*vals)
check(g == 1, "gcd of the two values = %d" % g)
print("\nNG count:", NG); sys.exit(1 if NG else 0)
