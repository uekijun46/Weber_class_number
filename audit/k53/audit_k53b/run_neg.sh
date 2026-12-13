#!/bin/bash
while pgrep -f run_ref.sh > /dev/null; do sleep 20; done
cd /home/claude/audit_k53b/src
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for t in P3_beta_taubeta N6_conjugates N10_negate N8_drop691 N9_drop25; do
  ( time taskset -c 0 python3 -O span_fast.py ../neg/$t.txt --nogrh --primes ../out/neg_fast_$t.primes ) > ../out/neg_fast_$t.out 2>&1
done
( time taskset -c 0 python3 -O span_fast.py ../data/k37_cert.txt --units all --nogrh --primes ../out/k37_unitsall.primes ) > ../out/k37_unitsall.out 2>&1
for t in N6_conjugates N9_drop25 P3_beta_taubeta; do
  ( time taskset -c 0 python3 -O span.py ../neg/$t.txt --primes ../out/neg_span_$t.primes ) > ../out/neg_span_$t.out 2>&1
done
