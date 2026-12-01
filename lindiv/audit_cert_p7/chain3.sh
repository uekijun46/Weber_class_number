#!/bin/bash
# after the s = 7 run: s = 5, 6 (all files), then s = 3, 4 on the files in ascending order until a file already done by run_s34d.sh is met
cd "$(dirname "$0")"
while pgrep -f "c_units7.py auto tmp/s7.txt" > /dev/null; do sleep 3; done
./run_s.sh 5 6 56
for lo in 1 2 3 4 5 6 7 8 9; do
  b=c_${lo}000000_$((lo+1))000000
  if [ -e out/c_s34d_$b.txt ]; then break; fi
  timeout 6000 python3 c_units7.py auto ../out7c/$b.txt 0 1 3 4 > out/c_s34_$b.txt 2> out/c_s34_$b.err
done
date > out/chain3.end
