"""laps.py : one level further.  python laps.py in.pkl out.pkl RD OC K L seconds [limit] : in.pkl = list of dicts with 'trail' as list of (d,y) [and 'chain' of earlier laps]; for each: complete channel search in four alignments; out.pkl = all further laps found"""
import sys, pickle, time
from channel import *
def as_trail(c): return Trail({(d + y, y) for d, y in c}, 2)
def canon(c):
    m = c[0][0] - c[0][0] % 2; A = tuple(sorted((d - m, y) for d, y in c)); B = tuple(sorted((d - m, 1 - y) for d, y in c)); return min(A, B)
def many(items, RD, OC, K, L, t, jobs=44, maxsol=200):
    """one process per alignment; returns for every item the checked laps, and how many alignments ran out of time"""
    J = []; metas = []
    for i, it in enumerate(items):
        T = as_trail(it['trail']); B, meta = problems(T, f't{i}'); metas.append(meta)
        for b, nm in zip(B, meta): J.append((i, nm, b, meta[nm][1] - 4))
    d = tempfile.mkdtemp(prefix='lp', dir='/dev/shm')
    def one(j):
        i, nm, b, DS = j; f = f'{d}/{nm}.txt'; open(f, 'w').write(b); p = subprocess.Popen(['./wave', f, str(K), '4', '0', str(L), str(OC), '0', '2'], stdout=subprocess.PIPE, text=True, env=dict(os.environ, RD=str(RD), DS=str(DS), LV='100000', DA=str(DS + 2), KA=os.environ.get('KA', '3'))); late = 0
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
    src, dst, RD, OC, K, L, t = sys.argv[1], sys.argv[2], *map(int, sys.argv[3:8]); lim = int(sys.argv[8]) if len(sys.argv) > 8 else 10**9; t0 = time.time(); items = pickle.load(open(src, 'rb')); seen = set(); I = []
    for it in sorted(items, key=lambda q: len(q['trail'])):
        if it['trail'] and canon(it['trail']) not in seen: seen.add(canon(it['trail'])); I.append(it)
    I = I[:lim]; out, late = many(I, RD, OC, K, L, t); good = []
    for it, o in zip(I, out):
        for g in o: g['chain'] = it.get('chain', []) + [dict(trail=it['trail'], path=it.get('path'), name=it.get('name'))]; good.append(g)
    keys = {canon(g['trail']) if g['trail'] else () for g in good}; pickle.dump(good, open(dst, 'wb')); print(f'{src}: {len(I)} different trails, {sum(bool(o) for o in out)} of them passable, {len(good)} further laps with {len(keys)} different trails; alignments out of time {sum(late)}; {time.time()-t0:.0f} s; squares left behind: {sorted(len(k) for k in keys)[:15]}')
