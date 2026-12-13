#!/bin/sh
cd /home/claude/k125/kernel2
C3=$(python3 -c "
from fractions import Fraction as F
c=[151.491933, -2482.590659, 17872.26145, -72467.2748, 175173.3815, -240544.9639, 147770.2846]
print(','.join(str(F(repr(x))) for x in c))")
C8=$(python3 -c "
from fractions import Fraction as F
c=[145.7823017, -2365.103119, 16850.36499, -67592.15845, 161568.8542, -219275.8916, 133043.8883]
print(','.join(str(F(repr(x))) for x in c))")
taskset -c 0 timeout 1200 python3 bound.py 125 1e8 "$C8" > out/R_k125_1e8_deg12.txt 2>&1
taskset -c 0 timeout 1200 python3 bound.py 125 3e7 "$C3" > out/R_k125_3e7_deg12.txt 2>&1
