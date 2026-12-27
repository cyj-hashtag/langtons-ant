"""cmpold.py in.pkl item RD OC : smallest diagonal reached by the old (dp) and the new program (lap), per alignment"""
import sys, pickle; from one import *
it = pickle.load(open(sys.argv[1], 'rb'))[int(sys.argv[2])]; RD, OC = map(int, sys.argv[3:5]); B, meta = probs(it)
def old(b, lo, tag):
    f = f'/dev/shm/o_{tag}.txt'; open(f, 'w').write(b); o = subprocess.run(['./dp', f, '200', '4', '0', '6000', str(OC), '0', '2'], capture_output=True, text=True, env=dict(os.environ, RD=str(RD), DS=str(lo - 4), DA=str(lo - 2), KA='10', LV='100000', MAXSOL='1', MEMO='1', POP='1', CAP='60000000')).stdout; m = re.search(r'^POP(.*)$', o, re.M); return {int(a) - lo: int(c) for a, c in (z.split(':') for z in m.group(1).split())}
def f(k): nm, b, lo = B[k]; return nm, old(b, lo, f'{RD}{OC}{k}'), lap(b, lo, RD, OC, 10, 50, 4, 26, tag=f'c{RD}{OC}{k}')[2]
with ThreadPoolExecutor(4) as ex: R = list(ex.map(f, range(4)))
for nm, a, c in R: print(nm, 'old: smallest', min(a), [(d, a.get(d, 0)) for d in range(14, -4, -1)]); print('     new: smallest', min(c), [(d, c.get(d, 0)) for d in range(14, -4, -1)])
