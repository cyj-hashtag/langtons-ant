"""xdouble.py : the place where the two laps of the double spiral change places (upper left corner), turned so that the ant comes north and leaves west.  Writes xd.pkl (paths of lap A = outer->inner and lap B = inner->outer)"""
import pickle, sys
from dbl import *
from sols import consistent
from t14 import stats
def cut(a, b): return a, b
ant = c.Ant(sq); s0 = 292135 + 107 * 32 + 400; ant.run(s0); x, y, h = ant.pose(); tr = ant.run(34000); P = []
for t in tr: P.append((x, y, h, 'L' if t else 'R')); h = (h + (3 if t else 1)) % 4; x += c.DIR[h][0]; y += c.DIR[h][1]
# lap A: outer top wall (row ~22) ... inner left wall; lap B: inner top wall (row ~15) ... outer left wall
runs = [(s, n) for s, n in c.wall_runs(tr) if n >= 2]; info = [(s, n, P[s][:2], (P[s + 32][0] - P[s][0], P[s + 32][1] - P[s][1])) for s, n in runs if s + 32 < len(P)]
for z in info: print(z)
A0 = next(z for z in info if z[3] == (-4, 0) and z[1] > 40); B0 = next(z for z in info if z[3] == (-4, 0) and 20 < z[1] < 45 and z[0] > A0[0])
south = [z for z in info if z[3] == (0, -4)]; A1 = [z for z in south if z[0] > A0[0]][1]; B1 = [z for z in south if z[0] > B0[0]][0]; print('A from', A0, 'to', A1, '| B from', B0, 'to', B1)
def rot(p): x, y, h, t = p; return (y, -x, (h + 1) % 4, t)                 # quarter turn clockwise: west -> north, south -> west
pa = [rot(p) for p in P[A0[0] + 32 * (A0[1] - 14):A1[0] + 32 * 14]]; pb = [rot(p) for p in P[B0[0] + 32 * (B0[1] - 14):B1[0] + 32 * 20]]
print('lengths', len(pa), len(pb)); par = [(p[0][0] + p[0][1]) % 2 for p in (pa, pb)]; print('start', pa[0][:3], pb[0][:3])
for order in ((pa, pb), (pb, pa)): print('order', 'A,B' if order[0] is pa else 'B,A', 'wrong readings', consistent(list(order), (2, 2), None, 100), stats(list(order), (2, 2), lo=-400, hi=400))
pickle.dump((pa, pb), open('xd.pkl', 'wb'))
