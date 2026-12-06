#!/bin/sh
# yield / speed slices for k_{5^3} with span_search_c.py (one core, sequential)
cd /home/claude/k125/relations
export NORMS_SO=./norms_c.so
for Y in 1e6 1e7; do
 for wS in "5 10000" "6 5000" "7 2500" "8 1250"; do
  set -- $wS
  taskset -c 0 python3 span_search_c.py 5 3 $1 1:0 $Y 1e10 data/w$1_Y$Y.pkl --lp3 --rand $2 2>&1 | sed "s/^/Y=$Y /"
 done
done
