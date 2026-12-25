#!/bin/bash
# Rebuild the certificate and the matrix of stage (c) for p = 59 with the repository's programs (same commands as the workflow k53_det.yml)
set -euo pipefail
R=/home/claude/uekijun46/weber_class_number; W=/home/claude/work/rebuild; S=$W/k59
rm -rf $S; mkdir -p $S; cp -r $W/src/. $S/; cd $S; mkdir rels
for t in r1 r2 r3 r4 r5 r6 r7 r8; do git -C $R show origin/k59-data:k59data/rels_$t.pkl.gz | gunzip > rels/rels_$t.pkl; done
python3 k59/merge_dedupe.py rels_merged.pkl rels/rels_*.pkl | tee merge.txt
grep -q '^OK$' merge.txt
rm rels/rels_*.pkl; mv rels_merged.pkl rels/rels_merged.pkl
cd k53pipe
python3 fexport.py 59 ../cert.txt ../rels/rels_*.pkl --stats
sha256sum ../cert.txt | tee ../cert.sha256
date -u +"start (a)(b) %H:%M:%S"
SPAN_DUMP=../dense.pkl SPAN_PRIMES=../primes.txt OPENBLAS_NUM_THREADS=1 python3 -O span_fast2.py ../cert.txt --timing --nogrh | tee ../span_ab.txt
(cd .. && sha256sum dense.pkl | tee dense.sha256 && sha256sum primes.txt | tee primes.sha256)
date -u +"DONE59 %H:%M:%S"
