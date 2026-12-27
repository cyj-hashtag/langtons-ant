"""partA.py : short versions of part A: 113 turns of crossing + head + quick way out + climbing pieces, ending on the same wall as before"""
import sys, pickle, lzma, itertools, time; from ring2 import *; from inner import ends; sys.path.insert(0, T3); from ring1 import runs, disp
seg, h0 = pickle.load(open('step1.pkl', 'rb')); Q = pickle.load(open('parts.pkl', 'rb')); WA = Q['WA']; X = WA[:Q['s']]; I = pickle.load(open('inner.pkl', 'rb')); uJ, pJ, qJ = I['J']; E = pickle.loads(lzma.open(T3 + 'data/wd54.pkl.xz').read()); t0 = time.time()
H = {}                                                         # heads: word -> displacement in the frame north -> west
for q in pickle.load(open(T3 + 'lap2.pkl', 'rb')):
    u, p, z = ends(q['path']); k = (pJ[1] - p[1]) // 4
    if p[0] != pJ[0]: continue
    u = u[32 * k:] if k > 0 and u.startswith(V * k) else V * (-k) + u if k < 0 else u; H[u] = disp(u, pJ[2])[:2]
gA = disp(WA[Q['s']:], pJ[2])[:2]; gJ = disp(uJ, pJ[2])[:2]; print('A after the crossing moves', gA, 'J', gJ); mv = {}
for e in E: mv.setdefault(e['move'], []).append(e)
for v in mv.values(): v.sort(key=lambda e: e['turns'])
def candidates(g, most=760):
    out = set()
    for u, z in H.items():
        need = g[1] - z[1]; C = [(m,) for m in mv if m[1] == need] + [c for c in itertools.product(mv, repeat=2) if c[0][1] + c[1][1] == need and sum(mv[m][0]['turns'] for m in c) < 420] + ([()] if need == 0 else [])
        for c in C:
            for ks in itertools.product(range(3), repeat=len(c)):
                x = z[0] + sum(m[0] for m in c) - 4 * sum(ks)
                if (x - g[0]) % 4: continue
                for es in itertools.product(*[mv[m][:2] for m in c]):
                    w = u + ''.join(V * k + e['word'] for k, e in zip(ks, es))
                    if len(w) < most: out.add((len(w), (x - g[0]) // 4, w))
    return sorted(out)
if __name__ == '__main__':
    C = candidates(gA, 1100); print(len(C), 'candidates, shortest', [z[:2] for z in C[:8]]); good = []; vert = (2, 4, 7, 9)
    for n, ext, w in C:
        s = list(seg); s[1] = (seg[1][0], 0, X + w); s[2] = (seg[2][0] + ext, 1, seg[2][2]); r, e = board(build(s, 7), h0)
        if r: good.append((n, ext, w)); print('ok: part A', len(X + w), 'turns instead of', len(WA), '; wall after it', ext, 'copies longer', f'{time.time()-t0:.0f} s', flush=True)
        if len(good) >= 4 or time.time() - t0 > 80: break
    if good: n, ext, w = good[0]; s = list(seg); s[1] = (seg[1][0], 0, X + w); s[2] = (seg[2][0] + ext, 1, seg[2][2]); pickle.dump((s, h0), open('step3.pkl', 'wb'))
