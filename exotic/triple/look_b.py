"""look_b.py : what the straight crossing of laps A and B leaves behind (B's corner far away: k large, so that its trail does not disturb)"""
import base64, pickle; from cross_a import *; from collections import Counter
G = pickle.loads(base64.b64decode(open('ca1.b64').read())); g = G[0]
def cutV(w):
    """word without the whole copies of V at both ends: (copies, middle, copies)"""
    a = 0
    while w.startswith(V): w = w[32:]; a += 1
    b = 0
    while w.endswith(V): w = w[:-32]; b += 1
    return a, w, b
x, y, h = g['start']; w = g['w']; a, m, b = cutV(w); print('A: copies before', a, 'middle', len(m), 'copies after', b, 'rest is not cut at a whole copy' if b == 0 else '')
# best cut: the end of the word is somewhere inside a copy
for e in range(32):
    a, m, b = cutV(w[:len(w) - e])
    if b >= 2: print('   cut', e, 'turns: middle', len(m), 'copies after', b); break
print(m)
if __name__ == '__main__':
    k = 40; bt, (sB, wB) = problem(k, 1); PB = path(sB, wB); PA = path(g['start'], V * a + m + V * 14); print('B: copies of V, then', len(r), len(Kx), 'then', k, 'copies north'); print('all readings right (order A, B):', consistent([PA, PB], S), ' order B, A:', consistent([PB, PA], S))
    N = trail([PA, PB], S); d = Counter(x - y for x, y in N); lo, hi = min(d), max(d); print('diagonals with squares left', lo, hi); c = {(x - y, y) for x, y in N}
    for u in range(-110, 60, 170): print(''.join('#' if (q, 1) in c else '.' for q in range(u, u + 170))); print(''.join('#' if (q, 0) in c else '.' for q in range(u, u + 170)))
    print('A ends at diagonal', PA[-1][0] - PA[-1][1], ' A crosses at', pX[0] - pX[1], ' B begins at diagonal', PB[0][0] - PB[0][1], 'ends', PB[-1][0] - PB[-1][1]); print('A row before', pX[1], 'after', [p for p in PA if p[2] == pX[2]][-1][:3])
