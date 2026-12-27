import base64, pickle, sys; sys.path.insert(0, '.'); from collections import Counter; from sols import path, consistent
class U(pickle.Unpickler):
    pass
G = pickle.loads(base64.b64decode(open('jx2.b64').read())); g = G[0]; from bfs import settle
PA = settle(path(g['start'], g['w'])); PB = path(*g['B']); print('A', PA[0][:3], '->', PA[-1][:3], len(PA), ' B', PB[0][:3], '->', PB[-1][:3], len(PB)); cnt = [Counter((x, y) for x, y, h, c in p) for p in (PA, PB)]
for k, p in enumerate((PA, PB)):
    seen = set()
    for i, (x, y, h, c) in enumerate(p):
        if (x, y) in seen: continue
        seen.add((x, y))
        if i < 130 or i > len(p) - 130: continue
        v = sum(cnt[q].get((x + 2 * j, y + 2 * j), 0) for q in range(2) for j in range(0 if q < k else 1, 200))
        if (v % 2) != (c == 'L'): print('lap', 'AB'[k], 'turn', i, 'of', len(p), (x, y), 'diagonal', x - y)
