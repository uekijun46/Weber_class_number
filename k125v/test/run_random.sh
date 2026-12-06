#!/bin/sh
cd /home/claude/k125v/test
for cfg in "5 3 20 --C 5 --exact" "5 3 10 --C 6 --B 50 --exact" "5 3 6 --C 16 --B 3" "5 3 4 --C 24 --B 1000 --core 8" "5 2 30 --C 8 --exact" "7 2 30 --C 8 --exact" "3 4 30 --C 8 --exact" "3 3 30 --C 10 --exact" "37 1 20 --C 10 --exact" "5 1 40 --C 6 --exact" "3 5 5 --C 6"; do
  echo "== $cfg"; OPENBLAS_NUM_THREADS=1 taskset -c 1 python3 -O test_random_prove.py $cfg 2>&1 | tail -3
done
echo done > RANDOM_DONE
