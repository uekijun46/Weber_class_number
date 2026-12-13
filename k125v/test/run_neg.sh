#!/bin/sh
# certificate-level negative/positive tests: span_n.py (ref/) and span_fast_n.py on the same files
cd /home/claude/k125v/test
for t in N1 N2 N4 N5 N6 N7 N8 P2 N3_k27; do
  f=neg_k5_2/$t.txt
  taskset -c 0 python3 -O ../ref/span_n.py $f --rows 1000000,0 > neg_k5_2/ref_$t.out 2>&1; r1=$?
  taskset -c 0 python3 -O ../span_fast_n.py $f --rows 1000000,0 --mode both > neg_k5_2/fast_$t.out 2>&1; r2=$?
  echo "$t: span_n exit $r1: $(grep -h 'FAILED\|SPAN PASS\|^(a)' neg_k5_2/ref_$t.out | tr '\n' ' ' | cut -c1-150)"
  echo "$t: fast   exit $r2: $(grep -h 'FAILED\|SPAN PASS\|^(a)' neg_k5_2/fast_$t.out | tr '\n' ' ' | cut -c1-150)"
done
