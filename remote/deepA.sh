#!/bin/bash
# deeper systematic search for the missing end; then two-cycle repeats
cd /hy-tmp/ant2; rm -f deepA.txt; for d in 5 6 7 8; do ./maker2 AaBa 34 40 $d >> deepA.txt 2>&1; done; for q in Aa AbAa AaAb AbBb BbAb Bb; do for d in 5 7 9; do ./maker2 $q 31 40 $d >> deepA.txt 2>&1; done; done; for d in 9 10 12; do ./maker2 AaBaAaBa 32 40 $d >> deepA.txt 2>&1; done; echo done >> deepA.txt
