#!/usr/bin/env python3
# Rows of fact (3) before step (a): reference span_n.relation_rows (and span_fast_n.relation_rows) vs the auditor's rows
# (PARI norms, other prime above q).  Requires: one unit x^t per prime q with mine = x^(-t) * reference, for every row.
import sys, os
sys.path.insert(0, "/home/claude/audit_k125v")
sys.path.insert(0, "/home/claude/weber_class_number/k125v/ref")
sys.path.insert(0, "/home/claude/weber_class_number/k125v")
import indep_span as I
import span_n, span_fast_n
from verify import K
from flint import fmpz_poly
def fail(m): raise SystemExit("CMP FAILED: " + m)
fn = sys.argv[1]
hd = open(fn).readline().split(); p, nn = int(hd[2]), int(hd[3])
F = I.Fld(p, nn); A = I.Ring(F); N = F.N
rels = I.read_cert(F, fn)
mine = []
Rq = {}
for c, coef, prod, spl in rels:
    if I.norm_K(F, c, coef) != prod: fail("norm (mine)")
    row = {}
    for q, k in spl:
        if q not in Rq: Rq[q] = I.periods_q(F, q)
        R = Rq[q]; J = [j for j in range(N) if (c + sum(a * R[(i + j) % N] for i, a in coef)) % q == 0]
        if len(J) != k: fail("J (mine)")
        e = sum((A.mono[j] for j in J), fmpz_poly([]))
        if e != 0: row[q] = e
    if row: mine.append(row)
FK = K(p, nn)
ref = span_n.relation_rows(FK, span_n.read_cert(FK, fn))
rf = span_fast_n.read_cert(FK, fn); span_fast_n.check_norms(FK, rf); fast = span_fast_n.relation_rows(FK, rf)
if not (len(mine) == len(ref) == len(fast)): fail("number of rows %d %d %d" % (len(mine), len(ref), len(fast)))
shift = {}
for a_, b_, c_ in zip(mine, ref, fast):
    if sorted(a_) != sorted(b_) or sorted(b_) != sorted(c_): fail("supports")
    for q in a_:
        if b_[q] != c_[q]: fail("fast != ref at %d" % q)
        if q not in shift:
            ts = [t for t in range(N) if (A.mono[t] * a_[q]) % A.Phi == b_[q]]
            if len(ts) != 1: fail("no unit at %d" % q)
            shift[q] = ts[0]
        elif (A.mono[shift[q]] * a_[q]) % A.Phi != b_[q]: fail("inconsistent unit at %d" % q)
print("ROWS OK: %d rows, %d split primes, %d entries; fast == ref exactly; mine = x^(-t_q) ref with one t_q per q (t_q != 0 for %d primes)"
      % (len(mine), len(shift), sum(len(r) for r in mine), sum(1 for t in shift.values() if t)))
