import base64, pickle; from cross_a import *; from collections import Counter
G = pickle.loads(base64.b64decode(open('ca1.b64').read())); g = G[0]; b, (sB, wB) = problem(16, 1); PA = settle(path(g['start'], g['w'])); PB = path(sB, wB); cnt = [Counter((x, y) for x, y, h, c in p) for p in (PA, PB)]
for k, p in enumerate((PA, PB)):
    seen = set()
    for i, (x, y, h, c) in enumerate(p):
        if (x, y) in seen: continue
        seen.add((x, y))
        if i < 130 or i > len(p) - 130: continue
        v = sum(cnt[q].get((x + 2 * j, y + 2 * j), 0) for q in range(2) for j in range(0 if q < k else 1, 140))
        if (v % 2) != (c == 'L'): print('wrong reading: lap', 'AB'[k], 'turn', i, 'of', len(p), 'square', (x, y), 'diagonal', x - y, 'needs', c)
print('A: start', PA[0][:3], 'crossing begins near', pX, 'diagonal', pX[0] - pX[1], '; end', PA[-1][:3], '; B begins', PB[0][:3], 'ends', PB[-1][:3]); w = g['w']; print('loans', g['loans'], 'row', g['row']); i = len(V) * 31
print('turns of A after its wall:', w[i - 32:]); 
N = trail([PA, PB], S); d = sorted((x - y, y) for x, y in N); lo, hi = -175, -60; c = {z for z in d}; print('left behind by both laps near the crossing (diagonals', lo, 'to', hi, '):', sum(lo < z[0] < hi for z in d)); print('  ' + ''.join('#' if (q, 1) in c else '.' for q in range(lo, hi))); print('  ' + ''.join('#' if (q, 0) in c else '.' for q in range(lo, hi)))
