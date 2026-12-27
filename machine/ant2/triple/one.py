"""one.py in.pkl item RD OC KA seconds threads TB [west|north] : one strip, four alignments one after the other (or together), with the fast program; prints the population"""
import sys, pickle, time, os, subprocess, re; from west import *; from collections import Counter; from laps import problems, as_trail
def probs(it, kind='west', before=8):
    if kind == 'west': B, meta = wproblems(as_trail(it['trail']), 't', before); return [(nm, b, lo) for nm, b, lo in B], meta
    B, meta = problems(as_trail(it['trail']), 't'); return [(nm, b, meta[nm][1]) for nm, b in zip(meta, B)], meta
def lap(b, lo, RD, OC, KA, sec, NT, TB, maxsol=1, ext=None, rows=0, pop=1, K=200, exe='./lap', tag=''):
    f = f'/dev/shm/lap_{os.getpid()}_{tag}.txt'; open(f, 'w').write(b); e = dict(os.environ, RD=str(RD), OC=str(OC), KA=str(KA), K=str(K), DS=str(lo - 4), DA=str(lo - 2), MAXSOL=str(maxsol), TB=str(TB), SEC=str(sec), POP=str(pop), ROWS=str(rows)); 
    if ext is not None: e['EXT'] = str(ext)
    o = subprocess.run([exe, f, str(NT)], capture_output=True, text=True, env=e).stdout; os.remove(f); sol = []
    for z in o.split('\n'):
        if z.startswith('    W0'): y = z.split(); sol.append(((int(y[1]), int(y[2]), int(y[3])), y[4]))
    m = re.search(r'^END (.*)$', o, re.M); p = re.search(r'^POP(.*)$', o, re.M); return sol, m.group(1) if m else o[-300:], {int(a) - lo: int(c) for a, c in (z.split(':') for z in p.group(1).split())} if p else {}
if __name__ == '__main__':
    I = pickle.load(open(sys.argv[1], 'rb')); it = I[int(sys.argv[2])]; RD, OC, KA, sec, NT, TB = map(int, sys.argv[3:9]); kind = sys.argv[9] if len(sys.argv) > 9 else 'west'; B, meta = probs(it, kind); w = it['trail'][-1][0] - it['trail'][0][0]
    def f(k): nm, b, lo = B[k]; return lap(b, lo, RD, OC, KA, sec, NT, TB, tag=f'{sys.argv[2]}_{RD}{OC}{k}')
    with ThreadPoolExecutor(4) as ex: R = list(ex.map(f, range(len(B))))
    P = Counter(); [P.update(r[2]) for r in R]; print(it['name'], kind, f'channel {RD},{OC} width', w, '| solutions', [len(r[0]) for r in R]); [print('   ', r[1]) for r in R]; print('    alive:', ' '.join(f'{d}:{P[d]}' for d in range(w + 8, -8, -2)))
