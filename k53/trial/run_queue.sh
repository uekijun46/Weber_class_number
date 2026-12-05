#!/bin/bash
cd /home/claude/k53/exp && ./run_exp.sh
cd /home/claude/k53/trial
for j in $(seq 18 35); do
  taskset -c 0 ../k53s ../params53.txt 8 64 $j 1e6 1e10 3 1 2 1e5 150 w8_64_$j.txt >> trial.log
done
/home/claude/k53/k37_e2e.sh
