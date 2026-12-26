#!/bin/bash
# exotic shapes: inward corners allowed, every board alive at the end is kept and run on for 300,000 steps on the CPU
cd /hy-tmp/ant; (cd gpu && for p in gfull6 gclose6; do g++ -O3 -march=native -std=c++20 -w $p.cpp -o $p.new -ldl -lpthread && mv $p.new $p & done; wait; cp gfull6 gfull6p.new; mv gfull6p.new gfull6p; cp gfull6 gfull6n.new; mv gfull6n.new gfull6n); (cd engine && g++ -O3 -march=native -std=c++20 -w verify.cpp -o verify -lpthread 2>&1 | head -3)
export KOPT=-DEXO=1 ALLA=1 L5=15360 SFAST=1 SL=4; R="0 64 9216 10000000 48 /hy-tmp/ant"; rm -f runs/exo_*
MC0=4 GF0=600 GA0=450 GR0=1200 GTE=10500; export MC0 GF0 GA0 GR0; head -110 runs/pre4k.txt > runs/exo_c.pre; GTE=10500 ./gpu/gfull6p 8 8 1400 0 64 0 0 runs/exo_c.out $R runs/exo_c.pre > runs/exo_c.log 2>&1
GF=600 GA=450 GTE=12000 HMAX=9000 CHUNK=400 ./gpu/gclose6 runs/k6all_top.cores 8 2500 2000 runs/exo_b.out $R > runs/exo_b.log 2>&1
GF=600 GA=450 GTE=12000 HMAX=9000 CHUNK=8 ./gpu/gclose6 runs/k5_tidy.cores 8 2000 1000 runs/exo_a.out $R > runs/exo_a.log 2>&1
bash exov.sh a b c
