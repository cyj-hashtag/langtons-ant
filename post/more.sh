#!/bin/bash
# extra checks for the post: missing depths of the systematic search, and whether the step limit per visit matters
cd /hy-tmp/ant2/postcheck; T=$(( $(nproc) - 4 )); [ $T -gt 40 ] && T=40; [ $T -lt 4 ] && T=4; rm -f more.txt
for tm in 420 1500; do echo "step limit per visit $tm:" >> more.txt; ../maker2 AaBa 27 $T 6 $tm >> more.txt 2>&1; ../maker2 AaBa 27 $T 9 $tm >> more.txt 2>&1; done
for d in 3 4 9 10; do ../maker2 AaBa 34 $T $d >> more.txt 2>&1; done; echo finished >> more.txt
