#!/bin/bash
# Control experiments for span_fast.py (item B2 of docs/audit_span_fast.md): the nine fields with known class numbers of
# the table in section 3 of that audit, with relations/span_test.py (span.py) and with k53pipe/span_fast_test.py
# (span_fast.py).  Run in k53pipe/:   bash ctl_run.sh > ctl_out.txt
# Of the lines "(c) set ..." only the number and the last one are kept (there can be thousands).  A line "exit status"
# follows every run (0: TEST PASSED; 1: a check failed, the message begins with FAILED).
export OPENBLAS_NUM_THREADS=1
cd "$(dirname "$0")"
python3 -c 'import sys, flint, numpy; print("python %s, python-flint %s, numpy %s"%(sys.version.split()[0], flint.__version__, numpy.__version__))'
short() { awk '/^\(c\) set /{n++; last=$0; next} {if(n){print "[" n " lines \"(c) set ...\"; the last one:]"; print last; n=0} print} END{if(n){print "[" n " lines \"(c) set ...\"; the last one:]"; print last}}'; }
while read -r l d B Y h; do
  echo
  echo "=== l=$l d=$d B=$B Y=$Y, known class number h=$h ==="
  echo "--- span.py:      (cd ../relations && python3 -O span_test.py $l $d $B $Y $h)"
  (cd ../relations && python3 -O span_test.py $l $d $B $Y $h 2>&1; echo "exit status $?") | short
  echo "--- span_fast.py: python3 -O span_fast_test.py $l $d $B $Y $h"
  (python3 -O span_fast_test.py $l $d $B $Y $h 2>&1; echo "exit status $?") | short
done <<EOF
13 3 6 150 1
163 3 6 150 4
313 3 6 150 7
349 3 6 150 4
191 5 3 300 11
401 5 3 300 1
941 5 3 300 16
491 7 2 300 8
71 7 2 300 1
EOF
