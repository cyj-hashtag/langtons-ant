"""xend.py : strips of the straight crossing when lap A adds one of the 448 defects j copies of V after its crossing (new left ends).  Writes emt.pkl (defects alone) and xend.pkl"""
import pickle, lzma, sys, time; from xvar import *
E = pickle.loads(lzma.open('data/wd54.pkl.xz').read())
if __name__ == '__main__':
    out = []; seen = set()
    for i, e in enumerate(E):
        t = sorted(tuple(z) for z in e['emits'])
        if t: out.append(dict(trail=t, name=f'e{i}'))
    pickle.dump(out, open('emt.pkl', 'wb')); print(len(out), 'defects with a trail'); out = []; bad = 0; t0 = time.time(); hA = path(before(pA, V * 34), V * 34 + mA + 'R')[-1][2]; print('heading after the crossing', hA, 'headings of the defects', sorted({e['h'] for e in E})); B = laps(C[1], 0)[1]; b0 = B[0][0] - B[0][1]; part, parts = int(sys.argv[1]), int(sys.argv[2])
    for i, e in list(enumerate(E))[part::parts]:
        for j in range(3):
            wA = V * 34 + mA + V * j + e['word'] + V * 16; PA = path(before(pA, V * 34), wA); b = consistent([PA, B], S); 
            if b[0]: bad += 1; continue
            xe = PA[-1][0] - PA[-1][1]; t = [z for z in sorted((x - y, y) for x, y in trail([PA, B], S)) if xe + 24 < z[0] < b0 - 20]
            if t and canon(t) not in seen: seen.add(canon(t)); out.append(dict(trail=t, name=f'x{i}.{j}', e=i, j=j))
    pickle.dump(out, open(f'xend_{part}.pkl', 'wb')); print(part, len(out), 'strips,', bad, 'with wrong readings', f'{time.time()-t0:.0f} s; squares', sorted(len(o['trail']) for o in out)[:10], 'widths', sorted(o['trail'][-1][0] - o['trail'][0][0] for o in out)[:10])
