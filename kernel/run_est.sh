#!/bin/bash
cd /home/claude/kernel
run() { tag=$1; shift; f="out_est_$(echo $tag | tr '^' 'p' | tr '@' '_').txt"
  python3 polyopt.py $tag "$@" 2>&1 | grep -v Warning | grep -v "^ *return\|B.append\|K = \|V\[i, j\]" | cut -c1-900 > $f; }
export STEP_LP=128 STEP_CHECK=512
run 2^8@1e6 0 1 2
run 5^3@1e7 0 1 2 4
run 53@1e6 0 1 2 4
run 2^8@1e7 0 1 2
run 2^8@1e8 0 1 2
run 5^3@1e8 0 1 2 4
