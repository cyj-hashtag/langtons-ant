"""gather.py in.pkl index RD OC K L seconds LV parts alignment out.pkl : as many laps as possible behind one trail; keeps one per trail (canonical form)"""
import sys, pickle, time
from laps import *
items = pickle.load(open(sys.argv[1], 'rb')); i, RD, OC, K, L, t, LV, parts = map(int, sys.argv[2:10]); it = items[i]; T = as_trail(it['trail']); B, meta = problems(T, f't{i}'); t0 = time.time(); keep = {}
for b, nm in zip(B, meta):
    if not nm.endswith(sys.argv[10]): continue
    res, late = search([b], meta[nm][1] - 4, K, RD, OC, L, t, parts=parts, jobs=44, LV=LV); n = 0; seen = set()
    Ts = meta[nm][0]
    for name, ln, st, w in res:
        if w in seen: continue
        seen.add(w); P = settle(path(st, w)); N = trail([P], S, Ts); xe = P[-1][0] - P[-1][1]; xs = P[0][0] - P[0][1]; c = sorted((x - y, y) for x, y in N if xe + 24 < x - y < xs - 24); k = canon(c) if c else ()
        if k not in keep or ln < keep[k]['loans']: keep[k] = dict(name=nm, medium=Ts, start=st, w=w, trail=c, loans=ln, row=P[-1][1], chain=it.get('chain', []) + [dict(trail=it['trail'], path=it.get('path'), name=it.get('name'))])
    print(nm, len(res), 'solutions,', len(seen), 'walks,', len(keep), 'trails; parts out of time', late, 'of', parts, f'{time.time()-t0:.0f} s')
pickle.dump(sorted(keep.values(), key=lambda g: len(g['trail'])), open(sys.argv[11], 'wb')); ends = {frozenset((d - g['trail'][-1][0], y) for d, y in g['trail'] if d > g['trail'][-1][0] - 24) for g in keep.values() if g['trail']}; print('different right ends (24 diagonals):', len(ends))
