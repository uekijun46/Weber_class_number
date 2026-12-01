#!/bin/bash
# usage: worker34.sh PID : waits until the process PID has ended, then s = 3, 4 on the files (ascending) that no other
# worker has started (a result file out/c_s34_*.txt or out/c_s34d_*.txt is created when a worker starts a file)
cd "$(dirname "$0")"
while kill -0 "$1" 2> /dev/null; do sleep 3; done
for lo in 1 2 3 4 5 6 7 8 9; do
  b=c_${lo}000000_$((lo+1))000000
  if [ -e out/c_s34d_$b.txt ] || [ -e out/c_s34_$b.txt ]; then continue; fi
  timeout 6000 python3 c_units7.py auto ../out7c/$b.txt 0 1 3 4 > out/c_s34_$b.txt 2> out/c_s34_$b.err
done
