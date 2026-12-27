"""emit.py width RD OC t out.pkl : walls going west that swallow a small trail completely, turned round: walls going west on white ground that EMIT it.  Each emitter as a word between two straight walls (phase 0 of V)"""
import sys, time; from west import *; from swallow import turn_round
def vruns(w):
    out = []; i = w.find(V)
    while i >= 0:
        j = i + 32
        while w.startswith(V, j): j += 32
        out.append((i, j)); i = w.find(V, j)
    return out
def middle(P):
    """turns between the first and the last straight wall, both cut at phase 0; the pose at their beginning"""
    w = ''.join(p[3] for p in P); r = [z for z in vruns(w) if z[1] - z[0] >= 96]
    if len(r) < 2: return None
    i, j = r[0][1], r[-1][0]; return w[i:j], P[i][:3], P[j][:3]
if __name__ == '__main__':
    w, RD, OC, t = map(int, sys.argv[1:5]); import itertools; cl = [[(d, y) for d in range(w) if d % 2 == e] for e in (0, 1) for y in (0, 1)]; I = []; seen = set()      # only trails with equally many squares (mod 4) in the four classes can vanish
    for r in (1, 2):
        for t4 in itertools.product(*[list(itertools.combinations(c, r)) for c in cl]):
            c = tuple(sorted(z for u in t4 for z in u))
            if c[0][0] > 1 or canon(c) in seen: continue
            seen.add(canon(c)); I.append(dict(trail=sorted(c)))
    I = I[:int(os.environ.get('MAXT', '100000'))]
    t0 = time.time(); KK = int(os.environ.get('KK', '0')); out, late = wmany(I, RD, OC, KK, 900, t, maxsol=400); E = {}; n = 0
    for it, o in zip(I, out):
        for g in o:
            if g['trail']: continue
            n += 1; Q = settle(turn_round(g['path'])); bad, tot = consistent([Q], S); m = middle(Q)
            if bad or not m: continue
            u, a, b = m; k = (u, a[2])
            if k in E: continue
            N = trail([Q], S); xe = Q[-1][0] - Q[-1][1]; xs = Q[0][0] - Q[0][1]; c = sorted((x - y, y) for x, y in N if xe + 24 < x - y < xs - 24); E[k] = dict(word=u, h=a[2], move=(b[0] - a[0], b[1] - a[1]), emits=[(d - (a[0] - a[1]), (y - a[1]) % 2) for d, y in c], turns=len(u), swallowed=it['trail'])
    L = sorted(E.values(), key=lambda e: e['turns']); pickle.dump(L, open(sys.argv[5], 'wb')); print(f'{len(I)} trails, {sum(bool(o) for o in out)} crossed, {n} times without a rest, {len(L)} emitters; late {sum(late)}; {time.time()-t0:.0f} s'); print([(e['turns'], e['move'], len(e['emits'])) for e in L[:12]])
