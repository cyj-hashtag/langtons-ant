import pickle, lzma; from collections import Counter; from west import *; from sols import path, trail
Z = pickle.loads(lzma.open('data/three.pkl.xz').read()); print(len(Z), Z[0].keys()); c = Counter(); c3 = Counter()
def count(w, st, M):
    """turns R - L between whole copies of V; squares left and squares before"""
    P = settle(path(st, w)); N = trail([P], S, M); xe = P[-1][0] - P[-1][1]; xs = P[0][0] - P[0][1]; rest = [z for z in N if xe + 24 < z[0] - z[1] < xs - 24]; return len(rest), len(M.c), rest
for o in Z:
    a, b = o['lap2'], o['lap3']; r, m, _ = count(a['w'], a['start'], a['medium']); c[m, r, len(a['trail'])] += 1; r, m, _ = count(b['w'], b['start'], b['medium']); c3[m, r, len(b['trail'])] += 1
print('lap 2: (before, left, noted)', c); print('lap 3:', c3)
o = Z[0]['lap2']; print(sorted((x - y, y) for x, y in o['medium'].c)); print(o['trail'])
w = o['w']; print('R - L of the whole word', w.count('R') - w.count('L'), 'of V', V.count('R') - V.count('L'))
