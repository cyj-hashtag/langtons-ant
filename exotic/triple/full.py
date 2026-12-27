import sys, time; from fam2 import *
src, dst, RD, OC, t, LV, parts = sys.argv[1], sys.argv[2], *map(int, sys.argv[3:8]); cl = [(int(z[0]), int(z[1])) for z in sys.argv[8].split(',')] if len(sys.argv) > 8 and sys.argv[8] != 'all' else None; I = pickle.load(open(src, 'rb'))
if len(sys.argv) > 9: I = [q for q in I if str(q.get('name')) in sys.argv[9].split(',')]
t0 = time.time(); out, late = go(I, cl, RD, OC, 80, 1200, t, LV=LV, parts=parts); pickle.dump(out, open(dst, 'wb')); print(f'{src} channel {RD},{OC}: {len(out)} ways, late {({k: v for k, v in late.items() if v})} of {parts}; {time.time()-t0:.0f} s', sorted((len(g['trail']), g['loans'], g['row'], g['cls']) for g in out)[:12])
