#!/bin/sh
# reference (instrumented span_n.py) vs span_fast_n.py on the same certificate and options; one core
cd /home/claude/k125v/test
export OPENBLAS_NUM_THREADS=1
run() {  # name cert options...
  name=$1; cert=$2; shift 2
  python3 runm.py ref_$name.time env SPAN_REC=ref_$name.json taskset -c 0 python3 -O ../ref_instr/span_n_values.py $cert "$@" > ref_$name.out 2>&1
  python3 runm.py fast_$name.time taskset -c 0 python3 -O ../span_fast_n.py $cert "$@" --record fast_$name.json --mode both --grh > fast_$name.out 2>&1
  python3 cmp_rec.py ref_$name.json fast_$name.json > cmp_$name.txt 2>&1
}
run k5_2 k5_2_cert.txt --rows 1000000,0
run k7_2 k7_2_cert.txt --rows 1000000,0
run k7_2_c200 k7_2_cert.txt --rows 1000000,0 --core 200
run k5_2_c250 k5_2_cert.txt --rows 1000000,0 --core 250
run k3_4_c200 k3_4_cert.txt --rows 1000000,0 --core 200
echo done > CMP_DONE
