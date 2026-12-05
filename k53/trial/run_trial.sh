#!/bin/bash
# main trial: w=8, parts of 64, one core
cd /home/claude/k53/trial
for j in $(seq 0 63); do
  taskset -c 0 ../k53s ../params53.txt 8 64 $j 1e6 1e10 3 1 2 1e5 150 w8_64_$j.txt >> trial.log
done
