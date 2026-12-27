"""level2.py in.pkl out.pkl RD OC seconds LV parts KA per : like level.py, but keeps up to `per` laps for every pair (left end, right end), without the slow report for repeated trails"""
import sys, time; from level import *
def lend(c, w=9): l = c[0][0]; a = tuple(sorted((d - l, y) for d, y in c if d < l + w)); b = tuple(sorted((d - l, 1 - y) for d, y in c if d < l + w)); return min(a, b)
def collect(items, RD, OC, t, LV, parts, KA, per, jobs=44, K=90, L=1500, maxsol=3000):
    J = []; M = {}; d = tempfile.mkdtemp(prefix='l2', dir='/dev/shm')
    for i, it in enumerate(items):
        B, meta = wproblems(as_trail(it['trail']), f't{i}')
        for nm, b, lo in B: open(f'{d}/{nm}.txt', 'w').write(b); M[nm] = (i, meta[nm], lo); J += [(nm, p) for p in range(parts)]
    random.Random(3).shuffle(J)
    def one(j):
        nm, p = j; lo = M[nm][2]; q = subprocess.Popen(['./wave', f'{d}/{nm}.txt', str(K), '4', '0', str(L), str(OC), str(p), str(max(2, parts))], stdout=subprocess.PIPE, text=True, env=dict(os.environ, RD=str(RD), DS=str(lo - 4), DA=str(lo - 2), KA=str(KA), LV=str(LV if parts > 1 else 100000), MAXSOL=str(maxsol)))
        try: o = q.communicate(timeout=t)[0]; l = 0
        except subprocess.TimeoutExpired: q.kill(); o = q.communicate()[0]; l = 1
        r = {}; ln = None
        for z in o.split('\n'):
            if z.startswith('  SOL'): ln = int(re.search(r'loans (\d+)', z).group(1))
            elif z.startswith('    W'): y = z.split(); r.setdefault(y[4], (nm, ln, (int(y[1]), int(y[2]), int(y[3]))))
        return nm, r, l
    with ThreadPoolExecutor(jobs) as ex: R = list(ex.map(one, J))
    subprocess.run(['rm', '-rf', d]); K2 = {}; late = sum(r[2] for r in R); n = 0; hit = set()
    for nm, r, l in R:
        i, (Ts, lo, rr), _ = M[nm]
        for w, (nm2, ln, st) in r.items():
            n += 1; hit.add(i); P = path(st, w + w[-32:] * 6); N = trail([P], S, Ts); xe = P[-1][0] - P[-1][1]; xs = P[0][0] - P[0][1]; c = sorted((x - y, y) for x, y in N if xe + 22 < x - y < xs - 24)
            if not c: K2.setdefault('clean', []).append(dict(name=nm, trail=[], start=st, w=w, loans=ln, item=i, medium=Ts)); continue
            k = (lend(c), rend(c)); v = K2.setdefault(k, {}) ; cc = canon(c)
            if cc not in v and len(v) < per: v[cc] = dict(name=nm, trail=c, start=st, w=w, loans=ln, item=i, medium=Ts, row=P[-1][1])
    return K2, late, len(J), n, hit
if __name__ == '__main__':
    RD, OC, t, LV, parts, KA, per = map(int, sys.argv[3:10]); I = pickle.load(open(sys.argv[1], 'rb')); t0 = time.time(); K2, late, nj, n, hit = collect(I, RD, OC, t, LV, parts, KA, per); clean = K2.pop('clean', []); keep = []
    for k, v in K2.items():
        for g in v.values(): it = I[g['item']]; g['name'] = str(it.get('name')) + '>' + g['name'].split('.')[1] + ':' + str(g['row']); g['chain'] = it.get('chain', []) + [dict(trail=it['trail'], start=it.get('start'), w=it.get('w'), name=it.get('name'), medium=it.get('medium'))]; keep.append(g)
    pickle.dump(keep, open(sys.argv[2], 'wb')); print(f'{sys.argv[1]} channel {RD},{OC} KA {KA}: {len(hit)} of {len(I)} crossed, {n} ways, left ends {len({k[0] for k in K2})}, right ends {len({k[1] for k in K2})}, pairs {len(K2)}, kept {len(keep)}, clean {len(clean)}; late {late} of {nj}; {time.time()-t0:.0f} s', flush=True)
