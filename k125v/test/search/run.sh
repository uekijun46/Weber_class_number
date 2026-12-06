#!/bin/sh
cd /home/claude/k125v/test/search
export NORMS_SO=/home/claude/k125v/ref/norms_c.so
for w in 2 3 4; do
  taskset -c 1 python3 /home/claude/k125v/ref/span_search_c.py 5 3 $w 1:0 1e7 1e10 w${w}.pkl --lp3 > w$w.log 2>&1
done
echo done > DONE
