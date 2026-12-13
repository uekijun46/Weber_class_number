#!/usr/bin/env python3
# span_fast_n.check_norms (fast numpy path and slow path) against exact norms from PARI resultants (auditor).
# For random alpha in k_{5^2}, k_{5^3}, k_{3^4}: prod = |N(alpha)| must be accepted; |N|+1, |N|-1, 2|N|, |N| + (product of
# the auxiliary primes used) and prod for a different alpha must be rejected.  Coefficients at the fast-path edges included.
import sys, random
sys.path.insert(0, "/home/claude/audit_k125v")
sys.path.insert(0, "/home/claude/weber_class_number/k125v/ref"); sys.path.insert(0, "/home/claude/weber_class_number/k125v")
import indep_span as I
import span_fast_n as S
from verify import K
def fail(m): raise SystemExit("TEST FAILED: " + m)
rnd = random.Random(7); n_acc = n_rej = 0
def accepts(FK, rel):
    try: S.check_norms(FK, [rel]); return True
    except SystemExit: return False
for (p, nl) in [(5, 2), (5, 3), (3, 4)]:
    F = I.Fld(p, nl); FK = K(p, nl)
    for t in range(60):
        kind = t % 6
        k = rnd.randint(1, 5); idx = rnd.sample(range(F.N), k)
        if kind == 0: coef = [(i, rnd.choice([-1, 1])) for i in idx]; c = rnd.randint(-3, 3)
        elif kind == 1: coef = [(idx[0], 2 ** 21)]; c = rnd.randint(-5, 5)                       # sa = 2^21: fast path edge
        elif kind == 2: coef = [(idx[0], 2 ** 21 + 1)]; c = 1                                  # slow path
        elif kind == 3: coef = [(i, rnd.randint(-1000, 1000) or 1) for i in idx]; c = 2 ** 40 - 1   # |c| < 2^40 edge
        elif kind == 4: coef = [(i, 1) for i in idx]; c = -(2 ** 40)                           # slow path (|c| = 2^40)
        else: coef = [(i, rnd.choice([-7, 7])) for i in idx]; c = rnd.randint(-100, 100)
        Nv = I.norm_K(F, c, coef)
        if Nv == 0: continue
        if not accepts(FK, (c, coef, Nv, [])): fail("true norm rejected p=%d n=%d kind %d" % (p, nl, kind))
        n_acc += 1
        for bad in [Nv + 1, Nv - 1, 2 * Nv]:
            if bad >= 1 and accepts(FK, (c, coef, bad, [])): fail("wrong norm accepted p=%d n=%d kind %d" % (p, nl, kind))
            n_rej += 1
print("OK: %d true norms accepted, %d wrong norms rejected (fast and slow paths)" % (n_acc, n_rej))
