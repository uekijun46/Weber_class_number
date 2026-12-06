#!/bin/bash
# Negative tests of det_np.py combine/gcd on the k_37 dump.  Run in /home/claude/audit_k53c/neg (copies of residue files).
set -u
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
D=/home/claude/audit_k53c/src/det_np.py
R=/home/claude/audit_k53c/run
W=/home/claude/audit_k53c/neg
rm -rf $W; mkdir -p $W; cd $W
cp $R/r_*.txt .; ln -s $R/k37.pkl k37.pkl
c() { taskset -c 0 python3 -O $D k37.pkl "$@" 2>&1 | tail -2; }
echo "== T1 drop index 100 of set 1"; grep -v '^100 ' r_1_0.txt > t1.txt; c combine 1 t1.txt r_1_150.txt
echo "== T2 perturb residue at index 5 of set 1 (one file only)"; awk '$1==5{$4=($4+1)%$2}1' r_1_0.txt > t2.txt; c combine 1 t2.txt r_1_150.txt
echo "== T2b same, but with the overlapping file also present (indices 150..199 overlap; 5 does not)"; awk '$1==160{$4=($4+1)%$2}1' r_1_150.txt > t2b.txt; c combine 1 r_1_0.txt t2b.txt
echo "== T3 wrong prime at index 3"; awk '$1==3{$2=$2+2}1' r_1_0.txt > t3.txt; c combine 1 t3.txt r_1_150.txt
echo "== T4 residues of set 2 with header (foreign set)"; c combine 1 r_2_0.txt r_2_300.txt
echo "== T5 residues of set 2 WITHOUT header (header line removed)"; grep -v '^#' r_2_0.txt > t5a.txt; grep -v '^#' r_2_300.txt > t5b.txt; c combine 1 t5a.txt t5b.txt
mv nmdet_*_set1.txt t5_set1_from_set2.txt 2>/dev/null; cat t5_set1_from_set2.txt 2>/dev/null | cut -c1-50
echo "== T6 truncated last digit of a residue (simulated partial write)"; awk '$1==7{$4=int($4/10)}1' r_1_0.txt > t6.txt; c combine 1 t6.txt r_1_150.txt
echo "== T7 false PASS: honest sets 0 (Nm det = 0) and 1"
c combine 0 r_0_0.txt; c combine 1 r_1_0.txt r_1_150.txt; c gcd nmdet_*_set0.txt nmdet_*_set1.txt
echo "   perturbed residue at index 0 of set 0, then sets 0 and 1"
awk '$1==0{$4=($4+1)%$2}1' r_0_0.txt > t7.txt; c combine 0 t7.txt; c gcd nmdet_*_set0.txt nmdet_*_set1.txt
echo "== T8 file with residues from another dump (header hash changed)"; sed '1s/ dump [0-9a-f]* / dump 0123456789abcdef /' r_1_0.txt > t8.txt; c combine 1 t8.txt r_1_150.txt
