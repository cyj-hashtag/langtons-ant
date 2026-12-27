"""fam2.py classes|run ... : walls going west behind the family of first corners, alignment given in the common frame (tx mod 4, ty)"""
import sys, time; from west import *
def cls(tx, ty): return ((tx - 2 * (ty // 2)) % 4, ty % 2)
def blocks(c, name, classes=None, before=8):
    T = as_trail(c); lo, hi = c[0][0], c[-1][0]; out = []
    for ty in (0, 1):
        for a in range(4):
            tx = a - 24 + ty
            if (tx + ty) % 2: continue
            k = cls(tx, ty)
            if classes and k not in classes: continue
            Ts = T.shift(tx, ty); r = max(x - y for x, y in Ts.c); l = min(x - y for x, y in Ts.c); (x, y, h), t = vpath(WW, r + before + 44, 11); nm = f'{name}.{k[0]}{k[1]}'; out.append((nm, f"C {nm} 1 2 2 2 {len(Ts.c)} " + ' '.join(f'{u} {v}' for u, v in sorted(Ts.c)) + f"\n{x} {y} {h} {t}\n", l, Ts, r))
    return out
def go(items, classes, RD, OC, K, L, t, LV=0, parts=1, jobs=44, maxsol=100, order=None):
    d = tempfile.mkdtemp(prefix='f2', dir='/dev/shm'); J = []; M = {}
    for i, it in enumerate(items):
        for nm, b, l, Ts, r in blocks(it['trail'], f't{i}', classes): open(f'{d}/{nm}.txt', 'w').write(b); M[nm] = (i, Ts, l, r); J += [(nm, p) for p in range(parts)]
    if parts > 1: random.Random(1).shuffle(J)
    def one(j):
        nm, p = j; lo = M[nm][2]; q = subprocess.Popen(['./wave', f'{d}/{nm}.txt', str(K), '4', '0', str(L), str(OC), str(p), str(max(parts, 2))], stdout=subprocess.PIPE, text=True, env=dict(os.environ, RD=str(RD), DS=str(lo - 4), DA=str(lo - 2), KA=os.environ.get('KA', '3'), LV=str(LV if parts > 1 else 100000), MAXSOL=str(maxsol)))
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
        i, Ts, l, rr = M[nm]
        for g in report(list(r.values())[:300], {nm: (Ts, l, rr)}): g['item'] = i; g['cls'] = nm.split('.')[1]; g['chain'] = items[i].get('chain', []) + [dict(trail=items[i]['trail'], name=items[i].get('name'), path=items[i].get('path'))]; out.append(g)
    return out, late
if __name__ == '__main__':
    t0 = time.time()
    if sys.argv[1] == 'classes':
        RD, OC, t = map(int, sys.argv[2:5]); O = pickle.load(open('l1_o.pkl', 'rb'))[0]['trail']
        for w in map(int, sys.argv[5].split(',')):
            c = [z for z in O if z[0] > 46 - w]; out, late = go([dict(trail=c)], None, RD, OC, 60, 1000, t, LV=7, parts=11); n = {}
            for g in out: n[g['cls']] = n.get(g['cls'], 0) + 1
            print('O cut to', w, 'diagonals: ways by alignment', n, 'late', {k: v for k, v in late.items() if v}, f'{time.time()-t0:.0f} s', flush=True)
    else:
        src, dst, RD, OC, t, cl = sys.argv[2], sys.argv[3], int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6]), sys.argv[7]; a, n = (int(sys.argv[8]), int(sys.argv[9])) if len(sys.argv) > 9 else (0, 10**9); I = pickle.load(open(src, 'rb')); I = sorted(I, key=lambda q: q['trail'][-1][0] - q['trail'][0][0])[a:a + n]; C = [(int(z[0]), int(z[1])) for z in cl.split(',')]; out, late = go(I, C, RD, OC, 60, 1000, t); pickle.dump(out, open(dst, 'wb')); print(f'{src} [{a}:{a+len(I)}] channel {RD},{OC} alignments {cl}: {len({g["item"] for g in out})} of {len(I)} trails crossed, {len(out)} ways; late {sum(late.values())} of {len(late)}; {time.time()-t0:.0f} s', [(I[g['item']].get('name'), len(g['trail']), g['loans'], g['row']) for g in sorted(out, key=lambda g: len(g['trail']))[:8]], flush=True)
