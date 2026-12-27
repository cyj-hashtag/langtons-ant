"""near.py fam.pkl corners trails K out.pkl [cap] [longest] : a second lap that follows a known corner path until it touches the trail of the first lap; from there on it finds its own way (K loans)"""
import sys, pickle, time
from cross import *
def make(F, cs, ts, lo=-90, hi=60):
    B = []; meta = {}
    for c in cs:
        q = F[c]; P = q['path']; a, b = q['part']; i0 = next(i for i, p in enumerate(P) if p[1] >= P[a][1] - 60 and p[2] % 2 == 0); x, y, h, _ = P[i0]; first = []; seen = set()
        for i in range(i0, min(len(P), b + 500)):
            u = P[i][:2]
            if u not in seen: seen.add(u); first.append((i, u))
        w = ''.join(p[3] for p in P)
        for t in ts:
            T = tr(F[t]['trail'])
            for ty in (0, 1):
                for tx in range(lo, hi):
                    if (tx + ty) % 2: continue
                    # position: the trail relative to the place where the corner path leaves the right wall
                    Ts = T.shift(P[a][0] + tx, P[a][1] + ty) if (P[a][0] + P[a][1]) % 2 == 0 else T.shift(P[a][0] + tx + 1, P[a][1] + ty)
                    i = next((i for i, u in first if Ts.at(*u)), None)
                    if i is None or i < i0 + 130 or i > b + 300: continue
                    name = f'n{c}_{t}_{tx}_{ty}'.replace(' ', '').replace('(', '').replace(')', '').replace(chr(39), '').replace(',', '.'); B.append(f"C {name} 1 2 2 2 {len(Ts.c)} " + ' '.join(f'{u} {v}' for u, v in sorted(Ts.c)) + f"\n{x} {y} {h} {w[i0:i]}\n"); meta[name] = (c, t, tx, ty, Ts, i - a, b - a)
    return B, meta
def run(B, K, cap, L, t=300, jobs=44, env=None):
    d = tempfile.mkdtemp(prefix='nr', dir='/dev/shm'); fs = []
    for i in range(jobs):
        b = B[i::jobs]
        if b: f = f'{d}/{i}.txt'; open(f, 'w').write(''.join(b)); fs.append(f)
    def one(f):
        p = subprocess.Popen(['./wave', f, str(K), '4', '0', str(L), str(cap)], stdout=subprocess.PIPE, text=True, env=dict(os.environ, **(env or {})))
        try: return p.communicate(timeout=t)[0]
        except subprocess.TimeoutExpired: p.kill(); return p.communicate()[0]
    with ThreadPoolExecutor(jobs) as ex: outs = list(ex.map(one, fs))
    subprocess.run(['rm', '-rf', d]); res = []; ends = [0] * 8
    for o in outs:
        name = None; ln = None
        for l in o.split('\n'):
            if l.startswith('  SOL'): ln = int(re.search(r'loans (\d+)', l).group(1))
            elif l.startswith('    W'): f = l.split(); res.append((name, ln, (int(f[1]), int(f[2]), int(f[3])), f[4]))
            elif ': solutions' in l: name = l.split(':')[0]
    return res
if __name__ == '__main__':
    F = {q['id']: q for q in pickle.load(open(sys.argv[1], 'rb'))}; cs = list(map(int, sys.argv[2].split(','))); ts = list(map(int, sys.argv[3].split(','))); K = int(sys.argv[4]); cap = int(sys.argv[6]) if len(sys.argv) > 6 else 24; L = int(sys.argv[7]) if len(sys.argv) > 7 else 800; t0 = time.time()
    B, meta = make(F, cs, ts); res = run(B, K, cap, L, t=80); good = []
    for name, ln, st, w in res:
        c, t, tx, ty, Ts, ct, n = meta[name]; P = settle(path(st, w)); bad, tot = consistent([P], S, Ts)
        if bad == 0: good.append(dict(corner=c, trail=t, shift=(tx, ty), medium=Ts, loans=ln, path=P, contact=ct, of=n))
    pickle.dump(good, open(sys.argv[5], 'wb')); print(f'{len(B)} tickets, {len(res)} solutions, {len(good)} pass the check, {time.time()-t0:.0f} s')
    for g in good[:30]:
        N = trail([g['path']], S, g['medium']); e = g['path'][-1]; xe = e[0] - e[1]; s0 = g['path'][0]; left = sorted((x - y, y) for x, y in N if xe + 24 < x - y < s0[0] - s0[1] - 24); print(f"  corner {g['corner']} trail {g['trail']} shift {g['shift']} loans {g['loans']} contact after {g['contact']} of {g['of']} turns; left behind {len(left)} squares, diagonals {(left[0][0], left[-1][0]) if left else None}, way out row {e[1]}")
