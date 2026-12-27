"""fast.py : all combinations of corner types for a double spiral, wall lengths by exact integer equations (displacements only)"""
import sys, pickle, itertools, time; from fractions import Fraction; from assemble import *; from ring1 import corner_word; from partA import H as HJ
hN, S1 = 1, (2, 2)
def dsp(w, h=hN): x, y, h2 = disp(w, h); return (x, y), (h2 - h) % 4
F = pickle.load(open(T3 + 'fam.pkl', 'rb')); OUT = {'c': {}, 'o': {}}          # outer corners by type and class
for q in F:
    try: u, d, h, h2 = corner_word(q['path'])
    except IndexError: continue
    ty = 'c' if (d[0] + d[1]) % 4 == 3 else 'o'; k = (d[0] % 4, d[1] % 4)
    if k not in OUT[ty] or len(u) < len(OUT[ty][k][0]): OUT[ty][k] = (u, d)
INN = {'c': [], 'o': []}                                       # inner corners: (turns, delta, word, displacement)
for h in S23['H']:
    d = (h['z'][0] - h['p'][0], h['z'][1] - h['p'][1]); de = 26 - d[1]
    if de % 2 == 0: INN['c'].append((len(h['word']), de, h['word'], d))
mv = {}
for e in E: mv.setdefault(e['move'], []).append(e)
for v in mv.values(): v.sort(key=lambda e: e['turns'])
def ext(base, rise, valid):
    """add climbing pieces to heads: base = list of (word, displacement), delta = rise - dy; valid(dx, delta)"""
    out = {}
    for u, d in base:
        for m in [None] + list(mv):
            for k in ((0,) if m is None else (0, 1, 2)):
                w = u if m is None else u + V * k + mv[m][0]['word']; x, y = d if m is None else (d[0] - 4 * k + m[0], d[1] + m[1]); de = rise - y
                if de % 2 or not -14 <= de <= 20 or not valid(x, de): continue
                if de not in out or len(w) < out[de][0]: out[de] = (len(w), de, w, (x, y))
    return out
# J leads to the same wall for displacement (-146,49): delta 0; in general x = -146 + delta mod 4
IO = ext([(u, dsp(u)[0]) for u in HJ], 49, lambda x, de: (x + 146 - de) % 4 == 0)
# behind c4 the same with rise 26: heads with delta 6 have x = -19
IC = ext([(z[2], z[3]) for z in INN['c']], 26, lambda x, de: (x + 19 - (de - 6)) % 4 == 0)
if __name__ == '__main__':
    print('outer corners', {t: {k: (len(v[0]), v[1]) for k, v in o.items()} for t, o in OUT.items()}); print('inner corners behind O  (delta: turns, move):', {k: (v[0], v[3]) for k, v in sorted(IO.items())}); print('inner corners behind c4 (delta: turns, move):', {k: (v[0], v[3]) for k, v in sorted(IC.items())})
    pickle.dump(dict(OUT=OUT, IO=IO, IC=IC), open('kit.pkl', 'wb'))
