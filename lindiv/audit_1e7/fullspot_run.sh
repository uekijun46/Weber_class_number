#!/bin/bash
# every layer 1 <= n < n1 of one s = 4 line per p (audit 2026-12-07)
cd "$(dirname "$0")"
python3 bigspot.py 11 fullsel11.txt $(seq -s, 1 49) > fullspot11_raw.txt 2>&1
python3 bigspot.py 13 fullsel13.txt $(seq -s, 1 44) > fullspot13_raw.txt 2>&1
