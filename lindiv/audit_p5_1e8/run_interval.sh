#!/bin/bash
# The auditor's checks of one regenerated interval, step by step; every step writes its own result file in out/.
# usage: run_interval.sh A B STEP...     STEP in: struct thm1p u12 u3 u4 u5 u6 u7 u8 u9
# The certificate file is /home/claude/tmp5/regen/c5_A_B.txt (outside the repository).
A=$1; B=$2; shift 2
here=$(cd "$(dirname "$0")" && pwd)
F=/home/claude/tmp5/regen/c5_${A}_${B}.txt
for st in "$@"; do
  o="$here/out/${st}_${A}"
  case $st in
    struct) args="struct" ;;
    thm1p)  args="thm1p" ;;
    u12)    args="units s:1:2 lit:10" ;;
    u[3-9]) args="units s:${st#u}:${st#u}" ;;
    u10)    args="units s:10:10" ;;
    *) echo "unknown step $st"; exit 1 ;;
  esac
  python3 "$here/check_lines.py" "$F" "$A" "$B" $args > "$o.txt" 2> "$o.err"
  echo "exit $?" >> "$o.txt"
done
