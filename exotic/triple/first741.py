"""first741.py : does the first spiral (Gundersen, 741 squares) repeat on every lap, and with which corners?"""
import sys, pickle; sys.path.insert(0, 'D:/LangtonsAnt/tools'); import certify as ce
from ring1 import runs, disp, corner_word
from lab import V
L = open('D:/LangtonsAnt/sources/first-spiral/board.txt').read().split('\n'); b = {(c - 30, 6 - r) for r, l in enumerate(L) for c, z in enumerate(l) if z == 'X'}; print(len(b), 'black squares; ant on row 7, column 31, facing up')
T = ce.Ant(b).run(140000); w = ''.join('L' if t else 'R' for t in T); R = [z for z in runs(w) if z[1] - z[0] >= 64]; W = [(w[a[1]:c[0]], (a[1] - a[0]) // 32) for a, c in zip(R, R[1:])]
print('copies of V and turns of the corner after it:', [(n, len(u)) for u, n in W[:14]]); k = 4; same = all(W[i][0] == W[i + k][0] for i in range(4, len(W) - k)); print('each corner the same on every lap:', same, '; copies grow by one per lap:', all(W[i + k][1] == W[i][1] + 1 for i in range(4, len(W) - k)))
F = pickle.load(open('fam.pkl', 'rb')); C = {}
for q in F:
    try: u, d, h, h2 = corner_word(q['path']); C.setdefault(u, q['id'])
    except IndexError: pass
print('corners in our family:', [(len(u), C.get(u)) for u, n in W[4:8]], '| O has', next(len(u) for u, i in C.items() if i == 1), 'turns, c4', next(len(u) for u, i in C.items() if i == 4), ', c16', next(len(u) for u, i in C.items() if i == 16))
