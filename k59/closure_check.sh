#!/bin/bash
# Criterion 2 / 3 of docs/k59_plan.md section 8 on the accumulated k_59 relations (search side only, not a proof).
#   bash k59/closure_check.sh TAG [TAG ...]      (from the repository root; TAGs of k59-data, e.g. r1 r2 r3)
# Fetches k59data/rels_TAG.pkl.gz from the branch k59-data, merges them without repeats (merge_dedupe.py), and runs
# k53pipe/closure.py --p 59 (large-prime 2-core, 2-core, span_export's set S, coverage of the 1,317 split primes < 1e6,
# excess = rows - primes), then builds the certificate with fexport.py and prints its excess.  Work files in ${WORK:-/tmp/claude-0/D/closure}.
set -euo pipefail
W=${WORK:-/tmp/claude-0/D/closure}; mkdir -p "$W"
git fetch -q origin +k59-data:refs/remotes/origin/k59-data
fs=()
for t in "$@"; do git show "origin/k59-data:k59data/rels_$t.pkl.gz" > "$W/rels_$t.pkl.gz"; fs+=("$W/rels_$t.pkl.gz"); done
python3 k59/merge_dedupe.py "$W/merged.pkl" "${fs[@]}"
python3 k53pipe/closure.py "$W/merged.pkl" --p 59 --LP 1e10 --NLP 3 --Y 1e6 --cov 1e6 --peel
# The certificate: fexport.py also drops the rows that fail its ideal check (for p = 59 many rows have a square of a prime
# ideal above the small split primes 53, 137; docs/k59_plan.md 14.4), then takes S again.  Its excess is the one that matters.
python3 k53pipe/fexport.py 59 "$W/cert.txt" "$W/merged.pkl" --stats
python3 - "$W/cert.txt" <<'PY'
import sys
P = set(); n = 0
for l in open(sys.argv[1]):
    if l.startswith('#'): continue
    n += 1
    for t in l.split('|')[2].split():
        q = int(t.split('^')[0])
        if q != 59: P.add(q)
M = 59 * 59; N = 10 ** 6
s = bytearray([1]) * N; s[0] = s[1] = 0
for i in range(2, int(N ** 0.5) + 1):
    if s[i]: s[i * i::i] = bytearray(len(s[i * i::i]))
sp = [q for q in range(N) if s[q] and q != 59 and pow(q, 58, M) == 1]
miss = [q for q in sp if q not in P]
print("certificate: rows %d, primes %d (excess %d); split primes < 1e6 occurring: %d of %d" % (n, len(P), n - len(P), len(sp) - len(miss), len(sp)))
PY
