"""ways.py in.pkl out.pkl RD OC K L seconds LV parts [limit] : complete search behind every trail, all four alignments, split into parts; keeps for every different right end (24 diagonals) the few best laps"""
import sys, pickle, time
from laps import *
def ways(items, RD, OC, K, L, t, LV, parts, jobs=44, per=6, budget=1e9):
    t0 = time.time(); J = []; metas = {}; d = tempfile.mkdtemp(prefix='wy', dir='/dev/shm')
    for i, it in enumerate(items):
        B, meta = problems(as_trail(it['trail']), f't{i}')
        for b, nm in zip(B, meta): open(f'{d}/{nm}.txt', 'w').write(b); metas[nm] = (i, meta[nm]); J += [(nm, p) for p in range(parts)]
    def one(j):
        nm, p = j
        if time.time() - t0 > budget: return nm, '', 2
        q = subprocess.Popen(['./wave', f'{d}/{nm}.txt', str(K), '4', '0', str(L), str(OC), str(p), str(parts)], stdout=subprocess.PIPE, text=True, env=dict(os.environ, RD=str(RD), DS=str(metas[nm][1][1] - 4), LV=str(LV), MAXSOL='300', DA=str(metas[nm][1][1] - 2), KA=os.environ.get('KA', '3')))
        try: return nm, q.communicate(timeout=t)[0], 0
        except subprocess.TimeoutExpired: q.kill(); return nm, q.communicate()[0], 1
    with ThreadPoolExecutor(jobs) as ex: R = list(ex.map(one, J))
    subprocess.run(['rm', '-rf', d]); late = {}; keep = {}; n = 0
    for nm, o, l in R:
        i, m = metas[nm]
        if l: late[nm] = late.get(nm, 0) + 1
        ln = None
        for z in o.split('\n'):
            if z.startswith('  SOL'): ln = int(re.search(r'loans (\d+)', z).group(1))
            elif z.startswith('    W'):
                q = z.split(); st = (int(q[1]), int(q[2]), int(q[3])); n += 1; P = settle(path(st, q[4])); N = trail([P], S, m[0]); xe = P[-1][0] - P[-1][1]; xs = P[0][0] - P[0][1]; c = sorted((x - y, y) for x, y in N if xe + 24 < x - y < xs - 24)
                if not c: k = ('clean',)
                else: r = c[-1][0]; f = frozenset((a - r, y) for a, y in c if a > r - 24); k = f
                g = dict(name=nm, item=i, medium=m[0], start=st, w=q[4], trail=c, loans=ln, row=P[-1][1], chain=items[i].get('chain', []) + [dict(trail=items[i]['trail'], start=items[i].get('start'), w=items[i].get('w'), name=items[i].get('name'))]); keep.setdefault((i, nm, k), []).append(g)
    out = []
    for k, L2 in keep.items():
        s2 = {}; 
        for g in sorted(L2, key=lambda g: (len(g['trail']), g['loans'])): s2.setdefault(canon(g['trail']) if g['trail'] else (), g)
        out += list(s2.values())[:per]
    return out, n, late, len(keep)
if __name__ == '__main__':
    items = pickle.load(open(sys.argv[1], 'rb')); RD, OC, K, L, t, LV, parts = map(int, sys.argv[3:10]); lim = int(sys.argv[10]) if len(sys.argv) > 10 else 10**9; t0 = time.time(); out, n, late, w = ways(items[:lim], RD, OC, K, L, t, LV, parts); pickle.dump(out, open(sys.argv[2], 'wb'))
    print(f'RD {RD} open {OC} K {K}: {len(items[:lim])} trails, {n} solutions, {w} different ways through, {len(out)} laps kept; late parts {late if len(late) < 12 else sum(late.values())}; {time.time()-t0:.0f} s'); print('   ', sorted((len(g['trail']), g['loans'], g['name']) for g in out)[:12])
