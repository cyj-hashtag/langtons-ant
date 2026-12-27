"""kit3.py : all parts with positions relative to their anchor (modulo (2,2)); writes kit3.pkl.
c2[outer]  : compact second laps (start = corner - (1,3)):  word, move, third = laps going west across the rest (rel to the corner)
ww[outer]  : pairs of laps going west across the corner's trail: rel, word, move, third
w1[outer]  : single laps going west across the corner's trail
xa         : lap A at the crossing: rel to pX, word, move, third (rel to pX);  plain: lap A with nobody inside
kw         : climb + crossing word of lap B: start rel to pX, word, move (heading 0 -> 1)"""
from parts import *; import os
pX, pW = KQ['pX'], KQ['pW']; SH = 110; pX = (pX[0], pX[1] - SH); pW = (pW[0], pW[1] - SH); out = dict(c2={}, ww={}, w1={}, xa=[], plain=[], kw=[])
n2 = lambda v: (lambda j: (v[0] - 2 * j, v[1] - 2 * j))(v[1] // 2)             # normal form modulo (2,2)
for o in pickle.load(open(T3 + 'tri/C2.pkl', 'rb')): out['c2'].setdefault(o['outer'], []).append(dict(word=o['word'], move=o['move'], third=[dict(rel=n2(t['rel']), word=t['word'], move=t['move']) for t in o['third']]))
def thirds(g, base):
    r = []
    for q in g['third']:
        if len(q) < 6: continue
        t3 = shift_of(g['trail'], q[6]); p3, m3, d3 = lapwest(q[4], q[5], t3); r.append(dict(rel=n2((p3[0] - base[0], p3[1] - base[1])), word=m3, move=d3))
    return r
for f in ('jr_cmp_0_west57_54.pkl.xz',):
    for g in pickle.loads(lzma.open(T3 + 'tri/' + f).read()): c = anchor(g['src'], g['medium']); p, m, d = lapwest(g['start'], g['w'], c); out['ww'].setdefault(g['src'], []).append(dict(rel=n2(p), word=m, move=d, third=thirds(g, c)))
seen = set()
for g in pickle.loads(lzma.open(T3 + 'tri/w2.pkl.xz').read()):
    c = anchor(g['first'], g['medium']); p, m, d = lapwest(g['start'], g['w'], c); r = n2(p); k = (g['first'], r[0] % 4, r[1], d[0] % 4, d[1] % 4)
    if (k, len(m)) in seen: continue
    seen.add((k, len(m))); out['w1'].setdefault(g['first'], []).append(dict(rel=r, word=m, move=d))
for f in ('jx_30_303_5754_all.pkl.xz', 'jx_30_303_5754.pkl'):
    if not os.path.exists(T3 + 'tri/' + f) and not os.path.exists(T3 + f): continue
    G = pickle.loads(lzma.open(T3 + 'tri/' + f).read()) if f.endswith('xz') else pickle.load(open(T3 + f, 'rb'))
    for g in G:
        i, a, m, b = cutw(g['w']); p = end(g['start'], g['w'][:i + 32 * a]); e = disp(m, 0); out['xa'].append(dict(rel=(p[0] - pX[0], p[1] - pX[1]), word=m, move=(e[0], e[1]), third=thirds(g, pX)))
    break
Q = pickle.load(open(T3 + 'straight_cross.pkl', 'rb')); p = end(Q['startA'], V * Q['a']); e = disp(Q['A'], 0); out['plain'].append(dict(rel=(p[0] - pX[0], p[1] - pX[1]), word=Q['A'], move=(e[0], e[1])))
w = Q['B1'] + Q['B2']; e = disp(w, 0); out['kw'].append(dict(rel=(pW[0] - pX[0], pW[1] - pX[1]), word=w, move=(e[0], e[1]), head=e[2]))
pickle.dump(out, open(T3 + 'tri/kit3.pkl', 'wb'))
print({k: (len(v) if isinstance(v, list) else {a: len(b) for a, b in v.items()}) for k, v in out.items()}); print('lap A', [(x['rel'], len(x['word']), x['move'], [(t['rel'], t['move'], len(t['word'])) for t in x['third']]) for x in out['xa'][:3]]); print('plain', [(x['rel'], len(x['word']), x['move']) for x in out['plain']], 'lap B', [(x['rel'], len(x['word']), x['move'], x['head']) for x in out['kw']])
for c in ('c4', 'O'): print('two laps west,', c, [(x['rel'], x['move'], len(x['word']), [(t['rel'], t['move'], len(t['word'])) for t in x['third']]) for x in out['ww'][c][:8]])
