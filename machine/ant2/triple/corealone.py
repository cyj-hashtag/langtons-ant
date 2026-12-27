"""corealone.py RD OC t : the left ends of the cores alone (cut at widths 8..30), crossable in this channel?"""
import sys, pickle, time; from quick2 import test; from lefts import left; from collections import Counter
RD, OC, t = map(int, sys.argv[1:4]); I = pickle.load(open('cores.pkl', 'rb')); J = []
for w in (8, 10, 12, 14, 16, 18, 20, 24):
    for e, n in Counter(left(i['trail'], w) for i in I).most_common(12): J.append(dict(trail=list(e), name=f'k{w}', w=w, n=n))
t0 = time.time(); r = test(J, RD, OC, 10, t); print(f'channel {RD},{OC} {time.time()-t0:.0f} s |', ' | '.join(f'width {w}: ' + ' '.join(s for j, s in zip(J, r) if j['w'] == w) for w in (8, 10, 12, 14, 16, 18, 20, 24)))
