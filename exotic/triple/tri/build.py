"""build.py : a triple spiral from the parts of kit3.pkl.  One cycle = three laps: A1 (place 1 -> 2), A2 (2 -> 3), C (3 -> 1).  On the top side lap C first crosses A2, then A1.
All positions are exact squares; frame of a corner: laps arrive going north, leave going west; next frame = quarter turn: (x,y) -> (y,-x)."""
import sys, pickle, itertools, random, time; from steep import *; K3 = pickle.load(open(T3 + 'tri/kit3.pkl', 'rb'))
MV = {k: disp(w, 1)[:2] for k, w in WORD.items()}; KW = K3['kw'][0]; PL = K3['plain'][0]
class Bad(Exception): pass
def div4(a, what):
    if a % 4: raise Bad(what + ' mod 4')
    return a // 4
def cross(a, anchor, W, what):
    """lap going west in state a meets a strip with this anchor: number of copies of V before the word, end state"""
    r = (anchor[0] + W['rel'][0], anchor[1] + W['rel'][1]); d = a[1] - r[1]
    if d % 2: raise Bad(what + ' row')
    n = div4(a[0] - r[0] - d, what); return n, (a[0] - 4 * n + W['move'][0], a[1] + W['move'][1])
def pick(a, anchor, L, what, key=None):
    best = None
    for W in L:
        try: n, e = cross(a, anchor, W, what)
        except Bad: continue
        c = key(W, n) if key else len(W['word'])
        if best is None or c < best[0]: best = (c, W, n, e)
    if best is None: raise Bad(what + ' no word')
    return best[1:]
def chain(a, strips, cost=lambda W: len(W['word']), gap=5, free=True):
    """strips = [(anchor, words, name)]; cheapest chain of words; the lap is innermost, so it may insert a slanted piece of its own (-9,+1) before any strip; returns [(start, word, name)], end state"""
    from functools import lru_cache
    @lru_cache(None)
    def best(i, cy, cd):
        if i == len(strips): return 0, None, 0
        an, L, nm = strips[i]; b = (None, None, 0)
        for t in ((0, 1) if free else (0,)):
            y, d = (cy + t) % 2, (cd + 2 * t) % 4
            for k, W in enumerate(L):
                r = (an[0] + W['rel'][0], an[1] + W['rel'][1])
                if (y - r[1]) % 2 or (d - (r[0] - r[1])) % 4: continue
                c = best(i + 1, (y + W['move'][1]) % 2, (d + W['move'][0] - W['move'][1]) % 4)[0]
                if c is None: continue
                c += cost(W) + 98 * t
                if b[0] is None or c < b[0]: b = (c, k, t)
        return b
    out = []
    for i, (an, L, nm) in enumerate(strips):
        c, k, t = best(i, a[1] % 2, (a[0] - a[1]) % 4)
        if c is None: raise Bad(f'{nm}: no chain')
        if t: out.append(((a[0] - 4 * gap, a[1]), climb1(0), 'own slanted piece of A2')); a = (a[0] - 4 * gap - 9, a[1] + 1)
        n, e = cross(a, an, L[k], nm); out.append(((a[0] - 4 * n, a[1]), L[k]['word'], nm)); a = e
    return out, a
nx = lambda q: (q[1], -q[0])                                     # into the next frame
def climb(R):
    """defects that lift a wall by R rows (nobody inside)"""
    if R < 0: raise Bad('climb down')
    if R == 0: return []
    for m in range(1, 6):
        if R >= m and (R - m) % 5 == 0: b = (R - m) // 5; return [b - (b // m) * (m - 1)] + [b // m] * (m - 1)
    raise Bad('climb')
