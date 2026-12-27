"""pieces.py fam.pkl id : the pieces of a trail (gaps of at least 3 empty diagonals), crossed one by one with 0..3 loans"""
import sys, pickle; from cross import *
F = {q['id']: q for q in pickle.load(open(sys.argv[1], 'rb'))}; c = sorted(F[int(sys.argv[2])]['trail']); W = walls('t', 0)[0]
print('trail of corner', sys.argv[2]); m0, m1 = c[0][0], c[-1][0]
for y in (1, 0): print('   ' + ''.join('#' if (d, y) in c else '.' for d in range(m0, m1 + 1)))
g = [[c[0]]]
for a, b in zip(c, c[1:]): (g.append([b]) if b[0] - a[0] > 3 else g[-1].append(b))
for p in g[::-1]:
    lo, hi = p[0][0], p[-1][0]; print('piece', (lo, hi), len(p), 'squares')
    for a in range(4):
        T = tr(p); s = a - lo
        if s % 2: continue
        for K in range(4):
            r = [z for z in solve([block('q', 1, (2, 2), T.shift(s, 0), [(W, 0)])], K, 24, 900, jobs=1) if True]
            if r:
                for ln, st, w in r[:4]:
                    P = settle(path(st, w)); bad, tot = consistent([P], S, T.shift(s, 0)); N = [z for z in trail([P], S, T.shift(s, 0)) if -60 < z[0] - z[1] < 60]; print('   alignment', a, 'loans', ln, 'row', P[-1][1] - st[1], 'wrong', bad, 'left behind', len(N), sorted((x - y, y) for x, y in N))
                break
        else: print('   alignment', a, ': no crossing with up to 3 loans')
