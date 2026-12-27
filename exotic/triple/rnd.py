"""rnd.py : random strips of width w, which of them can a wall going west cross?  writes rnd.pkl (trail, signs)"""
import sys, random, pickle, time; from quick2 import test; from collections import Counter
RD, OC, t, n = map(int, sys.argv[1:5]); R = random.Random(7); I = []
for w in (2, 4, 6, 8, 10, 12, 16, 20):
    for i in range(n):
        c = [(d, y) for d in range(w) for y in (0, 1) if R.random() < .5]
        if c and min(z[0] for z in c) == 0 and max(z[0] for z in c) == w - 1: I.append(dict(trail=sorted(c), name=f'r{w}_{i}', w=w))
t0 = time.time(); r = test(I, RD, OC, 8, t); [i.update(signs=q) for i, q in zip(I, r)]; pickle.dump(I, open('rnd.pkl', 'wb')); print(f'channel {RD},{OC}, {len(I)} strips, {time.time()-t0:.0f} s')
for w in (2, 4, 6, 8, 10, 12, 16, 20):
    J = [i for i in I if i['w'] == w]; c = Counter(len(i['trail']) % 4 for i in J); p = Counter(len(i['trail']) % 4 for i in J if '+' in i['signs']); print('width', w, len(J), 'strips, crossable', sum(p.values()), '| by squares modulo 4:', ' '.join(f'{m}: {p[m]}/{c[m]}' for m in range(4)), '| signs', Counter(i['signs'] for i in J if '+' in i['signs']).most_common(6))
