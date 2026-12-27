"""inner.py : compact inner corners behind O for a double spiral: head of J, quick way out, one or two climbing pieces, ending on the same wall as J (7 rows inside the outer wall).  Writes inner.pkl"""
import sys, pickle, lzma, itertools, time; sys.path.insert(0, 'D:/LangtonsAnt/exotic/triple'); T3 = 'D:/LangtonsAnt/exotic/triple/'
from lab import V, D
from sols import path, consistent, trail
from ring1 import runs, disp, corner_word
from patch import Trail
S = (2, 2); TO = pickle.load(open(T3 + 'o1.pkl', 'rb'))[0]['trail']; O, J = pickle.load(open(T3 + 'oj.pkl', 'rb'))
def ends(P):
    """word between the last whole V going north and the first whole V going west; poses at both places"""
    w = ''.join(p[3] for p in P); r = runs(w); a = [z for z in r if disp(V, P[z[0]][2])[:2] == (0, 4) and z[1] - z[0] >= 64]; b = [z for z in r if disp(V, P[z[0]][2])[:2] == (-4, 0) and z[0] >= a[-1][1] and z[1] - z[0] >= 64]; i, j = a[-1][1], b[0][0]; return w[i:j], P[i][:3], P[j][:3]
if __name__ == '__main__':
    uO, pO, qO = ends(O); uJ, pJ, qJ = ends(J); print('O: turns', len(uO), 'from', pO, 'to', qO, '| J: turns', len(uJ), 'from', pJ, 'to', qJ); goal = qJ
    L = [dict(path=q['path'], name=q['name']) for q in pickle.load(open(T3 + 'lap2.pkl', 'rb'))]
    for g in pickle.loads(lzma.open(T3 + 'data/l2_big.pkl.xz').read()): L.append(dict(raw=g))
    E = pickle.loads(lzma.open(T3 + 'data/wd54.pkl.xz').read()); heads = {}
    for q in L[:11]:
        u, p, z = ends(q['path']); assert p == pJ or (p[0] == pJ[0] and (p[1] - pJ[1]) % 4 == 0), (p, pJ); 
        if p != pJ: k = (pJ[1] - p[1]) // 4; u = u[32 * k:] if k > 0 and u.startswith(V * k) else V * (-k) + u if k < 0 else None
        if u: heads[u] = z
    print(len(heads), 'heads; ways out (relative to J\'s way out):', sorted((z[0] - goal[0], z[1] - goal[1], len(u)) for u, z in heads.items()))
    w0 = V * 9; st = path((0, 0, pJ[2]), w0 + 'R')[-1]; start = (pJ[0] - st[0], pJ[1] - st[1], pJ[2]); out = []; t0 = time.time(); moves = {}
    for e in E: moves.setdefault(e['move'], []).append(e)
    for v in moves.values(): v.sort(key=lambda e: e['turns'])
    for u, z in heads.items():
        need = goal[1] - z[1]
        combos = [(m,) for m in moves if m[1] == need] + [c for c in itertools.product(moves, repeat=2) if c[0][1] + c[1][1] == need and sum(moves[m][0]['turns'] for m in c) < 330]
        if need == 0: combos.append(())
        for c in combos:
            for ks in itertools.product(range(0, 3), repeat=len(c)):
                x = z[0] + sum(m[0] for m in c) - 4 * sum(ks)
                if (x - goal[0]) % 4: continue
                for es in itertools.product(*[moves[m][:2] for m in c]):
                    w = u
                    for k, e in zip(ks, es): w += V * k + e['word']
                    if len(w) > 760: continue
                    out.append((len(w), x, w))
    out = sorted(set(out)); print(len(out), 'candidates', f'{time.time()-t0:.0f} s'); good = []
    for n, x, w in out:
        P = path(start, w0 + w + V * 14); bad, tot = consistent([P], S, TO)
        if bad == 0: d = P[len(w0 + w)][:3]; good.append(dict(word=w, turns=n, move=(d[0] - pJ[0], d[1] - pJ[1]), path=P)); print('ok:', n, 'turns instead of', len(uJ), 'moves', good[-1]['move'], 'instead of', (qJ[0] - pJ[0], qJ[1] - pJ[1]))
        if len(good) >= 12 or time.time() - t0 > 60: break
    pickle.dump(dict(good=good, O=(uO, pO, qO), J=(uJ, pJ, qJ)), open(T3 + 'small/inner.pkl', 'wb')); print(len(good), 'found', f'{time.time()-t0:.0f} s')
