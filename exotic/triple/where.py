import sys, time, random; from quick import *; from level2 import lend, rend
I = pickle.load(open(sys.argv[1], 'rb')); RD, OC, KA, t, n = map(int, sys.argv[2:7]); random.Random(2).shuffle(I); I = I[:n]
for cut in (0, 1, 2, 3, 4, 6, 8, 10, 12, 16):
    t0 = time.time(); r = test([dict(trail=[z for z in it['trail'] if z[0] >= it['trail'][0][0] + cut]) for it in I], RD, OC, KA, t); L = {}
    for it, z in zip(I, r): L.setdefault(lend(it['trail']), []).append('+' in z)
    print(f'cut {cut}: {sum("+" in z for z in r)} of {len(I)} crossable; by left end', [f'{sum(v)}/{len(v)}' for v in L.values()], f'{time.time()-t0:.0f} s', flush=True)
