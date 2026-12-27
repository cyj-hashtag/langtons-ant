"""multi.py groups.pkl out.pkl RD OC K L seconds LV parts [classes] : walls going west behind many trails at once that agree on the right (x-y >= dc). groups.pkl: dict(dc, items=[dict(trail, ...)])"""
import sys, time; from fam2 import *
def multi(G, classes, RD, OC, K, L, t, LV, parts, jobs=44, maxsol=2000, before=8, budget=1e9):
    items, dc = G['items'], G['dc']; common = [z for z in items[0]['trail'] if z[0] >= dc]; assert all([z for z in it['trail'] if z[0] >= dc] == common for it in items); d = tempfile.mkdtemp(prefix='mu', dir='/dev/shm'); J = []; M = {}; t0 = time.time()
    for ty in (0, 1):
        for a in range(4):
            tx = a - 24 + ty; k = cls(tx, ty)
            if (tx + ty) % 2 or (classes and k not in classes): continue
            nm = f'g.{k[0]}{k[1]}'; Tc = as_trail(common).shift(tx, ty); r = max(x - y for x, y in Tc.c); (x, y, h), w = vpath(WW, r + before + 44, 11); open(f'{d}/{nm}.txt', 'w').write(f"C {nm} 1 2 2 2 {len(Tc.c)} " + ' '.join(f'{u} {v}' for u, v in sorted(Tc.c)) + f"\n{x} {y} {h} {w}\n"); L2 = [f'{dc + tx - ty} {len(items)}']; Ts = []
            for it in items: T = as_trail(it['trail']).shift(tx, ty); lo = min(x - y for x, y in T.c); Ts.append((T, lo, r)); L2.append(f'{lo} {len(T.c)} ' + ' '.join(f'{u} {v}' for u, v in sorted(T.c)))
            open(f'{d}/{nm}.med', 'w').write('\n'.join(L2) + '\n'); M[nm] = Ts; J += [(nm, p) for p in range(parts)]
    random.Random(1).shuffle(J)
    def one(j):
        nm, p = j
        if time.time() - t0 > budget: return nm, '', 1
        q = subprocess.Popen(['./wavem', f'{d}/{nm}.txt', str(K), '4', '0', str(L), str(OC), str(p), str(parts)], stdout=subprocess.PIPE, text=True, env=dict(os.environ, RD=str(RD), KA=os.environ.get('KA', '2'), LV=str(LV), MAXSOL=str(maxsol), MED=f'{d}/{nm}.med'))
        try: return nm, q.communicate(timeout=t)[0], 0
        except subprocess.TimeoutExpired: q.kill(); return nm, q.communicate()[0], 1
    with ThreadPoolExecutor(jobs) as ex: R = list(ex.map(one, J))
    subprocess.run(['rm', '-rf', d]); late = {}; raw = {}
    for nm, o, l in R:
        late[nm] = late.get(nm, 0) + l; ln = md = None
        for z in o.split('\n'):
            if z.startswith('  SOL'): ln = int(re.search(r'loans (\d+)', z).group(1)); md = int(re.search(r'medium (-?\d+)', z).group(1))
            elif z.startswith('    W'): q = z.split(); raw.setdefault((nm, md), {}).setdefault(q[4], (nm, ln, (int(q[1]), int(q[2]), int(q[3])), q[4]))
    out = []
    for (nm, md), r in raw.items():
        for g in report(sorted(r.values(), key=lambda z: len(z[3]))[:40], {nm: M[nm][md]}): it = items[md]; g['item'] = md; g['cls'] = nm.split('.')[1]; g['chain'] = it.get('chain', []) + [dict(trail=it['trail'], name=it.get('name'), path=it.get('path'))]; out.append(g)
    return out, late
if __name__ == '__main__':
    G = pickle.load(open(sys.argv[1], 'rb')); RD, OC, K, L, t, LV, parts = map(int, sys.argv[3:10]); cl = [(int(z[0]), int(z[1])) for z in sys.argv[10].split(',')] if len(sys.argv) > 10 else None; t0 = time.time()
    for i, g in enumerate(G if isinstance(G, list) else [G]):
        out, late = multi(g, cl, RD, OC, K, L, t, LV, parts); print(f"group {i} ({len(g['items'])} trails, common from {g['dc']}), channel {RD},{OC}: {len({o['item'] for o in out})} trails crossed, {len(out)} ways; late {({k: v for k, v in late.items() if v})} of {parts}; {time.time()-t0:.0f} s", sorted((len(o['trail']), o['loans'], o['row'], o['cls'], g['items'][o['item']].get('name')) for o in out)[:8], flush=True); pickle.dump(out, open(sys.argv[2].replace('.pkl', f'_{i}.pkl'), 'wb'))
