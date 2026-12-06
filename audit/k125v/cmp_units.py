#!/usr/bin/env python3
# Compare the auditor's state after (b) (indep_span.py --json) with span_fast_n.py --record: same T, same pivots count,
# same remaining columns and alive rows, and for every column q one unit x^t (t mod N) with mine = x^(-t) * theirs at every row.
import sys, json
from flint import fmpz_poly
def fail(m): raise SystemExit("CMP FAILED: " + m)
p, nn = int(sys.argv[3]), int(sys.argv[4])
mine = json.load(open(sys.argv[1])); theirs = json.load(open(sys.argv[2]))
N = p ** nn; m = p ** (nn - 1)
Phi = fmpz_poly([1 if k % m == 0 else 0 for k in range(N - m + 1)])
if mine["T"] != theirs["T"]: fail("T")
if mine["npiv"] != theirs["npiv"]: fail("npiv")
if mine["cols"] != theirs["cols"]: fail("cols")
mr = mine["rows"]; tr = theirs["rows_after_b"]
if sorted(mr) != sorted(tr): fail("alive rows differ")
mono = [fmpz_poly([0] * j + [1]) % Phi for j in range(N)]
shift = {}
for i in mr:
    if sorted(mr[i]) != sorted(tr[i]): fail("support of row %s" % i)
    for q in mr[i]:
        a = fmpz_poly(mr[i][q]); b = fmpz_poly(tr[i][q])
        if q in shift:
            if (mono[shift[q]] * a) % Phi != b: fail("row %s col %s: not the same unit" % (i, q))
        else:
            ts = [t for t in range(N) if (mono[t] * a) % Phi == b]
            if len(ts) != 1: fail("row %s col %s: no unit x^t relates the entries (%s)" % (i, q, ts))
            shift[q] = ts[0]
print("CMP OK: T %d, pivots %d, %d columns, %d rows, every entry equal up to one unit x^t per column (t != 0 for %d columns)"
      % (len(mine["T"]), mine["npiv"], len(mine["cols"]), len(mr), sum(1 for t in shift.values() if t)))
if "blocks" in mine and "all_blocks" in theirs:
    print("first set equal:", mine["blocks"][0] == theirs["all_blocks"][0], "; values mine", mine.get("values"), "theirs", theirs.get("values"))
