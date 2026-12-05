#!/bin/bash
cd /home/claude/k53/trial
run(){ echo "== LP<$1 NLP<=$2"; taskset -c 0 python3 ../analyze.py 'w8_64_*.pkl' --LP $1 --NLP $2 --sim $3 2>&1 | grep -v "^actual\|factor-base\|\[model" | sed 's/after singleton removal //; s/split primes < 1e6 //'; }
run 3e7 3 2e4,2.5e4,3e4,4e4
run 1e8 2 2.5e4,3e4,4e4,5e4
run 1e8 3 4e4,5e4,6e4,7e4
run 3e8 3 1e5,1.25e5,1.5e5
run 1e9 2 8e4,1e5,1.25e5,1.5e5
run 1e9 3 2e5,2.5e5,3e5
run 1e10 2 2e5,2.5e5,3e5
run 1e10 3 7e5,8e5,1e6
