#!/usr/bin/env python3
"""Collects the one-line summaries written by cert_check.py --summary (p = 5, 7) or check_complete3.py --summary
(p = 11, 13) for consecutive intervals.
Checks: same p everywhere, every interval PASS, the intervals tile [lo, hi) exactly (no gap, no overlap).
Prints the totals; the last line is PASS or FAIL and the exit status is 0 only for PASS.
This is bookkeeping only: it reads the summaries, not the certificates (it does not detect a summary that was
edited, and PASS here means no more than PASS of cert_check.py or check_complete3.py for every interval; see there for what that
does not include).
usage: cert_collect.py p lo hi summary-file...
"""
import sys

p, lo, hi = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
rows = []
ok = True
for fn in sys.argv[4:]:
    for ln in open(fn):
        t = ln.split()
        if not t:
            continue
        if len(t) != 12 or t[11] not in ("PASS", "FAIL") or not all(x.isdigit() for x in t[:11]):
            print("unreadable summary:", fn); ok = False; continue
        rows.append(tuple(int(x) for x in t[:11]) + (t[11],))
rows.sort(key=lambda r: r[1])
pos = lo
for r in rows:
    if r[0] != p or r[11] != "PASS":
        print("not PASS or wrong p:", r); ok = False
    if r[1] != pos:
        print(f"gap or overlap at {pos}: next interval starts at {r[1]}"); ok = False
    pos = r[2]
if pos != hi:
    print(f"the intervals end at {pos}, expected {hi}"); ok = False
print(f"p={p}, [{lo},{hi}): intervals {len(rows)}, primes {sum(r[3] for r in rows)}, layers below the old bound {sum(r[4] for r in rows)}, "
      f"layers with a unit certificate {sum(r[5] for r in rows)}, configurations {sum(r[6] for r in rows)}, "
      f"exceptional entries {sum(r[7] for r in rows)}, max n_c {max((r[8] for r in rows), default=0)}, max bits of R {max((r[9] for r in rows), default=0)}, "
      f"primes that need Theorem 1' {sum(r[10] for r in rows)}")
print("PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
