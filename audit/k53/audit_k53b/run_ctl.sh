#!/bin/bash
cd /home/claude/audit_k53b/src
for args in "191 5 3 300 11" "401 5 3 300 1" "941 5 3 300 16" "491 7 2 300 8" "71 7 2 300 1"; do
 for prog in span_test.py span_test_fast.py; do echo "== $prog $args"; timeout 1800 taskset -c 0 python3 -O $prog $args 2>&1 | tail -3; done
done
