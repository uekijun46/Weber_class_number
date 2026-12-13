#!/bin/sh
cd /home/claude/k125/relations
export NORMS_SO=./norms_c.so
for Y in 1e6 1e7; do
 for wS in "6 40000" "7 20000" "8 10000"; do
  set -- $wS
  taskset -c 0 python3 span_search_c.py 5 3 $1 1:1 $Y 1e10 data/w$1_Y${Y}_b.pkl --lp3 --rand $2 2>&1 | sed "s/^/Y=$Y /"
 done
done
