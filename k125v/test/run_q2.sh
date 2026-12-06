#!/bin/sh
# queued after run_n1.sh: k_{3^3} (68,159 rows, n = 3) and the k_{5^3} no-dedup certificate (n = 3, fails at (c))
cd /home/claude/k125v/test
while [ ! -f N1_DONE ]; do sleep 10; done
export OPENBLAS_NUM_THREADS=1
run() {  # name cert options...
  name=$1; cert=$2; shift 2
  python3 runm.py ref_$name.time env SPAN_REC=ref_$name.json taskset -c 0 python3 -O ../ref_instr/span_n_values.py $cert "$@" > ref_$name.out 2>&1
  python3 runm.py fast_$name.time taskset -c 0 python3 -O ../span_fast_n.py $cert "$@" --record fast_$name.json --mode both --grh > fast_$name.out 2>&1
  python3 cmp_rec.py ref_$name.json fast_$name.json > cmp_$name.txt 2>&1
}
run k125nd k125_nodedup.txt --rows 1000000,0
run k27 k27_cert.txt --rows 1000000,0
run k27_c300 k27_cert.txt --rows 1000000,0 --core 300
echo done > Q2_DONE
