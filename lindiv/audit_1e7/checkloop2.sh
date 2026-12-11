#!/bin/bash
# checkloop2.sh p a b: wait for regen/c{p}_{a}_{b}.txt (times.txt), compare its SHA-256 with out{p}b/SHA256SUMS,
# then run ucheck.py on it in two halves (part:0:2, part:1:2), one after the other (audit 2026-12-07)
cd "$(dirname "$0")"
p=$1; a=$2; b=$3
f="c${p}_${a}_${b}.txt"
until grep -q "^$f " regen/times.txt 2>/dev/null; do sleep 20; done
h=$(sha256sum "regen/$f" | cut -d' ' -f1)
r=$(awk -v f="$f" '$2 == f {print $1}' "../out${p}b/SHA256SUMS")
if [ "$h" = "$r" ]; then echo "$f sha256 $h EQUAL to the record" >> regen/sha_compare.txt; else echo "$f sha256 $h DIFFERS from the record $r" >> regen/sha_compare.txt; fi
for i in 0 1; do
  python3 ucheck.py "$p" "$a" "$b" "regen/$f" maxfull:10000 "part:$i:2" > "regen/ucheck_${p}_${a}_part$i.txt" 2>&1
done
