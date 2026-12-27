"""endings.py K RD OC : takes the second laps with the right end of A, leaves their paths in the last part and collects all other endings; writes one group for multi.py"""
import sys, time; from level2 import *; from variants import tickets; from quick import test
K, RD, OC = map(int, sys.argv[1:4]); C = pickle.load(open('cuts.pkl', 'rb')); L = pickle.load(open('L2s.pkl', 'rb')); A = [c for c in C if c['name'] == 'A30'][0]; k = rend(A['trail'], 12); Sx = [g for g in L if rend(g['trail'], 12) == k]; t0 = time.time(); out = {}
for g in Sx:
    c = g['trail']; print(g['name'], 'loans', g['loans'], 'row', g['row'], 'squares', len(c), 'diagonals', (c[0][0], c[-1][0])); 
    for y in (1, 0): print('    ' + ''.join('#' if (d, y) in c else '.' for d in range(-26, 30)))
json = []
for gi, g in enumerate(Sx):
    P = g['path']; T = g['medium']; hi = max(x - y for x, y in T.c); lo = min(x - y for x, y in T.c); t = tickets(P, f'e{gi}', y0=-300, medium=T, after=lambda p: p[0] - p[1] < hi - 10, upto=lambda p: p[0] - p[1] > lo - 34); json.append(len(t)); d = tempfile.mkdtemp(prefix='en', dir='/dev/shm'); J = []
    for i in range(44):
        b = t[i::44]
        if b: open(f'{d}/{i}.txt', 'w').write(''.join(b)); J.append(f'{d}/{i}.txt')
    def one(f):
        q = subprocess.Popen(['./wave', f, str(K), '4', '0', '1300', str(OC)], stdout=subprocess.PIPE, text=True, env=dict(os.environ, RD=str(RD), DS=str(lo - 4), MAXSOL='3000'))
        try: return q.communicate(timeout=25)[0]
        except subprocess.TimeoutExpired: q.kill(); return q.communicate()[0]
    with ThreadPoolExecutor(44) as ex: R = list(ex.map(one, J))
    subprocess.run(['rm', '-rf', d])
    for o in R:
        ln = None
        for z in o.split('\n'):
            if z.startswith('  SOL'): ln = int(re.search(r'loans (\d+)', z).group(1))
            elif z.startswith('    W'):
                y = z.split(); st = (int(y[1]), int(y[2]), int(y[3])); w = y[4]; P2 = path(st, w + w[-32:] * 6); N = trail([P2], S, T); xe = P2[-1][0] - P2[-1][1]; xs = P2[0][0] - P2[0][1]; c = sorted((a - b, b) for a, b in N if xe + 22 < a - b < xs - 24)
                if c: out.setdefault((gi, tuple(c)), dict(trail=c, start=st, w=w, medium=T, loans=ln, row=P2[-1][1], name=f'{g["name"]}e'))
print(len(Sx), 'laps, exits', json, '->', len(out), 'different second laps', f'{time.time()-t0:.0f} s; left ends', len({lend(c) for gi, c in out}), 'right ends', len({rend(c, 12) for gi, c in out})); pickle.dump([dict(v, base=gi) for (gi, c), v in out.items()], open('endA.pkl', 'wb'))
