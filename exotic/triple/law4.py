from law3 import *
Z = pickle.loads(lzma.open('data/three.pkl.xz').read()); c = Counter(); show = 2
for o in Z:
    for k in ('lap2', 'lap3'):
        g = o[k]; q = balance(g['w'], g['start'], g['medium']); noted = sorted(tuple(z) for z in g['trail']); a = set(q[5]); b = set(noted); c[k, len(b) - len(a), tuple(sorted(a ^ b))[:0]] += 1
        if show and a != b: show -= 1; print(k, 'before', q[0], 'left (wall cut)', q[1], 'noted', len(noted), 'R-L', q[2], 'only now', sorted(a - b), 'only noted', sorted(b - a), 'middle', q[3], 'move', q[4], 'medium', g['medium'].c and sorted((x - y, y) for x, y in g['medium'].c)[:3])
print(c)
