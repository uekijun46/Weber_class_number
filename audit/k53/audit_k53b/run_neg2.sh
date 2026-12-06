#!/bin/bash
cd /home/claude/audit_k53b/out
until [ -f k37_unitsall.out ] && grep -q "^real" k37_unitsall.out; do sleep 10; done
pkill -f run_neg.sh; sleep 1; pkill -f "span.py ../neg/N6_conjugates"; sleep 2
rm -f neg_span_N6_conjugates.out
cd /home/claude/audit_k53b/src
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for t in N8_drop691 N9_drop25; do
  ( time taskset -c 0 python3 -O span.py ../neg/$t.txt --primes ../out/neg_span_$t.primes ) > ../out/neg_span_$t.out 2>&1
done
