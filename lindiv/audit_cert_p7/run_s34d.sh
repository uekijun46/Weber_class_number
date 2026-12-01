#!/bin/bash
# s = 3, 4 on the files in descending order (second process; run_s.sh 3 4 34 goes in ascending order)
cd "$(dirname "$0")"
for lo in 9 8 7 6 5 4 3 2 1; do
  f=../out7c/c_${lo}000000_$((lo+1))000000.txt
  b=$(basename $f .txt)
  if [ -e out/c_s34_$b.txt ]; then break; fi
  timeout 6000 python3 c_units7.py auto $f 0 1 3 4 > out/c_s34d_$b.txt 2> out/c_s34d_$b.err
done
