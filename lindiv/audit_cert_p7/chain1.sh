#!/bin/bash
# after the s <= 2 run: s = 7 (8 lines), s = 5, 6, then s = 3, 4
cd "$(dirname "$0")"
while pgrep -f "run_s12.sh" > /dev/null; do sleep 5; done
timeout 6000 python3 c_units7.py auto tmp/s7.txt > out/c_s7.txt 2> out/c_s7.err
./run_s.sh 5 6 56
./run_s.sh 3 4 34
date > out/chain1.end
