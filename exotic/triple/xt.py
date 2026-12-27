"""xt.py : strips of the crossing (few climbs) followed by a chain of 1-3 slanted pieces, with 0-4 copies of V in every gap; writes xt.pkl"""
import pickle, itertools, sys; from xvar import *
from concurrent.futures import ProcessPoolExecutor
E = None
def one(a):
    ci, gaps, tail = a; B = laps(C[ci], 0)[1]; b0 = B[0][0] - B[0][1]; ex = pickle.load(open('texit.pkl', 'rb')); w = ''
    for g in gaps: w += V * g + T
    w = V * 34 + mA + w + (ex if tail else '') + V * 16; PA = path(before(pA, V * 34), w); b = consistent([PA, B], S)
    if b[0]: return None
    xe = PA[-1][0] - PA[-1][1]; t = [z for z in sorted((x - y, y) for x, y in trail([PA, B], S)) if xe + 24 < z[0] < b0 - 20]; return dict(trail=t, name=f'c{ci}T{"".join(map(str, gaps))}{"x" if tail else ""}', climb=ci, gaps=gaps, tail=tail)
if __name__ == '__main__':
    import lzma; em = pickle.loads(lzma.open('data/wd54.pkl.xz').read()); e1 = em[1]['word']; assert T in e1; k = e1.index(T); print('e1 = ', k, '+ T +', len(e1) - k - 98); pickle.dump(e1[k + 98:], open('texit.pkl', 'wb')); J = [(ci, g, x) for ci in range(6) for n in (1, 2, 3) for g in itertools.product(range(5), *[range(1 if 0 else 0, 3)] * (n - 1)) for x in (0, 1)]
    with ProcessPoolExecutor(12) as ex: R = list(ex.map(one, J, chunksize=8))
    out = []; seen = set()
    for r in R:
        if r and r['trail'] and canon(r['trail']) not in seen: seen.add(canon(r['trail'])); out.append(r)
    print(len(J), 'words,', sum(r is None for r in R), 'with wrong readings,', len(out), 'strips'); pickle.dump(out, open('xt.pkl', 'wb'))
