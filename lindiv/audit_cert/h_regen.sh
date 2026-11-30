#!/bin/bash
# Audit, part h: regenerate short intervals with cert_gen.py and compare with the lines of the files.
# Intervals: 6 chosen with the auditor's seed (length 400), plus intervals around lines with an exceptional layer,
# plus one interval made in two pieces.  usage: h_regen.sh   (from lindiv/audit_cert)
set -u
cd "$(dirname "$0")"
mkdir -p tmp/regen
ivs=$(python3 -c "
import random
r = random.Random(27182818)
print(' '.join(f'{a}:{a+400}' for a in sorted(r.randrange(10**6, 10**7 - 400) for _ in range(6))))")
ivs="$ivs 1070000:1070030 1213940:1213960 9940740:9940760 3581240:3581260 1999900:2000100"
tot=0; bad=0
for iv in $ivs; do
  a=${iv%:*}; b=${iv#*:}
  (cd .. && timeout 900 python3 cert_gen.py 5 $a $b) > tmp/regen/gen_${a}_${b}.txt; st=$?
  awk -v a=$a -v b=$b '$1 >= a && $1 < b' ../out5c/c_*.txt > tmp/regen/file_${a}_${b}.txt
  n=$(wc -l < tmp/regen/file_${a}_${b}.txt); tot=$((tot + n))
  if [ $st -eq 0 ] && cmp -s tmp/regen/gen_${a}_${b}.txt tmp/regen/file_${a}_${b}.txt; then echo "[$a,$b): $n lines, identical"; else echo "[$a,$b): $n lines, DIFFERENT (exit $st)"; bad=$((bad + 1)); fi
done
# an interval made in two pieces and concatenated (also crosses the boundary of two files)
(cd .. && python3 cert_gen.py 5 1999900 2000000 && python3 cert_gen.py 5 2000000 2000100) > tmp/regen/two_pieces.txt
cmp -s tmp/regen/two_pieces.txt tmp/regen/gen_1999900_2000100.txt && echo "two pieces [1999900,2000000) + [2000000,2000100): identical to one run" || { echo "two pieces: DIFFERENT"; bad=$((bad + 1)); }
echo "lines regenerated: $tot; intervals that differ: $bad"
