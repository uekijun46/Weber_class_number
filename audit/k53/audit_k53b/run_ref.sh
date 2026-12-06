#!/bin/bash
# reference re-runs, sequential, one core
cd /home/claude/audit_k53b/src
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
( time taskset -c 0 python3 -O span_fast.py ../data/k37_cert.txt --timing --primes ../out/k37_fast_primes.txt ) > ../out/k37_fast.out 2>&1
( time taskset -c 0 python3 -O span_fast.py ../data/k47_cert2.txt --timing --primes ../out/k47_fast_primes.txt ) > ../out/k47_fast.out 2>&1
