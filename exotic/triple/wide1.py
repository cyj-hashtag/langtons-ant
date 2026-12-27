"""wide1.py in.pkl item RD OC seconds threads TB : one strip, the two different alignments one after the other, all threads on one problem"""
import sys; from one import *
I = pickle.load(open(sys.argv[1], 'rb')); it = I[int(sys.argv[2])]; RD, OC, sec, NT, TB = map(int, sys.argv[3:8]); B, meta = probs(it)
for k in (0, 1):
    nm, b, lo = B[k]; sol, end, P = lap(b, lo, RD, OC, 12, sec, NT, TB, tag=f'w{RD}{OC}{k}'); print(f"{it['name']} channel {RD},{OC} {nm}:", len(sol), 'solutions', end, '| alive', ' '.join(f'{d}:{P.get(d, 0)}' for d in range(33, -8, -2)), flush=True)
    if sol: pickle.dump(sol, open(f'wide1_{RD}{OC}_{k}.pkl', 'wb'))
