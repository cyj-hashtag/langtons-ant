"""parts.py : geometry of the parts.  Frame of a corner: laps arrive going north (state: heading 1 at the beginning of a copy of V) and leave going west (heading 0); everything moves by (2,2) per cycle.  Positions of a strip are only defined up to (2,2)j."""
import sys, pickle, lzma; T3 = 'D:/LangtonsAnt/exotic/triple/'; sys.path.insert(0, T3)
from all3 import *; from collections import defaultdict
KQ = pickle.load(open(T3 + 'cross_kit.pkl', 'rb')); C4, O = KQ['c4'], KQ['O']; WORD = dict(c4=C4, O=O)
end = lambda p, w: path(p, w + 'R')[-1][:3]
def before(p, w):
    for h in range(4):
        e = end((0, 0, h), w)
        if e[2] == p[2]: return (p[0] - e[0], p[1] - e[1], h)
def disp(w, h): e = end((0, 0, h), w); return e
# strip of each outer corner, start of the corner word at (0,0) heading 1
STR = {}
for nm, w in WORD.items():
    P = path(before((0, 0, 1), V * 24), V * 24 + w + V * 24); xe, xs = P[-1][0] - P[-1][1], P[0][0] - P[0][1]; STR[nm] = Trail({z for z in trail([P], S) if xe + 24 < z[0] - z[1] < xs - 24}, 2)
def anchor(nm, Ts):
    """where does the corner word of the outer lap begin if its strip is Ts?  (modulo (2,2))"""
    return next((tx, ty) for ty in (0, 1) for tx in range(-160, 161) if STR[nm].shift(tx, ty).c == Ts.c)
def lapwest(st, w, t):
    """a lap that arrives going west: (start of the middle part minus t, middle word, displacement)"""
    i, a, m, b = cutw(w); p = end(st, w[:i + 32 * a]); e = disp(m, 0); return (p[0] - t[0], p[1] - t[1]), m, (e[0], e[1])
if __name__ == '__main__':
    print('c4 moves', disp(C4, 1), 'O moves', disp(O, 1), {k: len(v.c) for k, v in STR.items()}); G = pickle.loads(lzma.open(T3 + 'tri/north.pkl.xz').read()); cls = defaultdict(list); out = []
    for g in G:
        nm = g['src']; c = anchor(nm, g['medium']); i, a, m, b = cutw(g['w']); p = end(g['start'], g['w'][:i + 32 * a]); e = disp(m, 1); gx, gy = c[0] - p[0], c[1] - p[1]; k = gx // 2; rel = (gx - 2 * k, gy - 2 * k); th = []
        for q in g['third']:
            if len(q) < 6: continue
            t3 = shift_of(g['trail'], q[6]); p3, m3, d3 = lapwest(q[4], q[5], t3); th.append(dict(rel=(p3[0] - c[0], p3[1] - c[1]), word=m3, move=d3))         # relative to the start of the outer corner, modulo (2,2)
        out.append(dict(outer=nm, rel=rel, word=m, move=(e[0], e[1]), third=th, left=len(g['trail']))); cls[nm, rel].append(((e[0], e[1]), len(m), [((z['rel'][0] + z['rel'][1]) % 4, len(z['word'])) for z in th]))
    for k, v in cls.items(): print(k, len(v)); [print('    ', z) for z in sorted(v, key=lambda z: z[1])[:14]]
    pickle.dump(out, open(T3 + 'tri/C2.pkl', 'wb')); print(len(out), 'compact second laps, displacement classes (dx mod 4, dy mod 4)', Counter((o['outer'], o['move'][0] % 4, o['move'][1] % 4) for o in out))
