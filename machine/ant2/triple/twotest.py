"""twotest.py n : two laps going west through a random strip, far apart: the two-lap program must agree with the joint search (lap 2 + set of all laps 3)"""
import sys; from perp2 import *; from jt import *
n = int(sys.argv[1]); I = [i for i in pickle.load(open('rnd.pkl', 'rb')) if i['w'] <= int(sys.argv[2])]; random.Random(9).shuffle(I); I = I[:n]; env = dict(SITM='1', SUCCM='30', SETM='1', SETG='200', ITAB='20'); same = Counter()
def f(i):
    it = I[i]; B, meta = probs(it); out = []
    J = joint(it, 'west', 4, 4, 100, 4, 4, 15, 1, 20, 1, tag=f'tt{i}', env=env)
    for (nm, b, lo), j in zip(B, J):
        l = b.split('\n'); m = l[0].split(); cells = ' '.join(m[7:]); q = l[1].split(); x, y, h, w = int(q[0]), int(q[1]), int(q[2]), q[3]; hit = 0; ends = []
        for tx, ty in ((0, 0), (2, 0), (1, 1), (3, 1)):
            s2 = (x - 44 + tx, y - 44 + ty, h); w2 = V * 14; txt = f"P t {m[6]} {cells}\n{x} {y} {h} {w}\n{s2[0]} {s2[1]} {s2[2]} {w}\n"; sol, end, P = run2(txt, 4, 10, 4, 4, 15, 1, 22, 1, 'W', 'W', lo - 4, 1000, f'{i}{nm}{tx}{ty}', K0=200, K1=200, env=dict(UPF='0', LAG='14')); hit += len(sol); ends.append(end.split()[-1]); chk = [check(s) for s in sol] if False else None
        out.append((bool(j[1]), hit > 0, j[2].split()[-1], ends))
    return out
t0 = time.time()
with ThreadPoolExecutor(36) as ex: R = list(ex.map(f, range(len(I))))
for r in R:
    for a, b, e, en in r: same[(a, b, 'complete' if e in ('complete', 'MAXSOL') and all(z in ('complete', 'MAXSOL') for z in en) else 'open')] += 1
print('(joint finds, two-lap finds, complete?):', dict(same), f'{time.time()-t0:.0f} s')
