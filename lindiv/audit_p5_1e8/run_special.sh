#!/bin/bash
# The auditor's checks of the 12 lines with s >= 9 (rebuilt lines, lines5_rebuilt.txt; their SHA-256 equal the
# values in the log of run 46616280208).   usage: run_special.sh STEP...   STEP in: struct units8 thm1p9 thm1p10
here=$(cd "$(dirname "$0")" && pwd)
F="$here/lines5_rebuilt.txt"
for st in "$@"; do
  o="$here/out/special_${st}"
  case $st in
    struct)  args="struct noset" ;;
    units8)  args="units maxconj:400000" ;;      # the layers with at most 5^8 conjugates (n <= 8)
    thm1p9)  args="thm1p s:9:9 only:23437499,35156249,49108307,50781251,54687499,62500001,72545807,74218751,80358307,89843749" ;;
    thm1p10) args="thm1p s:10:10" ;;
    *) echo "unknown step $st"; exit 1 ;;
  esac
  python3 "$here/check_lines.py" "$F" 10000000 100000000 $args > "$o.txt" 2> "$o.err"
  echo "exit $?" >> "$o.txt"
done
