import sys, time; from west import *; from laps import many
I = pickle.load(open('cuts.pkl', 'rb')); RD, OC, t = map(int, sys.argv[2:5]); t0 = time.time()
out, late = (wmany(I, RD, OC, 60, 900, t, maxsol=100) if sys.argv[1] == 'west' else many(I, RD, OC, 80, 1000, t, maxsol=100)); print(sys.argv[1], (RD, OC), f'{time.time()-t0:.0f} s'); L = {}
for it, o, l in zip(I, out, late): L.setdefault(it['name'][0], []).append(f"{it['name'][1:]}:{len(o)}" + ('?' * l))
for k, v in L.items(): print('  ', k, ' '.join(v))
