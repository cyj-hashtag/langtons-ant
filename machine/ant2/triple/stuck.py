"""stuck.py in.pkl RD OC KA t [north] : how far does the next lap get?  Every trail is cut from the left; + means crossable, one sign per alignment"""
import sys, time; from quick import *; from laps import problems
def testn(items, RD, OC, KA, t, jobs=44, K=100, L=1300):
    """the same yes/no test for a lap that comes from the north wall"""
    d = tempfile.mkdtemp(prefix='qn', dir='/dev/shm'); J = []
    for i, it in enumerate(items):
        B, meta = problems(as_trail(it['trail']), f't{i}'); J += [(i, nm, b, meta[nm][1]) for nm, b in zip(meta, B)]
    def one(j):
        i, nm, b, lo = j; f = f'{d}/{nm}.txt'; open(f, 'w').write(b); p = subprocess.Popen(['./wave', f, str(K), '4', '0', str(L), str(OC), '0', '2'], stdout=subprocess.PIPE, text=True, env=dict(os.environ, RD=str(RD), DS=str(lo - 4), DA=str(lo - 2), KA=str(KA), LV='100000', MAXSOL='1'))
        try: o = p.communicate(timeout=t)[0]; r = '+' if 'SOL' in o else '-'
        except subprocess.TimeoutExpired: p.kill(); o = p.communicate()[0]; r = '+' if 'SOL' in o else '?'
        os.remove(f); return i, r
    with ThreadPoolExecutor(jobs) as ex: R = list(ex.map(one, J))
    subprocess.run(['rm', '-rf', d]); out = [''] * len(items)
    for i, r in R: out[i] += r
    return out
if __name__ == '__main__':
    I = pickle.load(open(sys.argv[1], 'rb')); RD, OC, KA, t = map(int, sys.argv[2:6]); f = testn if len(sys.argv) > 6 else test; W = (6, 10, 14, 18, 22, 26, 30, 36, 60); J = [(i, w, [z for z in it['trail'] if z[0] > it['trail'][-1][0] - w]) for i, it in enumerate(I) for w in W]; t0 = time.time(); r = f([dict(trail=c) for i, w, c in J], RD, OC, KA, t); L = {}
    for (i, w, c), z in zip(J, r): L.setdefault(i, []).append(f'{w}{z}')
    print(f'channel {RD},{OC} KA {KA} {f.__name__} {time.time()-t0:.0f} s'); S = {}
    for i, v in L.items(): S.setdefault(' '.join(v), []).append(str(I[i].get('name')))
    for k, v in sorted(S.items(), key=lambda z: -len(z[1]))[:12]: print('  ', k, '|', len(v), v[:3])
