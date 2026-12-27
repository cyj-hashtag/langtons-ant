"""dwest.py in.pkl out.pkl RD OC K L seconds LV parts [first] [count] : like west.py, but every alignment is shared by all cores"""
import sys, pickle, time; from west import *
def dwest(items, RD, OC, K, L, t, LV, parts, jobs=44, maxsol=60, kinds='west'):
    J = []; metas = {}; d = tempfile.mkdtemp(prefix='dw', dir='/dev/shm')
    for i, it in enumerate(items):
        if kinds == 'west': B, meta = wproblems(as_trail(it['trail']), f't{i}'); B = [(nm, b, lo) for nm, b, lo in B]
        else: b2, meta = problems(as_trail(it['trail']), f't{i}'); B = [(nm, b, meta[nm][1]) for nm, b in zip(meta, b2)]
        for nm, b, lo in B: open(f'{d}/{nm}.txt', 'w').write(b); metas[nm] = (i, meta, lo); J += [(nm, p) for p in range(parts)]
    random.Random(3).shuffle(J)
    def one(j):
        nm, p = j; lo = metas[nm][2]; q = subprocess.Popen(['./wave', f'{d}/{nm}.txt', str(K), '4', '0', str(L), str(OC), str(p), str(parts)], stdout=subprocess.PIPE, text=True, env=dict(os.environ, RD=str(RD), DS=str(lo - 4), DA=str(lo - 2), KA=os.environ.get('KA', '3'), LV=str(LV), MAXSOL=str(maxsol)))
        try: return nm, q.communicate(timeout=t)[0], 0
        except subprocess.TimeoutExpired: q.kill(); return nm, q.communicate()[0], 1
    with ThreadPoolExecutor(jobs) as ex: R = list(ex.map(one, J))
    subprocess.run(['rm', '-rf', d]); late = {}; raw = {}
    for nm, o, l in R:
        late[nm] = late.get(nm, 0) + l; ln = None
        for z in o.split('\n'):
            if z.startswith('  SOL'): ln = int(re.search(r'loans (\d+)', z).group(1))
            elif z.startswith('    W'): q = z.split(); raw.setdefault(nm, {}).setdefault(q[4], (nm, ln, (int(q[1]), int(q[2]), int(q[3])), q[4]))
    out = []
    for nm, r in raw.items():
        i, meta, lo = metas[nm]
        for g in report(list(r.values())[:300], meta): g['chain'] = items[i].get('chain', []) + [dict(trail=items[i]['trail'], path=items[i].get('path'), start=items[i].get('start'), w=items[i].get('w'), name=items[i].get('name'))]; g['item'] = i; g['kind'] = kinds; out.append(g)
    return out, late
if __name__ == '__main__':
    RD, OC, K, L, t, LV, parts = map(int, sys.argv[3:10]); a = int(sys.argv[10]) if len(sys.argv) > 10 else 0; n = int(sys.argv[11]) if len(sys.argv) > 11 else 10**9; I = pickle.load(open(sys.argv[1], 'rb'))[a:a + n]; t0 = time.time(); out, late = dwest(I, RD, OC, K, L, t, LV, parts, kinds=os.environ.get('KIND', 'west')); pickle.dump(out, open(sys.argv[2], 'wb')); print(f"{os.environ.get('KIND', 'west')}, {sys.argv[1]} [{a}:{a+len(I)}] channel {RD},{OC}: {len(out)} ways; late {({k: v for k, v in late.items() if v})} of {parts}; {time.time()-t0:.0f} s", sorted((len(g['trail']), g['loans'], g['row'], g['name']) for g in out)[:8], flush=True)
