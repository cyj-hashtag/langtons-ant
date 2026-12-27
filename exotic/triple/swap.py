"""swap.py RD OC K L seconds LV parts out.pkl [gap] : a lap on the steep wall (pass 1) climbs through a wall going west (pass 0); all ten relative positions, complete search in the channel"""
import sys, time; from west import *
Q = pickle.load(open('steep.pkl', 'rb')); U, UP, DN = Q['U'], Q['up'], Q['down']; H0 = next(h for h in range(4) if (lambda p: p[1] == 0 and p[0] == -4)(path((0, 0, h), V + 'R')[-1][:2]))
def climber(m, x=40, y=-60):
    """V^12, turn up, m steep units: start pose and turns, end pose"""
    st = (x, y, H0) if (x + y) % 2 == 0 else (x + 1, y, H0); w = V * 12 + UP + U * m; P = path(st, w + 'R'); return st, w, P[-1][:3]
def swap_problems(m=5, gap=13, name='s'):
    st, w, (xb, yb, hb) = climber(m); B = {}
    for o in range(5):
        for wl in walls('t', yb + gap + o):
            d = xb - yb; (x, y, h), t = vpath(wl, d + yb + gap + o + 44, 11); P = path((x, y, h), t + 'R'); e = P[-1]; nm = f'{name}{o}{wl.ph}'; B[nm] = (f"C {nm} 2 2 2 0 0 \n{x} {y} {h} {t}\n{st[0]} {st[1]} {st[2]} {w}\n", xb - 3 - (yb + gap + o))
    return B
def solve(B, RD, OC, K, L, t, LV, parts, jobs=44, maxsol=200, mode='3', env={}):
    d = tempfile.mkdtemp(prefix='sw', dir='/dev/shm'); J = []
    for nm, (b, dx) in B.items(): open(f'{d}/{nm}.txt', 'w').write(b); J += [(nm, p) for p in range(parts)]
    random.Random(2).shuffle(J)
    def one(j):
        nm, p = j; q = subprocess.Popen(['./waves', f'{d}/{nm}.txt', str(K), '4', mode, str(L), str(OC), str(p), str(max(2, parts))], stdout=subprocess.PIPE, text=True, env=dict(os.environ, RD=str(RD), DS=str(B[nm][1] - 16), LV=str(LV if parts > 1 else 100000), SWAP='1', MAXSOL=str(maxsol), **env))
        try: return nm, q.communicate(timeout=t)[0], 0
        except subprocess.TimeoutExpired: q.kill(); return nm, q.communicate()[0], 1
    with ThreadPoolExecutor(jobs) as ex: R = list(ex.map(one, J))
    subprocess.run(['rm', '-rf', d]); late = {}; sol = {}
    for nm, o, l in R:
        late[nm] = late.get(nm, 0) + l; ln = None; W = {}
        for z in o.split('\n'):
            if z.startswith('  SOL'): ln = int(re.search(r'loans (\d+)', z).group(1)); W = {}
            elif z.startswith('    W'):
                y = z.split(); W[int(y[0][1:])] = ((int(y[1]), int(y[2]), int(y[3])), y[4])
                if len(W) == 2: sol.setdefault((nm, W[0][1], W[1][1]), dict(name=nm, loans=ln, laps=[W[0], W[1]]))
    return list(sol.values()), late
if __name__ == '__main__':
    RD, OC, K, L, t, LV, parts = map(int, sys.argv[1:8]); gap = int(sys.argv[9]) if len(sys.argv) > 9 else 13; B = swap_problems(gap=gap); t0 = time.time(); sol, late = solve(B, RD, OC, K, L, t, LV, parts); good = []
    for s in sol:
        P = [settle(path(*z)) for z in s['laps']]; bad, tot = consistent(P, S); s['bad'] = bad
        if bad == 0: s['rows'] = [p[-1][1] for p in P]; good.append(s)
    pickle.dump(good, open(sys.argv[8], 'wb')); print(f'swap, channel {RD},{OC}, gap {gap}: {len(sol)} solutions, {len(good)} pass the check; late {({k: v for k, v in late.items() if v})} of {parts}; {time.time()-t0:.0f} s', [(g['name'], g['loans'], g['rows'], [len(z[1]) for z in g['laps']]) for g in sorted(good, key=lambda g: g['loans'])[:8]], flush=True)
