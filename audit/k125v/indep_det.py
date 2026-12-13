#!/usr/bin/env python3
# Auditor's independent |Nm det C| for set b of a span_fast_n dump: own reading of the npz, own coefficient bound from the
# complex embeddings (acb_poly multipoint evaluation, arb balls), d = det C modulo INERT primes l (PARI matdet over
# F_l[x]/(Phi_N) = F_{l^phi}), CRT per coefficient, one extra inert prime as a check, |Nm d| = |polresultant(Phi_N, d)|.
#   python3 indep_det.py DUMP b [OUT]
import sys, json, math, time
if hasattr(sys, "set_int_max_str_digits"): sys.set_int_max_str_digits(0)
import numpy as np, cypari2
from flint import acb, arb, acb_poly, ctx
pari = cypari2.Pari(); pari.allocatemem(3 * 10**9)
def fail(m): raise SystemExit("AUDIT FAILED: " + m)
def need(c, m):
    if not c: fail(m)
fn, b = sys.argv[1], int(sys.argv[2])
z = np.load(fn, allow_pickle=False); meta = json.loads(str(z["meta"]))
p, nl = int(meta["p"]), int(meta["n"]); N = p ** nl; m = p ** (nl - 1); ph = (p - 1) * m
cols = z["cols"].tolist(); n = len(cols); rowid = z["rowid"].tolist(); rptr = z["rptr"].tolist(); ecol = z["ecol"].tolist()
if "coef" in z.files: coef = [[int(v) for v in r] for r in z["coef"].tolist()]
else: coef = [[int(v) for v in s.split(",")] for s in z["coef_str"].tolist()]
blk = z["blocks"].tolist()[b]; need(len(blk) == n and len(set(blk)) == n, "set")
pos = {i: t for t, i in enumerate(rowid)}
mat = [[None] * n for _ in range(n)]
for r, i in enumerate(blk):
    t = pos[i]
    for e in range(rptr[t], rptr[t + 1]):
        need(mat[r][ecol[e]] is None, "repeated"); need(len(coef[e]) == ph, "length"); mat[r][ecol[e]] = coef[e]
t0 = time.time()
# bound
ctx.prec = 128
us = [k for k in range(1, N) if k % p]
zs = [acb(arb(2 * k) / N).exp_pi_i() for k in us]
rowsum = [[arb(0)] * len(us) for _ in range(n)]
for r in range(n):
    acc = [arb(0)] * len(us)
    for c in range(n):
        if mat[r][c] is None: continue
        P_ = acb_poly(mat[r][c]); vals = [P_(x) for x in zs]          # single-point (Horner): the multipoint evaluate() is far less precise
        acc = [a + abs(v) ** 2 for a, v in zip(acc, vals)]
    rowsum[r] = acc
tot = arb(0)
for k in range(len(us)):
    pr = arb(1)
    for r in range(n): pr *= rowsum[r][k]
    tot += pr
S = (tot / m).upper()
need(S.is_finite(), "bound not finite")
B = math.isqrt(int(S.floor().unique_fmpz()) + 1) + 1          # |c_a| <= sqrt(sum c^2) <= sqrt(Tr(d conj d)/m) < B
print("own bound: %d bits (%.1f s)" % (B.bit_length(), time.time() - t0), flush=True)
PhiN = pari.polcyclo(N, 'x')
def inert(start):
    l = start
    while True:
        l -= 1
        if l % p and int(pari.znorder(pari.Mod(l, p * p))) == p * (p - 1) and pari.isprime(l): yield l
def det_mod(l):
    P = pari.Mod(1, l) * PhiN; need(bool(pari.polisirreducible(P)), "irreducible")
    tt = pari.ffgen(P, 'x'); zero = 0 * tt
    ent = []
    for r in range(n):
        for c in range(n):
            e = mat[r][c]
            ent.append(zero if e is None else pari.subst(pari.Pol(list(reversed(e)), 'x'), 'x', tt))
    d = pari.matdet(pari.matrix(n, n, ent))
    pol = pari("(a)->a.pol")(d)
    return [int(pari.lift(pari.polcoef(pol, a, 'x'))) % l for a in range(ph)]
gen = inert(2 ** 62); mod = 1; res = [0] * ph; k = 0
while mod <= 2 * B:
    l = next(gen); co = det_mod(l); k += 1
    res = [r + mod * ((c - r) * pow(mod, -1, l) % l) for r, c in zip(res, co)]; mod *= l
res = [r - mod if r > mod // 2 else r for r in res]
need(all(abs(r) <= B for r in res), "above own bound")
l = next(gen); need([r % l for r in res] == det_mod(l), "check prime disagrees")
Dv = abs(int(pari.polresultant(PhiN, pari.Pol(list(reversed(res)), 'x')))) if any(res) else 0
print("set %d: n %d, %d inert primes (62 bits) + 1 check, max |c_a| %d bits, |Nm det| %s (%.1f s)" % (b, n, k, max(abs(r) for r in res).bit_length(), ("has %d digits" % len(str(Dv))) if Dv > 10**20 else Dv, time.time() - t0))
if len(sys.argv) > 3: open(sys.argv[3], "w").write("%d\n%s\n" % (Dv, " ".join(map(str, res))))
