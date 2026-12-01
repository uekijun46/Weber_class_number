#!/bin/bash
# waits for the author's h_verify.py to end, then: the line with s = 8 (ell = 3376853)
cd "$(dirname "$0")"
while pgrep -f "h_verify.py 7 s3" > /dev/null; do sleep 5; done
date > out/c_s8.start
timeout 7000 python3 c_units7.py auto tmp/s8.txt > out/c_s8.txt 2> out/c_s8.err
date > out/c_s8.end
