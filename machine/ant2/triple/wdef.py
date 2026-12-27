"""wdef.py RD OC K L seconds LV parts out.pkl : complete search for defects of the top wall (west -> west) on white ground = emitters"""
import sys, pickle, time; from west import *; from emit import vruns, middle
RD, OC, K, L, t, LV, parts = map(int, sys.argv[1:8]); (x, y, h), w0 = vpath(WW, 60, 11); open('/dev/shm/wd.txt', 'w').write(f"C wd 1 2 2 0 0 \n{x} {y} {h} {w0}\n"); t0 = time.time()
def one(p):
    q = subprocess.Popen(['./waved', '/dev/shm/wd.txt', str(K), '4', '0', str(L), str(OC), str(p), str(parts)], stdout=subprocess.PIPE, text=True, env=dict(os.environ, RD=str(RD), LV=str(LV), DISTQ='1', MAXSOL='4000'))
    try: return q.communicate(timeout=t)[0], 0
    except subprocess.TimeoutExpired: q.kill(); return q.communicate()[0], 1
with ThreadPoolExecutor(44) as ex: R = list(ex.map(one, range(parts)))
E = {}; n = 0; seen = set()
for o, l in R:
    ln = None
    for z in o.split('\n'):
        if z.startswith('  SOL'): ln = int(re.search(r'loans (\d+)', z).group(1))
        elif z.startswith('    W'):
            q = z.split(); n += 1; wd = q[4]
            if wd in seen: continue
            seen.add(wd); st = (int(q[1]), int(q[2]), int(q[3])); P = settle(path(st, wd)); m = middle(P)
            if not m or m[0] in E: continue
            bad, tot = consistent([P], S)
            if bad: continue
            u, a, b = m; N = trail([P], S); xe = P[-1][0] - P[-1][1]; xs = P[0][0] - P[0][1]; c = sorted((u2 - v, v) for u2, v in N if xe + 24 < u2 - v < xs - 24); E[u] = dict(word=u, h=a[2], move=(b[0] - a[0], b[1] - a[1]), emits=[(d - (a[0] - a[1]), (y2 - a[1]) % 2) for d, y2 in c], turns=len(u), loans=ln)
Lx = sorted(E.values(), key=lambda e: e['turns']); T = {canon([(d, y) for d, y in e['emits']]) if e['emits'] else () for e in Lx}; pickle.dump(Lx, open(sys.argv[8], 'wb')); print(f'emitters, channel {RD},{OC}: {n} solutions, {len(Lx)} different words, {len(T)} different trails; late {sum(l for o, l in R)} of {parts}; {time.time()-t0:.0f} s', [(e['turns'], e['move'], len(e['emits']), e['loans']) for e in Lx[:14]], flush=True)
