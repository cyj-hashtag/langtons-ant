"""deep.py in.pkl index RD OC K L seconds LV parts [alignment] : one trail, the tree shared by all cores; prints how far it gets"""
import sys, pickle, time
from laps import *
items = pickle.load(open(sys.argv[1], 'rb')); i, RD, OC, K, L, t, LV, parts = map(int, sys.argv[2:10]); it = items[i]; T = as_trail(it['trail']); B, meta = problems(T, f't{i}'); sel = sys.argv[10] if len(sys.argv) > 10 else None; t0 = time.time()
for b, nm in zip(B, meta):
    if sel and not nm.endswith(sel): continue
    res, late = search([b], meta[nm][1] - 4, K, RD, OC, L, t, parts=parts, jobs=44, LV=LV); out = report(res, meta); print(nm, f'RD {RD} open {OC} K {K}: {len(out)} laps, parts out of time {late} of {parts}, {time.time()-t0:.0f} s', [(g['loans'], len(g['trail'])) for g in out[:6]], flush=True)
    if out: pickle.dump([dict(g, chain=it.get('chain', []) + [dict(trail=it['trail'], path=it.get('path'))]) for g in out], open(f'deep_{i}_{nm}_{RD}_{OC}.pkl', 'wb'))
