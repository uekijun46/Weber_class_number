#!/bin/bash
# regenerate intervals locally: regen.sh p a b [p a b ...]  (sequential)
cd "$(dirname "$0")/.."
while [ $# -ge 3 ]; do
  p=$1; a=$2; b=$3; shift 3
  t0=$(date +%s)
  python3 units3.py "$p" "$a" "$b" 0 1 > "audit_1e7/regen/c${p}_${a}_${b}.txt"
  echo "c${p}_${a}_${b}.txt exit=$? seconds=$(( $(date +%s) - t0 ))" >> audit_1e7/regen/times.txt
done
