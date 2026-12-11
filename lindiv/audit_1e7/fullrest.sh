#!/bin/bash
# fullrest.sh p: every layer of every line that ucheck.py checked only partly (maxfull), s = 4 lines first,
# then s = 5 lines (audit 2026-12-07).  Output fullrest{p}_raw.txt
cd "$(dirname "$0")"
p=$1
# wait until every ucheck output of this p has its RESULT line
for f in regen/ucheck_${p}_*.txt; do until grep -q '^RESULT' "$f"; do sleep 20; done; done
grep -h '^   partial:' regen/ucheck_${p}_*.txt | awk '{print $2, $5}' | sort -k2,2n -k1,1n > fullrest${p}_list.txt
: > fullrest${p}_raw.txt
while read ell s; do
  grep -h "^$ell " regen/c${p}_*.txt > fullrest${p}_line.txt
  top=$(awk '{print $4}' fullrest${p}_line.txt)
  python3 bigspot.py "$p" fullrest${p}_line.txt $(seq -s, 1 $((top - 1))) 2>&1 | grep -v "^completeness\|^part (0, 1): lines 0\|^lines with only\|^RESULT NOT OK" >> fullrest${p}_raw.txt
done < fullrest${p}_list.txt
echo DONE >> fullrest${p}_raw.txt
