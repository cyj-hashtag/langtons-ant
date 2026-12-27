"""rnd2.py RD OC t n widths... : rate for wider random strips; and widths of the rests"""
import sys, random, pickle, time; from quick2 import test; from collections import Counter
RD, OC, t, n = map(int, sys.argv[1:5]); R = random.Random(8); I = []; Ws = list(map(int, sys.argv[5:]))
for w in Ws:
    for i in range(n):
        c = [(d, y) for d in range(w) for y in (0, 1) if d in (0, w - 1) and y == 0 or R.random() < .5]; I.append(dict(trail=sorted(c), name=f'r{w}_{i}', w=w))
t0 = time.time(); r = test(I, RD, OC, 8, t); print(f'channel {RD},{OC}: {time.time()-t0:.0f} s', ' '.join(f'width {w}: {sum("+" in q for i, q in zip(I, r) if i["w"] == w)}/{n}' for w in Ws), 'open', sum(q.count('?') for q in r))
for f in ('t2.pkl', 'w2.pkl', 'T2c.pkl', 'xvar.pkl'):
    c = Counter((i['trail'][-1][0] - i['trail'][0][0] + 1) // 4 * 4 for i in pickle.load(open(f, 'rb'))); print(f, 'widths', sorted(c.items()))
