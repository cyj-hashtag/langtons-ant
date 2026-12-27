"""hits.py NAME : checks the hits of the card (NAME.out) in a large window, finds period and trail, keeps the different ones in NAME.pkl"""
import sys, pickle, collections, time
import prob
from patch import *
from lab import V
def strip_v(w):
    """turns of a pass without the whole copies of V at both ends"""
    i = 0
    best = None
    for a in range(32):
        r = V[a:] + V[:a]; n = 0
        while w.startswith(r, 32 * n): n += 1
        if best is None or n > best[0]: best = (n, r)
    w = w[32 * best[0]:]; b2 = None
    for a in range(32):
        r = V[a:] + V[:a]; n = 0
        while n * 32 < len(w) and w.endswith(r, 0, len(w) - 32 * n): n += 1
        if b2 is None or n > b2[0]: b2 = (n, r)
    return w[:len(w) - 32 * b2[0]]
def analyse(p, R, vi, flips, cycles, TL):
    """returns None or dict(period, trail, words)"""
    done, pics, words = simulate(p, R, vi, flips, cycles, TL, True); n = len(p.v[0].passes)
    if done < cycles * n: return dict(done=done)
    W, cx, cy = R['W'], R['cx'], R['cy']
    for q in range(1, 13):
        if all((pics[-1 - j][cy - 40:cy + 30, cx - 40:cx + 30] == pics[-1 - j - q][cy - 40:cy + 30, cx - 40:cx + 30]).all() for j in range(2)) and words[-n:] == words[-n - q * n:len(words) - q * n]: break
    else: return dict(done=done, period=0)
    g = pics[-1]; z = [(x - cx, y - cy) for y, x in zip(*np.nonzero(g))]; a = -2 * q * 4 - 40; box = {(x, y) for x, y in z if a <= y < a + 2 * q and x < -14}; T = Trail(box, 2 * q); ok = all(((x, y) in set(z)) == T.at(x, y) for y in range(a - 2 * q, a + 2 * q) for x in range(y - 40, min(y + 40, -14)))
    return dict(done=done, period=q, trail=T if ok else None, words=[strip_v(w) for w in words[-n * q:]], lens=[len(w) for w in words[-n * q:]])
if __name__ == '__main__':
    name = sys.argv[1]; p = getattr(prob, name)(*sys.argv[2:]); R = p.raster(**prob.BIG[name]); out = {}; t = time.time(); c = collections.Counter()
    for l in open(name + '.out'):
        if time.time() - t > 55: print('time is up'); break
        s1, s2, i, n = map(int, l.split()); v, f = blob(s1, s2, i, len(p.v), *prob.BLOB[name]); r = analyse(p, R, v, f, 40, 20000); c[(r['done'], r.get('period'))] += 1
        if r.get('trail'):
            key = tuple(sorted(r['words']));
            if key not in out: out[key] = dict(r, variant=v, flips=f, seen=0, seeds=(s1, s2, i))
            out[key]['seen'] += 1
    print('hits by (good passes, period):', dict(c)); L = sorted(out.values(), key=lambda r: len(r['trail'].c)); pickle.dump(L, open(name + '.pkl', 'wb'))
    for r in L: print(f"seen {r['seen']}  period {r['period']}  trail {len(r['trail'].c)} squares per {2*r['period']} rows, across {r['trail'].span()}  turns {[len(w) for w in r['words']]}  variant {r['variant']}")
