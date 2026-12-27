"""pre.py fam.pkl ids out.txt [columns] : a wall going west that may leave its straight course already `columns` columns before the trail"""
import sys, pickle; from cross import *; from wprob import vpath
F = {q['id']: q for q in pickle.load(open(sys.argv[1], 'rb'))}; W = walls('t', 0)[0]; col = int(sys.argv[4]) if len(sys.argv) > 4 else 24; B = []
for i in map(int, sys.argv[2].split(',')):
    T = tr(F[i]['trail']); m = T.mid(); hi = max(d for d, y in F[i]['trail'])
    for a in range(4):
        if (a - m) % 2: continue
        Ts = T.shift(a - m, 0); right = max(x - y for x, y in Ts.c)                       # the wall lies on row 0, so the trail reaches it near x = right
        (x, y, h), t = vpath(W, right + col + 48, 12); B.append(f"C pre{i}_{a} 1 2 2 2 {len(Ts.c)} " + ' '.join(f'{u} {v}' for u, v in sorted(Ts.c)) + f"\n{x} {y} {h} {t}\n"); print(f'pre{i}_{a}: trail right end {right}, free from x =', x - 48)
open(sys.argv[3], 'w').write(''.join(B))
