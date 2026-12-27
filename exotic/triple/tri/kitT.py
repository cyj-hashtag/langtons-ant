"""kitT.py : adds to kit3.pkl the laps going west across the trail of ONE slanted piece (98 turns, start of the piece at (0,0) heading 0)"""
from steep import *
K3 = pickle.load(open(T3 + 'tri/kit3.pkl', 'rb')); w = climb1(0); P = path(before((0, 0, 0), V * 24), V * 24 + w + V * 24); xe, xs = P[-1][0] - P[-1][1], P[0][0] - P[0][1]; ST = Trail({z for z in trail([P], S) if xe + 24 < z[0] - z[1] < xs - 24}, 2); n2 = lambda v: (lambda j: (v[0] - 2 * j, v[1] - 2 * j))(v[1] // 2)
L = []; seen = set()
for g in pickle.loads(lzma.open(T3 + 'tri/t2.pkl.xz').read()):
    if g['chain'][0]['name'] != 'e0': continue
    t = next(((tx, ty) for ty in (0, 1) for tx in range(-80, 81) if ST.shift(tx, ty).c == g['medium'].c), None)
    if t is None: continue
    p, m, d = lapwest(g['start'], g['w'], t); r = n2(p); k = (r[0] % 4, r[1], d, len(m))
    if k in seen: continue
    seen.add(k); L.append(dict(rel=r, word=m, move=d))
L.sort(key=lambda z: len(z['word'])); K3['t1'] = L; pickle.dump(K3, open(T3 + 'tri/kit3.pkl', 'wb')); print(len(L), 'words across one slanted piece', Counter((l['rel'][0] % 4, l['rel'][1]) for l in L), [(l['rel'], l['move'], len(l['word'])) for l in L[:6]])
