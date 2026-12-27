"""early.py in.pkl RD OC KA seconds before parts LV [first last] : third laps going west across strips, with loans allowed already `before` diagonals in front of the strip (defects of its own wall); writes early_<name>.pkl if something is found"""
import sys, time; from west import *; from collections import Counter
def run(items, RD, OC, KA, t, before, parts, LV, jobs=44, K=100, L=1500, maxsol=300, exe='./wave'):
    d = tempfile.mkdtemp(prefix='ea', dir='/dev/shm'); J = []; M = {}
    for i, it in enumerate(items):
        B, meta = wproblems(as_trail(it['trail']), f't{i}', before)
        for nm, b, lo in B: open(f'{d}/{nm}.txt', 'w').write(b); M[nm] = (i, meta[nm], lo); J += [(nm, p) for p in range(parts)]
    random.Random(5).shuffle(J)
    def one(j):
        nm, p = j; lo = M[nm][2]; q = subprocess.Popen([exe, f'{d}/{nm}.txt', str(K), '4', '0', str(L), str(OC), str(p), str(max(2, parts))], stdout=subprocess.PIPE, text=True, env=dict(os.environ, RD=str(RD), DS=str(lo - 4), DA=str(lo - 2), KA=str(KA), LV=str(LV if parts > 1 else 100000), MAXSOL=str(maxsol)))
        try: o = q.communicate(timeout=t)[0]; l = 0
        except subprocess.TimeoutExpired: q.kill(); o = q.communicate()[0]; l = 1
        r = {}; ln = None
        for z in o.split('\n'):
            if z.startswith('  SOL'): ln = int(re.search(r'loans (\d+)', z).group(1))
            elif z.startswith('    W'): y = z.split(); r.setdefault(y[4], (ln, (int(y[1]), int(y[2]), int(y[3]))))
        return nm, r, l
    with ThreadPoolExecutor(jobs) as ex: R = list(ex.map(one, J))
    subprocess.run(['rm', '-rf', d]); late = sum(r[2] for r in R); S3 = []
    for nm, r, l in R:
        i, (Ts, lo, rr), _ = M[nm]
        for w, (ln, st) in r.items(): S3.append(dict(item=i, name=nm, strip=items[i].get('name'), w=w, start=st, loans=ln, medium=Ts))
    return S3, late, len(J)
if __name__ == '__main__':
    RD, OC, KA, t, before, parts, LV = map(int, sys.argv[2:9]); I = pickle.load(open(sys.argv[1], 'rb')); a, z = (int(sys.argv[9]), int(sys.argv[10])) if len(sys.argv) > 10 else (0, len(I)); t0 = time.time(); S3, late, n = run(I[a:z], RD, OC, KA, t, before, parts, LV)
    print(f'{sys.argv[1]} [{a}:{z}] channel {RD},{OC} KA {KA} before {before}: {len(S3)} ways over {len({s["strip"] for s in S3})} strips; late {late} of {n}; {time.time()-t0:.0f} s', sorted((s['loans'], len(s['w']), s['strip']) for s in S3)[:5], flush=True)
    if S3: pickle.dump(S3, open(f'early_{sys.argv[1][:-4]}_{a}_{RD}{OC}{before}.pkl', 'wb'))
