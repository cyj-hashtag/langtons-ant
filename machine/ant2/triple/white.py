"""white.py RD OC K L seconds LV parts out.pkl : complete search for every-lap corners on white ground: 16 ways to leave the wall, tree shared by all cores"""
import sys, pickle, time; from laps import *
RD, OC, K, L, t, LV, parts = map(int, sys.argv[1:8]); src = open('c0.txt').read().split('C white'); B = ['C white' + b for b in src if b.strip()]; t0 = time.time(); d = tempfile.mkdtemp(prefix='wh', dir='/dev/shm'); J = []
for i, b in enumerate(B): open(f'{d}/{i}.txt', 'w').write(b); J += [(i, p) for p in range(parts)]
def one(j):
    q = subprocess.Popen(['./wave', f'{d}/{j[0]}.txt', str(K), '4', '0', str(L), str(OC), str(j[1]), str(parts)], stdout=subprocess.PIPE, text=True, env=dict(os.environ, RD=str(RD), LV=str(LV)))
    try: return q.communicate(timeout=t)[0], 0
    except subprocess.TimeoutExpired: q.kill(); return q.communicate()[0], 1
with ThreadPoolExecutor(44) as ex: R = list(ex.map(one, J))
subprocess.run(['rm', '-rf', d]); keep = {}
for o, l in R:
    ln = None
    for z in o.split('\n'):
        if z.startswith('  SOL'): ln = int(re.search(r'loans (\d+)', z).group(1))
        elif z.startswith('    W'):
            q = z.split(); st = (int(q[1]), int(q[2]), int(q[3])); P = settle(path(st, q[4])); bad, tot = consistent([P], S); c, a, b, outp, inn = info(P)
            if bad == 0 and c: k = canon(c); keep.setdefault(k, dict(path=P, trail=c, loans=ln, turns=b - a, width=c[-1][0] - c[0][0] + 1))
out = sorted(keep.values(), key=lambda g: g['width']); pickle.dump(out, open(sys.argv[8], 'wb')); print(f'white ground, channel {RD},{OC}, K {K}: {len(out)} corners; late parts {sum(l for o, l in R)} of {len(R)}; {time.time()-t0:.0f} s', [(g['width'], len(g['trail']), g['loans'], g['turns']) for g in out[:10]], flush=True)
