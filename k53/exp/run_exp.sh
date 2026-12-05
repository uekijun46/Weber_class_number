#!/bin/bash
# parameter experiments on fixed slices, one core.  args of k53s: PARAMS w J j0 Ycut LP NLP AMAX CMAX B1 T1 OUT
cd /home/claude/k53/exp
P=../params53.txt; R="taskset -c 0 ../k53s_new $P"
run(){ name=$1; shift; echo -n "$name: " >> exp.log; $R "$@" $name.txt >> exp.log; taskset -c 0 python3 ../k53post.py 53 $4 $5 $6 $name.pkl $name.txt >/dev/null; }
run E0_base   8 400 1 1e6 1e10 3 1 2 1e5 150
run E7_w9     9 4000 1 1e6 1e10 3 1 2 1e5 150
run E8_lp8n4  8 400 1 1e6 1e8  4 1 2 1e5 150
run E9_Y7lp8  8 400 1 1e7 1e8  3 1 2 1e5 150
run E5_C6     8 400 1 1e6 1e10 3 1 6 1e5 150
run E6_A2w6   6 400 1 1e6 1e10 3 2 2 1e5 150
run E10_w9lp8n4 9 4000 1 1e6 1e8 4 1 2 1e5 150
