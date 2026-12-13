#!/bin/bash
# Criterion 2 / 3 of docs/k59_plan.md section 8 on the accumulated k_59 relations (search side only, not a proof).
#   bash k59/closure_check.sh TAG [TAG ...]      (from the repository root; TAGs of k59-data, e.g. r1 r2 r3)
# Fetches k59data/rels_TAG.pkl.gz from the branch k59-data, merges them without repeats (merge_dedupe.py), and runs
# k53pipe/closure.py --p 59 (large-prime 2-core, 2-core, span_export's set S, coverage of the 1,317 split primes < 1e6,
# excess = rows - primes).  Work files in ${WORK:-/tmp/claude-0/D/closure}.
set -euo pipefail
W=${WORK:-/tmp/claude-0/D/closure}; mkdir -p "$W"
git fetch -q origin +k59-data:refs/remotes/origin/k59-data
fs=()
for t in "$@"; do git show "origin/k59-data:k59data/rels_$t.pkl.gz" > "$W/rels_$t.pkl.gz"; fs+=("$W/rels_$t.pkl.gz"); done
python3 k59/merge_dedupe.py "$W/merged.pkl" "${fs[@]}"
python3 k53pipe/closure.py "$W/merged.pkl" --p 59 --LP 1e10 --NLP 3 --Y 1e6 --cov 1e6 --peel
