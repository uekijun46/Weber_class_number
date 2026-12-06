#!/bin/sh
cd /home/claude/k125v/test/search27
export NORMS_SO=/home/claude/k125v/ref/norms_c.so
for w in 2 3 4 5 6; do
  taskset -c 1 python3 /home/claude/k125v/ref/span_search_c.py 3 3 $w 1:0 1e6 1e9 w${w}.pkl > w$w.log 2>&1
done
echo done > DONE
