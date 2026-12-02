#!/bin/bash
# Audit: regenerate short intervals with the author's generator (default search = version 2) and compare with the
# lines of the files, with LINDIV_PROCS = 1 and 2.   usage: h_regen.sh PROCS lo hi [lo hi ...]
# Nothing is written outside audit_big/tmp.
set -u
procs=$1; shift
cd "$(dirname "$0")/.."
tot=0; diff=0
while [ $# -ge 2 ]; do
  lo=$1; hi=$2; shift 2
  t0=$(date +%s)
  LINDIV_PROCS=$procs timeout 1500 python3 cert_gen.py 7 "$lo" "$hi" > "audit_big/tmp/regen_${procs}_${lo}_${hi}.txt"
  st=$?
  awk -v a="$lo" -v b="$hi" '$1 >= a && $1 < b' out7d/c_*.txt > "audit_big/tmp/want_${lo}_${hi}.txt"
  n=$(wc -l < "audit_big/tmp/want_${lo}_${hi}.txt")
  if cmp -s "audit_big/tmp/regen_${procs}_${lo}_${hi}.txt" "audit_big/tmp/want_${lo}_${hi}.txt" && [ "$st" = 0 ]; then r=identical; else r=DIFFERENT; diff=$((diff + 1)); fi
  tot=$((tot + n))
  echo "LINDIV_PROCS=$procs [$lo,$hi): $n lines, exit $st, $r, s values: $(awk '{print $2}' "audit_big/tmp/want_${lo}_${hi}.txt" | sort -n | uniq -c | awk '{printf "%s:%s ", $2, $1}'), $(( $(date +%s) - t0 )) s"
done
echo "LINDIV_PROCS=$procs: lines $tot, intervals that differ: $diff"
