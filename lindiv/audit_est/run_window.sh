#!/bin/bash
# usage: run_window.sh LO [WIDTH]   -- the author's commands of README_cauchy.md section 9, timed per step (1 core)
set -u
LO=$1; W=${2:-20000}; HI=$((LO+W))
D=/home/claude/Weber_class_number/lindiv
O=$D/audit_est/out
cd $D
t0=$(date +%s.%N)
LINDIV_PROCS=1 python3 cert_gen.py 5 $LO $HI > $O/c5_${LO}.txt
t1=$(date +%s.%N)
python3 cert_check.py 5 $LO $HI $O/c5_${LO}.txt --view $O/view_${LO}.txt > $O/check_${LO}.txt
t2=$(date +%s.%N)
(cd audit_p7 && python3 h_verify.py 5 lt:$HI $O/view_${LO}.txt) > $O/verify_${LO}.txt 2>/dev/null
t3=$(date +%s.%N)
n=$(grep -vc '^FAIL' $O/c5_${LO}.txt)
python3 - <<PY >> $O/timing.txt
t0,t1,t2,t3=$t0,$t1,$t2,$t3
n=$n
print(f"LO=$LO W=$W primes={n} gen={t1-t0:.1f}s check={t2-t1:.1f}s verify={t3-t2:.1f}s total={t3-t0:.1f}s per_prime={(t3-t0)/n*1000:.1f}ms")
PY
tail -1 $O/check_${LO}.txt >> $O/timing.txt
grep -o "FAILED layers: [0-9]*" $O/verify_${LO}.txt >> $O/timing.txt
