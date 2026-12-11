#!/bin/bash
# spot check of large layers of big lines (audit 2026-12-07)
cd "$(dirname "$0")"
python3 bigspot.py 13 bigsel13a.txt 4,5,50 > bigspot_big13a_raw.txt 2>&1
python3 bigspot.py 13 bigsel13b.txt 4,5 > bigspot_big13b_raw.txt 2>&1
python3 bigspot.py 11 bigsel11.txt 5,6 > bigspot_big11_raw.txt 2>&1
