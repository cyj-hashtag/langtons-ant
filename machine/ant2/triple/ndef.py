"""ndef.py RD OC K L seconds LV parts out.pkl : complete search for defects of the right wall (north -> north) on white ground"""
import sys, pickle, time; from laps import *; from wprob import north
RD, OC, K, L, t, LV, parts = map(int, sys.argv[1:8]); (x, y, h), w0, first = north(walls('r', 0)[0], -84, 12); b = f"C nd 1 2 2 0 0 \n{x} {y} {h} {w0[:32 * 11]}\n"; open('/dev/shm/nd.txt', 'w').write(b); t0 = time.time()
def one(p):
    q = subprocess.Popen(['./wave3', '/dev/shm/nd.txt', str(K), '4', '0', str(L), str(OC), str(p), str(parts)], stdout=subprocess.PIPE, text=True, env=dict(os.environ, RD=str(RD), LV=str(LV), WANT='N', MAXSOL='100000'))
    try: return q.communicate(timeout=t)[0], 0
    except subprocess.TimeoutExpired: q.kill(); return q.communicate()[0], 1
with ThreadPoolExecutor(44) as ex: R = list(ex.map(one, range(parts)))
keep = {}; n = 0
for o, l in R:
    ln = None
    for z in o.split('\n'):
        if z.startswith('  SOL'): ln = int(re.search(r'loans (\d+)', z).group(1))
        elif z.startswith('    W'):
            q = z.split(); n += 1; st = (int(q[1]), int(q[2]), int(q[3])); P = settle(path(st, q[4])); bad, tot = consistent([P], S)
            if bad: continue
            N = trail([P], S); xe = P[-1][0] - P[-1][1]; xs = P[0][0] - P[0][1]; c = sorted((u - v, v) for u, v in N if xe + 24 < u - v < xs - 24); a = 0
            while q[4][a:a + 32] == q[4][a + 32:a + 64]: a += 1
            wd = q[4]; e = len(wd); 
            while wd[e - 1] == wd[e - 33]: e -= 1
            i, j = a + 32, e - 32; k = (canon(c) if c else (), (P[-1][0] - st[0]) % 4, (P[-1][1] - st[1]) % 4)
            if k not in keep or keep[k]['turns'] > j - i: keep[k] = dict(path=P, trail=c, loans=ln, turns=j - i, part=(i, j), shift=(P[-1][0] - st[0], P[-1][1] - st[1]), start=st, w=wd)
out = sorted(keep.values(), key=lambda g: len(g['trail'])); pickle.dump(out, open(sys.argv[8], 'wb')); print(f'defects of the right wall, channel {RD},{OC}: {n} solutions, {len(out)} different; late {sum(l for o, l in R)} of {parts}; {time.time()-t0:.0f} s', [(len(g['trail']), g['trail'][-1][0] - g['trail'][0][0] + 1 if g['trail'] else 0, g['turns'], g['shift'][0]) for g in out[:16]])
