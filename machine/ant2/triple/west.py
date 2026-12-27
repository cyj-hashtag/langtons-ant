"""west.py : complete channel search for a wall going WEST that crosses a trail (four alignments).
python west.py rate n width RD OC K L seconds      or      python west.py run in.pkl out.pkl RD OC K L seconds [limit]"""
import sys, random, time; from laps import *; from wprob import vpath
WW = walls('t', 0)[0]
def wproblems(T, name, before=8):
    lo, hi = map(int, T.span()); m = (lo + hi) // 2; B = []; meta = {}
    for ty in (0, 1):
        for a in range(4):
            tx = a - m + ty
            if (tx + ty) % 2: continue
            Ts = T.shift(tx, ty); r = max(x - y for x, y in Ts.c); l = min(x - y for x, y in Ts.c); (x, y, h), t = vpath(WW, r + before + 44, 11); nm = f'{name}.{ty}{a}'; B.append((nm, f"C {nm} 1 2 2 2 {len(Ts.c)} " + ' '.join(f'{u} {v}' for u, v in sorted(Ts.c)) + f"\n{x} {y} {h} {t}\n", l)); meta[nm] = (Ts, l, r)
    return B, meta
def wmany(items, RD, OC, K, L, t, jobs=44, maxsol=100):
    J = []; metas = []; d = tempfile.mkdtemp(prefix='ww', dir='/dev/shm')
    for i, it in enumerate(items):
        B, meta = wproblems(as_trail(it['trail']), f't{i}'); metas.append(meta); J += [(i,) + b for b in B]
    def one(j):
        i, nm, b, lo = j; f = f'{d}/{nm}.txt'; open(f, 'w').write(b); p = subprocess.Popen(['./wave', f, str(K), '4', '0', str(L), str(OC), '0', '2'], stdout=subprocess.PIPE, text=True, env=dict(os.environ, RD=str(RD), DS=str(lo - 4), DA=str(lo - 2), KA=os.environ.get('KA', '3'), LV='100000', MAXSOL=str(maxsol))); late = 0
        try: o = p.communicate(timeout=t)[0]
        except subprocess.TimeoutExpired: p.kill(); o = p.communicate()[0]; late = 1
        os.remove(f); r = []; ln = None
        for l in o.split('\n'):
            if l.startswith('  SOL'): ln = int(re.search(r'loans (\d+)', l).group(1))
            elif l.startswith('    W'): q = l.split(); r.append((nm, ln, (int(q[1]), int(q[2]), int(q[3])), q[4]))
        return i, r, late
    with ThreadPoolExecutor(jobs) as ex: R = list(ex.map(one, J))
    subprocess.run(['rm', '-rf', d]); out = [[] for _ in items]; late = [0] * len(items)
    for i, r, l in R: late[i] += l; out[i] += report(r[:maxsol], metas[i])
    return out, late
if __name__ == '__main__':
    t0 = time.time()
    if sys.argv[1] == 'rate':
        n, w, RD, OC, K, L, t = map(int, sys.argv[2:9]); R = random.Random(11); I = [dict(trail=sorted((d, y) for d in range(w) for y in (0, 1) if d in (0, w - 1) and y == 0 or R.random() < .5)) for _ in range(n)]; out, late = wmany(I, RD, OC, K, L, t, maxsol=20); print(f'west, width {w} channel {RD},{OC}: {sum(bool(o) for o in out)} of {n} trails crossed, late alignments {sum(late)} of {4*n}, {time.time()-t0:.0f} s')
    else:
        src, dst, RD, OC, K, L, t = sys.argv[2], sys.argv[3], *map(int, sys.argv[4:9]); lim = int(sys.argv[9]) if len(sys.argv) > 9 else 10**9; I = pickle.load(open(src, 'rb'))[:lim]; out, late = wmany(I, RD, OC, K, L, t); good = []
        for it, o in zip(I, out):
            for g in o: g['chain'] = it.get('chain', []) + [dict(trail=it['trail'], path=it.get('path'), start=it.get('start'), w=it.get('w'), name=it.get('name'))]; good.append(g)
        pickle.dump(good, open(dst, 'wb')); print(f'west, {src} channel {RD},{OC}: {sum(bool(o) for o in out)} of {len(I)} trails crossed, {len(good)} ways, late alignments {sum(late)} of {4*len(I)}, {time.time()-t0:.0f} s', sorted((len(g['trail']), g['loans'], g['row']) for g in good)[:8])
