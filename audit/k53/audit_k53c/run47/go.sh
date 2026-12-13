set -u
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
S=/home/claude/audit_k53c/src; C=/home/claude/weber_class_number/relations/k47_1/span_cert2.txt
cd /home/claude/audit_k53c/run47
cd $S; SPAN_DUMP=/home/claude/audit_k53c/run47/k47.pkl taskset -c 0 python3 -O span_fast2.py $C --nogrh > /home/claude/audit_k53c/run47/dump.log 2>&1; cd -
taskset -c 0 python3 -O $S/det_np.py k47.pkl info 3 > info.txt 2>&1
K0=$(sed -n 's/^set 0: .*primes needed \([0-9]*\).*/\1/p' info.txt); K1=$(sed -n 's/^set 1: .*primes needed \([0-9]*\).*/\1/p' info.txt)
taskset -c 0 python3 -O $S/det_np.py k47.pkl res 0 0 $K0 r_0_0.txt
taskset -c 0 python3 -O $S/det_np.py k47.pkl res 1 0 $K1 r_1_0.txt
for s in 0 1; do taskset -c 0 python3 -O $S/det_np.py k47.pkl combine $s r_${s}_*.txt; done > combine.txt 2>&1
taskset -c 0 python3 $S/det_np.py k47.pkl gcd nmdet_*_set*.txt >> combine.txt 2>&1
cd $S; CTL_OUT=/home/claude/audit_k53c/run47/k47_ctl.pkl taskset -c 0 python3 -O span_fast_ctl.py $C --nogrh > /home/claude/audit_k53c/run47/ctl.log 2>&1; cd -
python3 ../cmp_ctl.py k47_ctl.pkl k47.pkl > cmp.txt 2>&1
taskset -c 0 python3 ../indep_nm.py k47_ctl.pkl 0 47 > indep.txt 2>&1
echo DONE > done.txt
