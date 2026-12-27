"""channel.py : complete search for a lap that comes up a right wall, gets through a given trail and leaves on a top wall, with every open reading closed within RD diagonals and at most OC open at a time.
problems(T, name): the four alignments of the trail"""
import sys, pickle, time
from cross import *
from wprob import north
from patch import Trail
def problems(T, name, before=10):
    lo, hi = T.span(); lo, hi = int(lo), int(hi); w = walls('r', 0)[0]; B = []; meta = {}
    for ty in (0, 1):
        for a in range(4):
            tx = 24 - hi + a + ty
            if (tx + ty) % 2: continue
            Ts = T.shift(tx, ty); h2 = max(x - y for x, y in Ts.c); (x, y, h), t, first = north(w, -h2 - before - 44, 11); nm = f'{name}.{ty}{a}'; B.append(f"C {nm} 1 2 2 2 {len(Ts.c)} " + ' '.join(f'{u} {v}' for u, v in sorted(Ts.c)) + f"\n{x} {y} {h} {t}\n"); meta[nm] = (Ts, min(x - y for x, y in Ts.c), h2)
    return B, meta
def search(B, DS, K, RD, OC, L, t, parts=44, jobs=44, LV=24):
    d = tempfile.mkdtemp(prefix='ch', dir='/dev/shm'); J = []
    for i, b in enumerate(B): open(f'{d}/{i}.txt', 'w').write(b); J += [(f'{d}/{i}.txt', p) for p in range(parts)]
    def one(j):
        p = subprocess.Popen(['./wave', j[0], str(K), '4', '0', str(L), str(OC), str(j[1]), str(parts)], stdout=subprocess.PIPE, text=True, env=dict(os.environ, RD=str(RD), DS=str(DS), LV=str(LV)))
        try: return p.communicate(timeout=t)[0], 0
        except subprocess.TimeoutExpired: p.kill(); return p.communicate()[0], 1
    with ThreadPoolExecutor(jobs) as ex: outs = list(ex.map(one, J))
    subprocess.run(['rm', '-rf', d]); res = []; late = sum(o[1] for o in outs)
    for o, _ in outs:
        name = ln = None
        for l in o.split('\n'):
            if ': solutions' in l: name = l.split(':')[0]
            elif l.startswith('  SOL'): ln = int(re.search(r'loans (\d+)', l).group(1))
            elif l.startswith('    W'): f = l.split(); res.append((name, ln, (int(f[1]), int(f[2]), int(f[3])), f[4]))
    return res, late
def report(res, meta, T0name=''):
    out = []; seen = set()
    for name, ln, st, w in res:
        Ts, lo, hi = meta[name]; P = settle(path(st, w)); bad, tot = consistent([P], S, Ts)
        if bad: continue
        N = trail([P], S, Ts); xe = P[-1][0] - P[-1][1]; xs = P[0][0] - P[0][1]; c = sorted((x - y, y) for x, y in N if xe + 24 < x - y < xs - 24); k = (name, tuple(c), P[-1][1])
        if k in seen: continue
        seen.add(k); out.append(dict(name=name, medium=Ts, path=P, trail=c, loans=ln, row=P[-1][1], hi=hi, lo=lo))
    return out
if __name__ == '__main__':
    src, RD, OC, K, L, t = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6]); T = pickle.load(open(src + '.pkl', 'rb'))[0]['trail']; t0 = time.time(); B, meta = problems(T, src); DS = min(m[1] for m in meta.values()) - 4; res, late = search(B, DS, K, RD, OC, L, t, LV=int(os.environ.get('LEV', '24')), parts=int(os.environ.get('NP', '44'))); out = report(res, meta); pickle.dump(out, open(f'ch_{src}_{RD}_{OC}.pkl', 'wb'))
    print(f'{src} RD {RD} open {OC}: {len(res)} solutions, {len(out)} different and checked, parts out of time {late}, {time.time()-t0:.0f} s')
    for g in sorted(out, key=lambda g: len(g['trail']))[:12]: print('   ', g['name'], 'loans', g['loans'], 'trail', len(g['trail']), 'squares', (g['trail'][0][0], g['trail'][-1][0]) if g['trail'] else None, 'row', g['row'])
