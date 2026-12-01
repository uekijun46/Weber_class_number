#!/bin/bash
# usage: run_s.sh smin smax tag : all lines with smin <= s <= smax of the nine files (BSGS + FLINT gcd)
cd "$(dirname "$0")"
for f in ../out7c/c_[1-9]*0.txt; do
  b=$(basename $f .txt)
  timeout 6000 python3 c_units7.py auto $f 0 1 $1 $2 > out/c_s$3_$b.txt 2> out/c_s$3_$b.err
done
