"""plus.py in.pkl RD OC KA seconds [first last] : which strips can a wall going west cross?  prints the names; writes plus_<in>.pkl"""
import sys, pickle, time; from quick2 import test
I = pickle.load(open(sys.argv[1], 'rb')); RD, OC, KA, t = map(int, sys.argv[2:6]); a, z = (int(sys.argv[6]), int(sys.argv[7])) if len(sys.argv) > 7 else (0, len(I)); I = I[a:z]; t0 = time.time(); r = test(I, RD, OC, KA, t); G = [dict(it, signs=q) for it, q in zip(I, r) if '+' in q]
print(f'{sys.argv[1]} [{a}:{z}] channel {RD},{OC} KA {KA}: {len(G)} of {len(I)} crossable, {sum(q.count("?") for q in r)} alignments open; {time.time()-t0:.0f} s', ' '.join(g['name'] + g['signs'] for g in G[:40]), flush=True); pickle.dump(G, open(f'plus_{sys.argv[1]}', 'wb'))