def third_corner(x3, c, W, own, nmin, what):
    """lap in place 3 comes north on column x3, makes its own corner and goes west across the strip with anchor c: returns state at its own corner, copies before the crossing word, end state"""
    d = MV[own]; r = (c[0] + W['rel'][0], c[1] + W['rel'][1]); D = x3 + d[0] - r[0]                # crossing word starts at r + (2,2)j ; row = y3 + d1 ; x: x3 + d0 - 4n = r0 + 2j
    n = nmin
    while True:
        j2 = D - 4 * n
        if j2 % 2: raise Bad(what + ' column')
        y3 = r[1] + j2 - d[1]
        return (x3, y3), n, (r[0] + j2 + W['move'][0], r[1] + j2 + W['move'][1])
def spiral(ch, k12, n1, n2, La, Lb, n3=(6, 6, 6, 6), show=False):
    """ch: dict of choices; returns list of items (frame, start, heading, word, name) in the order of the walk"""
    it = {}; F = {}
    oUR, oUL, oLL, oLR, o12, o23 = ch['o']; A = ch['A']; c0 = (0, 0); q1 = MV[oUR]
    # lap A1 on the top side
    pX12 = (q1[0] - 4 * n1, q1[1]); I = [(0, c0, 1, WORD[oUR], 'corner 1'), (0, (pX12[0] + A['rel'][0], pX12[1] + A['rel'][1]), 0, A['word'], 'A1 through C')]; a = (I[-1][1][0] + A['move'][0], I[-1][1][1] + A['move'][1])
    s12 = (pX12[0] + KW['rel'][0], pX12[1] + KW['rel'][1]); nK12 = (s12[0] + KW['move'][0], s12[1] + KW['move'][1]); c12 = (nK12[0], nK12[1] + 4 * k12); W2 = ch['W2']; n, f1 = cross(a, c12, W2, 'A1 at corner 12'); I.append((0, (a[0] - 4 * n, a[1]), 0, W2['word'], 'A1 over corner 12'))
    TT = []
    for nt in ch.get('tt', ()): t = (f1[0] - 4 * nt, f1[1]); I.append((0, t, 0, climb1(0), 'slanted piece of A1')); TT.append(t); f1 = (t[0] - 9, t[1] + 1)
    qC = (c12[0] + MV[o12][0], c12[1] + MV[o12][1])
    # places 1 and 2 round the three other corners; place 1 = lap C, leaves the top side at qC
    P1 = [None] * 5; L1 = [La, Lb, None, None]; q = qC; outs = [oUL, oLL, oLR, oUR]
    # closing: c(4) must be (2,2) in frame 0 again
    def run(Lc, Ld):
        q = qC; r = []
        for z, L in zip(range(1, 5), (La, Lb, Lc, Ld)): v = nx(q); c = (v[0], v[1] + 4 * L); r.append(c); q = (c[0] + MV[outs[z - 1]][0], c[1] + MV[outs[z - 1]][1])
        return r
    r = run(0, 0); Lc = div4(2 - r[3][0], 'closing column'); r = run(Lc, 0); Ld = div4(2 - r[3][1], 'closing row'); C = run(Lc, Ld)
    if min(Lc, Ld) < 0: raise Bad('size')
    I3 = []                                                      # lap C in place 1
    for z in range(3): I3.append((z + 1, C[z], 1, WORD[outs[z]], f'corner {z+2}'))
    # lap A1 in place 2
    q = f1; g = []
    for z in range(4):
        v = nx(q); gap = C[z][0] - v[0]
        if gap % 2 == 0: raise Bad(f'gap parity {z}')
        if gap < 9: raise Bad(f'gap small {z}')
        p = (v[0], C[z][1] - gap - 2); L = div4(p[1] - v[1], f'place 2 corner {z}'); W = ch['c2'][z]; g.append(gap); I.append(((z + 1) % 4, p, 1, W['word'], f'place 2 corner {(z+1)%4+1}')) if z < 3 else None
        if z == 3: p2 = p
        q = (p[0] + W['move'][0], p[1] + W['move'][1])
    # lap A2 : place 2 at UR, then the top side
    W = ch['c2'][3]; II = [(0, p2, 1, W['word'], 'place 2 corner 1')]; q2 = (p2[0] + W['move'][0], p2[1] + W['move'][1]); pX23 = (q2[0] - 4 * n2, q2[1]); II.append((0, (pX23[0] + PL['rel'][0], pX23[1] + PL['rel'][1]), 0, PL['word'], 'A2 through C')); a = (II[-1][1][0] + PL['move'][0], II[-1][1][1] + PL['move'][1])
    s23 = (pX23[0] + KW['rel'][0], pX23[1] + KW['rel'][1]); nK23 = (s23[0] + KW['move'][0], s23[1] + KW['move'][1]); tc = ch.get('tc', ()); need = s12[1] - len(tc) - MV[o23][1] - nK23[1]; k23 = div4(need, 'k23')
    if k23 < 0: raise Bad('k23 negative')
    c23 = (nK23[0], nK23[1] + 4 * k23); e23 = (c23[0] + MV[o23][0], c23[1] + MV[o23][1]); TC = []
    for nt in tc: t = (e23[0] - 4 * nt, e23[1]); TC.append(t); e23 = (t[0] - 9, t[1] + 1)
    n12 = div4(e23[0] - s12[0], 'C between the crossings')
    if n12 < 0: raise Bad('C between the crossings negative')
    strips = [(c23, K3['w1'][o23], 'A2 over corner 23')] + [(t, K3['t1'], 'A2 over slanted piece of C') for t in TC] + [(pX12, A['third'], 'A2 over crossing 12'), (c12, W2['third'], 'A2 over corner 12')] + [(t, K3['t1'], 'A2 over slanted piece of A1') for t in TT]
    X, a4 = chain(a, strips); II += [(0, st, 0, w, nm) for st, w, nm in X]
    # lap A2 in place 3
    q = a4; own = ch['own']; G = []
    for z in range(4):
        v = nx(q); x3 = v[0]; c = C[z] if z < 3 else (0, 0); best = None
        for o in ('c4', 'O'):
            for W in ch['c2'][z]['third']:
                try: s, n, e = third_corner(x3, c, W, o, n3[z], f'place 3 corner {z}'); L = div4(s[1] - v[1], 'x')
                except Bad: continue
                if best is None or len(W['word']) < best[0]: best = (len(W['word']), s, n, e, W, o)
        if best is None: raise Bad(f'place 3 corner {z}')
        _, s, n, e, W, o = best; J = II if z < 3 else III0; f = (z + 1) % 4; J.append((f, s, 1, WORD[o], f'place 3 own corner {f+1}')) if z < 3 else None
        d = MV[o]; w0 = (s[0] + d[0] - 4 * n, s[1] + d[1]); G.append(c[0] - x3)
        if z < 3: II.append((f, w0, 0, W['word'], f'place 3 over corner {f+1}'))
        else: III = [(0, s, 1, WORD[o], 'place 3 own corner 1'), (0, w0, 0, W['word'], 'place 3 over corner 1')]; q3 = e
        q = e
    # lap C on the top side: climb to the crossing 23
    R = s23[1] - q3[1]; bs = climb(R); x, y = q3; x -= 8
    for b in bs: III.append((0, (x, y), 0, climb1(b), f'climb {b}')); x += -9 - b - 8; y += 1 + 5 * b
    div4(x - s23[0], 'C at the climb'); III += [(0, s23, 0, KW['word'], 'C through A2'), (0, c23, 1, WORD[o23], 'corner 23')] + [(0, t, 0, climb1(0), 'slanted piece of C') for t in TC] + [(0, s12, 0, KW['word'], 'C through A1'), (0, c12, 1, WORD[o12], 'corner 12')]
    info = dict(k12=k12, k23=k23, gaps=g, G=G, climb=(R, bs), L=(La, Lb, Lc, Ld), n12=n12); return I + II + III + I3, info
III0 = []
