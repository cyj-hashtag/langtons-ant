"""plusn.py in.pkl RD OC KA seconds : the same test for a lap that comes from the north wall (compact inner corner), equal situations merged"""
import sys, pickle, time, os, subprocess, tempfile; from laps import problems, as_trail; from concurrent.futures import ThreadPoolExecutor
def testn(items, RD, OC, KA, t, jobs=44, K=100, L=6000):
    d = tempfile.mkdtemp(prefix='qn', dir='/dev/shm'); J = []
    for i, it in enumerate(items):
        B, meta = problems(as_trail(it['trail']), f't{i}'); J += [(i, nm, b, meta[nm][1]) for nm, b in zip(meta, B)]
    def one(j):
        i, nm, b, lo = j; f = f'{d}/{nm}.txt'; open(f, 'w').write(b); p = subprocess.Popen(['./dp', f, str(K), '4', '0', str(L), str(OC), '0', '2'], stdout=subprocess.PIPE, text=True, env=dict(os.environ, RD=str(RD), DS=str(lo - 4), DA=str(lo - 2), KA=str(KA), LV='100000', MAXSOL='1', MEMO='1'))
        try: o = p.communicate(timeout=t)[0]; r = '+' if 'SOL' in o else '-'
        except subprocess.TimeoutExpired: p.kill(); o = p.communicate()[0]; r = '+' if 'SOL' in o else '?'
        os.remove(f); return i, r
    with ThreadPoolExecutor(jobs) as ex: R = list(ex.map(one, J))
    subprocess.run(['rm', '-rf', d]); out = [''] * len(items)
    for i, r in R: out[i] += r
    return out
if __name__ == '__main__':
    I = pickle.load(open(sys.argv[1], 'rb')); RD, OC, KA, t = map(int, sys.argv[2:6]); t0 = time.time(); r = testn(I, RD, OC, KA, t); G = [dict(it, signs=q) for it, q in zip(I, r) if '+' in q]; print(f'north, {sys.argv[1]} channel {RD},{OC} KA {KA}: {len(G)} of {len(I)} passable, {sum(q.count("?") for q in r)} alignments open; {time.time()-t0:.0f} s', ' '.join(g['name'] + g['signs'] for g in G[:20]), flush=True); pickle.dump(G, open(f'plusn_{sys.argv[1]}', 'wb'))
