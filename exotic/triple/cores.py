"""cores.py : strips the slanted pieces (8 squares) off the left ends of the rests and shows what remains: where the lap really stepped out of the old trail"""
import base64, lzma, pickle, sys; from collections import Counter
o = pickle.loads(lzma.decompress(base64.b64decode(open('rests.b64').read())))
A = {(0, 1), (1, 0), (3, 1), (4, 0), (5, 1), (6, 1), (7, 0), (7, 1)}; U = {(0, 1), (1, 0), (3, 1), (4, 0), (5, 1), (6, 0), (6, 1), (7, 0)}
def norm(c): l = c[0][0]; return {(d - l, y) for d, y in c}
def swap(s): return {(d, 1 - y) for d, y in s}
units = [frozenset(z) for z in (A, U, swap(A), swap(U))]
def core(c):
    k = 0; s = set(map(tuple, c))
    while s:
        l = min(z[0] for z in s); w = {(d - l, y) for d, y in s if d < l + 8}; hit = [u for u in units if u == w]
        if not hit: break
        s = {z for z in s if z[0] >= l + 8}; k += 1
    return k, sorted(s)
def left(c, w): l = c[0][0]; a = tuple(sorted((d - l, y) for d, y in c if d < l + w)); b = tuple(sorted((d - l, 1 - y) for d, y in c if d < l + w)); return min(a, b)
pic = lambda e, w: ' / '.join(''.join('#' if (d, y) in e else '.' for d in range(w)) for y in (0, 1))
out = []
for f in o:
    C = [core(i['trail']) for i in o[f]]; print(f, 'copies taken off', sorted(Counter(k for k, c in C).items()), 'nothing left', sum(not c for k, c in C))
    for w in (8, 14):
        T = Counter(left(c, w) for k, c in C if c); print('  core left ends of width', w, len(T)); 
        for e, n in T.most_common(8): print('      ', pic(e, w), n)
    for c in {tuple(c) for k, c in C if c}: out.append(dict(trail=list(c), name=f))
print(len(out), 'different cores', sorted(Counter(i['trail'][-1][0] - i['trail'][0][0] + 1 for i in out).items())[:20]); pickle.dump(out, open('cores.pkl', 'wb'))
