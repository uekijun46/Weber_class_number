#!/bin/bash
# end-to-end compatibility test on k_37 (one core): k53s -> k53post -> span_export -> span.py
cd /home/claude/k53 && mkdir -p e2e37 && cd e2e37
for w in 3 4 5 6 7; do taskset -c 0 ../k53s ../params37.txt $w 1 0 1e6 1e9 2 1 2 1e4 1e9 k37_w$w.txt >> e2e.log; done
taskset -c 0 python3 ../k53post.py 37 1e6 1e9 2 k37.pkl k37_w*.txt >> e2e.log
taskset -c 0 python3 ../span_export.py 37 k37_cert.txt k37.pkl >> e2e.log
cd .. && taskset -c 0 python3 -O span.py e2e37/k37_cert.txt --primes e2e37/k37_primes.txt > e2e37/span_output.txt 2>&1
