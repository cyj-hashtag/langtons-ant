"""rate.py n width RD OC K L seconds : how often can a lap get through a random dense trail in this channel?"""
import sys, random, time; from laps import *
n, w, RD, OC, K, L, t = map(int, sys.argv[1:8]); R = random.Random(11); I = []
for i in range(n): I.append(dict(trail=sorted((d, y) for d in range(w) for y in (0, 1) if d in (0, w - 1) and y == 0 or R.random() < .5)))
t0 = time.time(); out, late = many(I, RD, OC, K, L, t, maxsol=30); print(f'width {w} channel {RD},{OC}: {sum(bool(o) for o in out)} of {n} trails passable, alignments {sum(len({g["name"] for g in o}) for o in out)}, late alignments {sum(late)} of {4*n}, {time.time()-t0:.0f} s')
