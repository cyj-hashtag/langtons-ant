"""grade.py in.pkl out.pkl RD OC KA t per : for every right end: how far does the next lap get?  (smallest cut from the left at which it still passes); writes the laps with the best right ends"""
import sys, time, random; from quick import *; from level2 import lend, rend
I = pickle.load(open(sys.argv[1], 'rb')); RD, OC, KA, t, per = map(int, sys.argv[3:8]); G = {}
for it in I: G.setdefault(rend(it['trail'], 12), []).append(it)
random.seed(1); X = []; 
for k, v in G.items(): random.shuffle(v); X += [(k, it) for it in v[:per]]
cuts = (0, 5, 10, 15, 20, 25); J = [(k, it, c, [z for z in it['trail'] if z[0] >= it['trail'][0][0] + c]) for k, it in X for c in cuts]; J = [j for j in J if len(j[3]) > 1]; t0 = time.time(); r = test([dict(trail=j[3]) for j in J], RD, OC, KA, t); best = {}
for (k, it, c, _), z in zip(J, r):
    if '+' in z: best[k] = min(best.get(k, 99), c)
print(f'{len(G)} right ends (12 diagonals); smallest cut that lets the next lap pass:', sorted((best.get(k, 99), len(v)) for k, v in G.items())[:30], f'{time.time()-t0:.0f} s'); good = [it for k, v in G.items() if best.get(k, 99) <= 10 for it in v]; pickle.dump(good, open(sys.argv[2], 'wb')); print(len(good), 'laps with good right ends')
