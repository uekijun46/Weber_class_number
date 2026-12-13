#!/bin/sh
# n = 1: k_37 certificate.  (i) span_n.py (instrumented) vs span_fast_n.py (greedy sets, both modes);
# (ii) span_fast2.py + det_np.py (k53pipe, consecutive sets) vs span_fast_n.py --blocks consecutive: exact values.
cd /home/claude/k125v/test
export OPENBLAS_NUM_THREADS=1
python3 runm.py ref_k37.time env SPAN_REC=ref_k37.json taskset -c 0 python3 -O ../ref_instr/span_n_values.py k37_cert.txt > ref_k37.out 2>&1
python3 runm.py fast_k37.time taskset -c 0 python3 -O ../span_fast_n.py k37_cert.txt --record fast_k37.json --mode both --grh > fast_k37.out 2>&1
python3 cmp_rec.py ref_k37.json fast_k37.json > cmp_k37.txt 2>&1
mkdir -p k37np && cd k37np
python3 ../runm.py sf2.time env SPAN_DUMP=k37.dump taskset -c 0 python3 -O ../../ref53/span_fast2.py ../k37_cert.txt > sf2.out 2>&1
for b in 0 1 2; do
  K=$(taskset -c 0 python3 -O ../../ref53/det_np.py k37.dump info 3 | grep "^set $b:" | sed 's/.*primes needed \([0-9]*\).*/\1/')
  taskset -c 0 python3 -O ../../ref53/det_np.py k37.dump res $b 0 $((K+4)) res_$b.txt
  taskset -c 0 python3 -O ../../ref53/det_np.py k37.dump combine $b res_$b.txt >> combine.out 2>&1
done
cd ..
python3 runm.py fast_k37c.time taskset -c 0 python3 -O ../span_fast_n.py k37_cert.txt --record fast_k37c.json --blocks consecutive --sets 3 > fast_k37c.out 2>&1
echo done > N1_DONE
