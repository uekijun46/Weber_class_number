#!/bin/bash
# checkloop.sh p a b [p a b ...]: wait for regen/c{p}_{a}_{b}.txt to be finished (times.txt), compare its SHA-256
# with out{p}b/SHA256SUMS, then run ucheck.py on it (audit 2026-12-07)
cd "$(dirname "$0")"
while [ $# -ge 3 ]; do
  p=$1; a=$2; b=$3; shift 3
  f="c${p}_${a}_${b}.txt"
  until grep -q "^$f " regen/times.txt 2>/dev/null; do sleep 20; done
  h=$(sha256sum "regen/$f" | cut -d' ' -f1)
  r=$(awk -v f="$f" '$2 == f {print $1}' "../out${p}b/SHA256SUMS")
  if [ "$h" = "$r" ]; then echo "$f sha256 $h EQUAL to the record" >> regen/sha_compare.txt; else echo "$f sha256 $h DIFFERS from the record $r" >> regen/sha_compare.txt; fi
  t0=$(date +%s)
  python3 ucheck.py "$p" "$a" "$b" "regen/$f" maxfull:10000 > "regen/ucheck_${p}_${a}.txt" 2>&1
  echo "ucheck $f exit=$? seconds=$(( $(date +%s) - t0 ))" >> regen/times_check.txt
done
