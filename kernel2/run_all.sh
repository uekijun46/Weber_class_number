#!/bin/sh
# rigorous runs (sequential, one core)
K47=/home/claude/weber_class_number/relations/k47_1/span_primes2.txt
python3 bound.py 47 $K47 "370778/100000,-183152/10000,299362/10000" > out/R_k47_quartic.txt 2>&1
python3 bound.py 53 1e6 "5819/100000,376724/100000" > out/R_k53_1e6.txt 2>&1
python3 bound.py 53 3e5 "492468/10000000,380301/100000" > out/R_k53_3e5.txt 2>&1
python3 bound.py 53 3e6 "1" > out/R_k53_3e6_psi1.txt 2>&1
python3 bound.py 53 3e6 "100016/100000,-640335/1000000000" > out/R_k53_3e6.txt 2>&1
python3 bound.py 53 1e6 "626268/10000000,398679/100000,-9492/10000" > out/R_k53_1e6_deg4.txt 2>&1
python3 bound.py 53 3e5 "444692/10000000,382212/100000" > out/R_k53_3e5_eps0.txt 2>&1
python3 bound.py 47 $K47 "1" > out/R_k47_psi1.txt 2>&1
