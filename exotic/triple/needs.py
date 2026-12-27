"""needs.py : which channel does a known path need?  For every turn: open readings (first readings that only later visits make true), and how many diagonals behind the front they are closed"""
import pickle, sys; from collections import defaultdict; from sols import path; from lab import V
def needs(P, M=None, S=(2, 2), chk=96):
    """returns list per turn: (front diagonal, open loans) and for every loan (diagonal of the square, front when it is closed, turn opened, turn closed)"""
    cnt = {}; vis = {}; open_ = {}; ylo = min(p[1] for p in P); yhi = max(p[1] for p in P); front = 10**9; prof = []; loans = []
    for t, (x, y, h, c) in enumerate(P):
        front = min(front, x - y)
        if (x, y) not in vis:
            v = M.at(x, y) if M else 0; X, Y = x + S[0], y + S[1]
            while Y <= yhi: v += cnt.get((X, Y), 0); X += S[0]; Y += S[1]
            vis[x, y] = t
            if t >= chk and (v % 2) != (c == 'L'): open_[x, y] = (t, front)
        cnt[x, y] = cnt.get((x, y), 0) + 1; X, Y = x - S[0], y - S[1]
        while Y >= ylo:
            if (X, Y) in vis and vis[X, Y] >= chk:
                if (X, Y) in open_: t0, f0 = open_.pop((X, Y)); loans.append((X - Y, front, t0, t))
                else: open_[X, Y] = (t, front)
            X -= S[0]; Y -= S[1]
        prof.append((front, len(open_)))
    return prof, loans, open_
if __name__ == '__main__':
    Q = pickle.load(open('cross_kit.pkl', 'rb'))
    for nm, w in (('c4', Q['c4']), ('O', Q['O'])):
        for h in range(4):
            P = path((0, 0, h), V * 20 + w + V * 20); 
            if P[32 * 20][1] == 80: break
        prof, loans, op = needs(P); a = 32 * 20; e = a + len(w); print(nm, 'turns', len(w), 'corner from diagonal', P[a][0] - P[a][1], 'to', P[e][0] - P[e][1], '| still open at the end', len(op))
        for lo, hi, name in ((a - 160, a, 'north wall'), (a, a + len(w) // 2, 'first half'), (a + len(w) // 2, e, 'second half'), (e, e + 200, 'top wall')):
            L = [l for l in loans if lo <= l[2] < hi]; print('   ', name, 'loans', len(L), 'most open', max(p[1] for p in prof[lo:hi]), 'closed at most', max((l[0] - l[1] for l in L), default=0), 'diagonals behind the front')
        print('    open readings along the corner, every 12 turns:', [p for p in prof[a:e + 40:12]])
