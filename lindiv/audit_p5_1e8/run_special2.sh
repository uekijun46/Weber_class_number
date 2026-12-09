#!/bin/bash
# Spot checks on the lines with s >= 9 other than 10045807 (which was checked completely in its interval):
# the top layer n = nc - 1 (5^9 conjugates) of the ten lines with s = 9, and the layer 9 of the line with s = 10.
here=$(cd "$(dirname "$0")" && pwd)
F="$here/lines5_rebuilt.txt"
run() { o="$here/out/special_$1"; shift; python3 "$here/check_lines.py" "$F" 10000000 100000000 "$@" > "$o.txt" 2> "$o.err"; echo "exit $?" >> "$o.txt"; }
if [ -z "$1" ]; then
run top29 units only:35156249,49108307,50781251,54687499,62500001,72545807,74218751,80358307,89843749 layers:28:29
run top30 units only:23437499 layers:29:30
run s10_layer9 units only:78124999 layers:9:10
fi
# added later (started by hand as a separate process): the top layer n = 30 of the line with s = 10 (5^10 conjugates)
if [ "$1" = s10top ]; then run s10_layer30 units only:78124999 layers:30:31; fi
