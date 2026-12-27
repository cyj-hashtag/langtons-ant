"""depth.py in.pkl RD OC t : for every strip the widest left part and the widest right part that a lap going west can cross"""
import sys, pickle, time; from quick2 import test
f, RD, OC, t = sys.argv[1], *map(int, sys.argv[2:5]); I = pickle.load(open(f, 'rb')); I = I[:int(sys.argv[5])] if len(sys.argv) > 5 else I; J = []
for i, it in enumerate(I):
    c = it['trail']; lo, hi = c[0][0], c[-1][0]
    for w in range(8, hi - lo + 2, 2): J.append((i, 'L', w, [z for z in c if z[0] < lo + w])); J.append((i, 'R', w, [z for z in c if z[0] > hi - w]))
t0 = time.time(); r = test([dict(trail=c, name='x') for i, s, w, c in J], RD, OC, 8, t); print(f, f'channel {RD},{OC} {time.time()-t0:.0f} s open {sum("?" in s for s in r)}')
for i, it in enumerate(I):
    w0 = it['trail'][-1][0] - it['trail'][0][0] + 1; L = [w for (k, s, w, c), q in zip(J, r) if k == i and s == 'L' and '+' in q]; Rr = [w for (k, s, w, c), q in zip(J, r) if k == i and s == 'R' and '+' in q]; print(f"  {it['name']:14s} width {w0}: left parts", L, '| right parts up to', max(Rr, default=0))
