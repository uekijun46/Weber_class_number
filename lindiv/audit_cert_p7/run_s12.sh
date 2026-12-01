#!/bin/bash
# s <= 2: all lines of the nine files (residue form)
cd "$(dirname "$0")"
for f in ../out7c/c_[1-9]*0.txt; do
  b=$(basename $f .txt)
  timeout 3000 python3 c_units7.py auto $f 0 1 1 2 > out/c_s12_$b.txt 2> out/c_s12_$b.err
done
