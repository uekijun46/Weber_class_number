#!/bin/bash
# regeneration of short intervals with the author's cert_gen.py and comparison with the lines of out7c/c_*.txt
cd "$(dirname "$0")"
intervals=$(python3 - <<'P'
import random
rng = random.Random(27182818)
iv = [(a, a + 300) for a in sorted(rng.randrange(10**6, 10**7 - 300) for _ in range(8))]
iv += [(1474600, 1474700), (1990900, 1990960), (1189200, 1189260), (3523560, 3523600), (8336340, 8336380), (1999900, 2000000), (2000000, 2000100), (1999900, 2000100)]
print(" ".join(f"{a}:{b}" for a, b in iv))
P
)
tot=0; bad=0
for iv in $intervals; do
  a=${iv%:*}; b=${iv#*:}
  (cd .. && timeout 900 python3 cert_gen.py 7 $a $b) > tmp/regen_${a}_${b}.txt
  st=$?
  cat ../out7c/c_[1-9]*0.txt | awk -v a=$a -v b=$b '$1>=a && $1<b' > tmp/orig_${a}_${b}.txt
  n=$(wc -l < tmp/regen_${a}_${b}.txt)
  if cmp -s tmp/regen_${a}_${b}.txt tmp/orig_${a}_${b}.txt; then r=identical; else r=DIFFERENT; bad=$((bad+1)); fi
  echo "[$a,$b): exit $st, lines $n, max s $(awk '{if($2>m)m=$2}END{print m}' tmp/regen_${a}_${b}.txt), $r"
  tot=$((tot+n))
done
cat tmp/regen_1999900_2000000.txt tmp/regen_2000000_2000100.txt | cmp -s - tmp/regen_1999900_2000100.txt && echo "two halves joined = one run: identical"
echo "lines regenerated $tot (the last three intervals overlap), intervals that differ $bad"
