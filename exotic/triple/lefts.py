"""lefts.py in.pkl RD OC t widths : the different left ends (cut at a width) of a list of strips; which of them alone can be crossed?"""
import sys, pickle, time; from quick2 import test; from collections import Counter
def left(c, w): l = c[0][0]; a = tuple(sorted((d - l, y) for d, y in c if d < l + w)); b = tuple(sorted((d - l, 1 - y) for d, y in c if d < l + w)); return min(a, b)
if __name__ == '__main__':
    f, RD, OC, t = sys.argv[1], *map(int, sys.argv[2:5]); I = pickle.load(open(f, 'rb')); Ws = list(map(int, sys.argv[5:])); J = []
    for w in Ws:
        for e, n in Counter(left(i['trail'], w) for i in I).items(): J.append(dict(trail=list(e), name=f'l{w}', w=w, n=n))
    t0 = time.time(); r = test(J, RD, OC, 8, t); print(f, f'channel {RD},{OC}, {time.time()-t0:.0f} s')
    for w in Ws:
        q = [(j, s) for j, s in zip(J, r) if j['w'] == w]; print('  width', w, 'types', len(q), 'crossable alone', sum('+' in s for j, s in q), 'open', sum('?' in s for j, s in q), 'strips with a good type', sum(j['n'] for j, s in q if '+' in s), 'of', sum(j['n'] for j, s in q))
