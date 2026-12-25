#!/bin/bash
# Rebuild the matrix of stage (c) for p = 53 from the stored certificate with the repository's program span_fast2.py
set -euo pipefail
R=/home/claude/uekijun46/weber_class_number; W=/home/claude/work/rebuild; S=$W/k53
rm -rf $S; mkdir -p $S; cp -r $W/src/. $S/; cd $S
git -C $R show origin/k53-data:k53data/cert_k53_163976.txt.gz | gunzip > cert.txt
sha256sum cert.txt | tee cert.sha256
cd k53pipe
date -u +"start (a)(b) %H:%M:%S"
SPAN_DUMP=../dense.pkl SPAN_PRIMES=../primes.txt OPENBLAS_NUM_THREADS=1 python3 -O span_fast2.py ../cert.txt --timing --nogrh | tee ../span_ab.txt
(cd .. && sha256sum dense.pkl | tee dense.sha256 && sha256sum primes.txt | tee primes.sha256)
date -u +"DONE53 %H:%M:%S"
