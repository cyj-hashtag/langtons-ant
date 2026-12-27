"""northx.py width RD OC K L seconds out.pkl : a wall going north crosses every small trail (four alignments) and goes on north; keeps the crossings that leave nothing, and turns them round"""
import sys, time; from laps import *; from swallow import turn_round
w, RD, OC, K, L, t = map(int, sys.argv[1:7]); I = []; cells = [(d, y) for d in range(w) for y in (0, 1)]; seen = set()
for m in range(1, 1 << len(cells)):
    c = tuple(cells[i] for i in range(len(cells)) if m >> i & 1)
    if c[0][0] != 0 or canon(c) in seen: continue
    seen.add(canon(c)); I.append(sorted(c))
t0 = time.time(); d = tempfile.mkdtemp(prefix='nx', dir='/dev/shm'); J = []
for i, c in enumerate(I):
    B, meta = problems(as_trail(c), f't{i}')
    for b, nm in zip(B, meta): J.append((i, nm, b, meta[nm]))
def one(j):
    i, nm, b, m = j; f = f'{d}/{nm}.txt'; open(f, 'w').write(b); q = subprocess.Popen(['./wave3', f, str(K), '4', '0', str(L), str(OC), '0', '2'], stdout=subprocess.PIPE, text=True, env=dict(os.environ, RD=str(RD), LV='100000', WANT='N', DS=str(m[1] - 6), DA=str(m[1] - 6), KA='60', MAXSOL='40')); late = 0
    try: o = q.communicate(timeout=t)[0]
    except subprocess.TimeoutExpired: q.kill(); o = q.communicate()[0]; late = 1
    os.remove(f); r = []; ln = None
    for l in o.split('\n'):
        if l.startswith('  SOL'): ln = int(re.search(r'loans (\d+)', l).group(1))
        elif l.startswith('    W'): z = l.split(); r.append((ln, (int(z[1]), int(z[2]), int(z[3])), z[4]))
    return i, nm, m, r, late
with ThreadPoolExecutor(44) as ex: R = list(ex.map(one, J))
subprocess.run(['rm', '-rf', d]); npass = set(); em = {}; cross = []
for i, nm, m, r, l in R:
    for ln, st, wd in r:
        P = settle(path(st, wd)); bad, tot = consistent([P], S, m[0])
        if bad: continue
        npass.add(i); N = trail([P], S, m[0]); xe = P[-1][0] - P[-1][1]; xs = P[0][0] - P[0][1]; c = sorted((u - v, v) for u, v in N if xe + 24 < u - v < xs - 24); cross.append(dict(trail_in=I[i], trail=c, start=st, w=wd, medium=m[0], loans=ln, shift=(P[-1][0] - st[0], P[-1][1] - st[1])))
        if not c:
            Q = turn_round(P); b2, t2 = consistent([Q], S); k = (canon(I[i]), Q[-1][0] - Q[0][0])
            if b2 == 0 and k not in em: em[k] = dict(path=Q, emits=I[i], shift=(Q[-1][0] - Q[0][0], Q[-1][1] - Q[0][1]), loans=ln)
            elif b2: print('turned round but inconsistent', b2, t2)
pickle.dump(dict(cross=cross, emit=list(em.values())), open(sys.argv[7], 'wb')); print(f'{len(I)} trails up to width {w}: {len(npass)} crossed by a wall going north, {len(cross)} ways, {len(em)} different emitters; late {sum(r[4] for r in R)} of {len(J)}; {time.time()-t0:.0f} s; column changes {sorted({e["shift"][0] for e in em.values()})}')
