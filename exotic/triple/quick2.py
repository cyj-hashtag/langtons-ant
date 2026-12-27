"""quick.py : fast yes/no test: can a wall going west cross these trails?  test(items, RD, OC, KA, t) -> list of strings per item: + yes, - no (complete), ? out of time, one per alignment"""
import sys, time; from west import *
def test(items, RD, OC, KA, t, jobs=44, K=80, L=6000):
    d = tempfile.mkdtemp(prefix='qk', dir='/dev/shm'); J = []
    for i, it in enumerate(items):
        B, meta = wproblems(as_trail(it['trail']), f't{i}'); J += [(i,) + b for b in B]
    def one(j):
        i, nm, b, lo = j; f = f'{d}/{nm}.txt'; open(f, 'w').write(b); p = subprocess.Popen([os.environ.get('EXE', './dp'), f, str(K), '4', '0', str(L), str(OC), '0', '2'], stdout=subprocess.PIPE, text=True, env=dict(os.environ, RD=str(RD), DS=str(lo - 4), DA=str(lo - 2), KA=str(KA), LV='100000', MEMO='1', MAXSOL='1'))
        try: o = p.communicate(timeout=t)[0]; r = '+' if 'SOL' in o else '-'
        except subprocess.TimeoutExpired: p.kill(); o = p.communicate()[0]; r = '+' if 'SOL' in o else '?'
        os.remove(f); return i, r
    with ThreadPoolExecutor(jobs) as ex: R = list(ex.map(one, J))
    subprocess.run(['rm', '-rf', d]); out = [''] * len(items)
    for i, r in R: out[i] += r
    return out
if __name__ == '__main__':
    I = pickle.load(open(sys.argv[1], 'rb')); RD, OC, KA, t = map(int, sys.argv[2:6]); I = I[:int(sys.argv[6])] if len(sys.argv) > 6 else I; t0 = time.time(); r = test(I, RD, OC, KA, t); print(f'{sys.argv[1]} channel {RD},{OC} KA {KA}: {sum("+" in z for z in r)} of {len(I)} crossable, {sum(z.count("?") for z in r)} alignments open; {time.time()-t0:.0f} s')
    if len(I) < 70: 
        L = {}
        for it, z in zip(I, r): L.setdefault(str(it['name'])[:1], []).append(str(it['name'])[1:] + z)
        for k, v in L.items(): print('  ', k, ' '.join(v))
