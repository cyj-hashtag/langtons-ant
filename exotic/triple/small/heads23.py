"""heads23.py : inner corners behind c4: words between whole copies of V, and where c4 stands relative to them.  Writes heads23.pkl"""
import sys, pickle, lzma; from ring2 import *; from inner import ends; sys.path.insert(0, T3); from ring1 import runs, disp; from sols import path, consistent, trail; from bfs import settle; from patch import Trail
F = {q['id']: q for q in pickle.load(open(T3 + 'fam.pkl', 'rb'))}; uC, pC, qC = ends(F[4]['path']); print('c4:', len(uC), 'turns, from', pC, 'to', qC); L = pickle.loads(lzma.open('n23.pkl.xz').read()); T23 = Trail({(d + y, y) for d, y in F[4]['trail']}, 2); H = {}
for g in L:
    P = settle(path(g['start'], g['w'])); bad, tot = consistent([P], (2, 2), g['medium']); u, p, z = ends(P)
    # medium = T23 moved by (tx,ty): find the translation
    t = next((tx, ty) for ty in (0, 1) for tx in range(-60, 60) if T23.shift(tx, ty).c == g['medium'].c); H.setdefault(u, dict(word=u, p=p, z=z, t=t, squares=len(g['trail']), loans=g['loans'])); assert bad == 0
for h in sorted(H.values(), key=lambda h: len(h['word'])): print(len(h['word']), 'turns, from', h['p'], 'to', h['z'], '| trail moved by', h['t'], '| leaves', h['squares'], 'squares | moves', (h['z'][0] - h['p'][0], h['z'][1] - h['p'][1]), '| c4 (its wall ends at', (pC[0] + h['t'][0], pC[1] + h['t'][1]), '+ (2,2)m)')
pickle.dump(dict(H=list(H.values()), C=(uC, pC, qC)), open('heads23.pkl', 'wb'))
