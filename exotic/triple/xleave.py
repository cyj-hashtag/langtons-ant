"""xleave.py out.txt dhi dlo : follows both laps of the double spiral up to every first reading in their crossing (diagonals dhi..dlo), leaves there; both laps free from then on (n = 2)"""
import pickle, sys
pa, pb = pickle.load(open('xd.pkl', 'rb')); hi, lo = int(sys.argv[2]), int(sys.argv[3]); start = -112                       # both prefixes begin on diagonal ~start
def begin(P):
    """first index from which the path is beyond diagonal `start`, entered vertically"""
    m = 10**9
    for i, (x, y, h, c) in enumerate(P):
        m = min(m, x - y)
        if m <= start and h % 2 == 0: return i
ia, ib = begin(pa), begin(pb); X = 60 - pa[ia][0]; Y = -30 - pa[ia][1]; Y += (X + Y) % 2; par = (pa[ia][0] + pa[ia][1]) % 2; paths = [pa[ia:], pb[ib:]]; X += par
# order in which the passes are advanced: by smallest diagonal so far, then by step
ev = []
for k, P in enumerate(paths):
    m = 10**9
    for i, (x, y, h, c) in enumerate(P): ev.append((-m if i else -10**9, i, k)); m = min(m, x - y)
ev.sort(); idx = [0, 0]; seen = [set(), set()]; out = []; W = [''.join(p[3] for p in P) for P in paths]; H = [f'{P[0][0] + X} {P[0][1] + Y} {P[0][2]}' for P in paths]
for a, i, k in ev:
    x, y, h, c = paths[k][i]; idx[k] = i; d = x - y
    if (x, y) not in seen[k]:
        seen[k].add((x, y))
        if lo <= d <= hi and min(idx) > 130:
            w = [W[j][:idx[j]] for j in (0, 1)]; w[k] = W[k][:i] + ('R' if c == 'L' else 'L'); out.append(f"C x{k}.{i}.{d} 2 2 2 0 0 \n{H[0]} {w[0]}\n{H[1]} {w[1]}\n")
    idx[k] = i + 1
    if d < lo - 30: break
open(sys.argv[1], 'w').write(''.join(out)); print(len(out), 'exits; shift', (X, Y), 'crossing near', (-112 + X, 70 + Y))
