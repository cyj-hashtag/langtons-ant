"""perp2.py test | run RD OC0 OC1 seconds threads TB reach : lap A (west) and lap B (north) cross at a right angle, both free from `reach` diagonals before the crossing on.  All phases, both orders in the cycle"""
import sys; from jver import *
V32 = V
def run2(f_text, RD, PL, OC0, OC1, sec, NT, TB, ms, END0, END1, DS, FREE, tag, K0=60, K1=250, rows=0, env={}):
    f = f'/dev/shm/tw_{os.getpid()}_{tag}.txt'; open(f, 'w').write(f_text); e = dict(os.environ, RD=str(RD), PL=str(PL), OC0=str(OC0), OC1=str(OC1), K0=str(K0), K1=str(K1), END0=END0, END1=END1, DS=str(DS), FREE=str(FREE), MAXSOL=str(ms), TB=str(TB), SEC=str(sec), POP='1', ROWS=str(rows), **env); o = subprocess.run(['./two', f, str(NT)], capture_output=True, text=True, env=e); os.remove(f); sol = []; cur = []
    for z in o.stdout.split('\n'):
        if z.startswith('  SOL'): cur = []; sol.append(cur)
        elif z.startswith('    W'): y = z.split(); cur.append(((int(y[1]), int(y[2]), int(y[3])), y[4]))
    m = re.search(r'^END (.*)$', o.stdout, re.M); p = re.search(r'^POP(.*)$', o.stdout, re.M); return sol, m.group(1) if m else 'FAILED ' + o.stdout[-300:].replace('\n', ' ') + o.stderr[-300:], {int(a): int(c) for a, c in (z.split(':') for z in p.group(1).split())} if p else {}
def extend(st, w, n=12): return path(st, w + w[-32:] * n)
def check(sol): P = [extend(*z) for z in sol]; return consistent(P, S)
if __name__ == '__main__' and sys.argv[1] == 'test':
    import cross_a as X
    for keep in (0, 100, 180):
        n = 14; sB = X.back(X.pW, n); wB = V * n + X.r + X.Kx; wB = wB[:len(wB) - keep]; sA = X.back(X.pX, 34); wA = V * 33; txt = f"P k 0 \n{sA[0]} {sA[1]} {sA[2]} {wA}\n{sB[0]} {sB[1]} {sB[2]} {wB}\n"
        sol, end, P = run2(txt, 10, 13, 6, 15 if keep else 7, 25, 40, 26, 2, 'W', 'N', -14, 1000, 't', env=dict(UP0='0', DC='4', LAG='8')); print('last', keep, 'turns of lap B free:', len(sol), 'solutions', [check(s) for s in sol], end[:200])
elif __name__ == '__main__':
    RD, OC0, OC1, sec, NT, TB, reach = map(int, sys.argv[2:9]); PL = RD + 6; J = []
    def wall(h, n): return path((0, 0, h), V * n + 'R')
    for order in ('AB', 'BA'):
        for tx, ty in ((0, 0), (2, 0), (1, 1), (3, 1)):
            nA, nB = 44, 24; L4 = (int(os.environ.get('LAG', '8')) + 3) // 4; ga, gb = reach // 4 + 2, reach // 4 + 2 + L4; eA = wall(0, nA)[-1]; eB = wall(1, nB)[-1]; sA = (4 * ga - eA[0], -eA[1], 0); sB = (1 + tx - eB[0], -4 * gb + ty - eB[1], 1)       # A stands at (4 ga, 0), B at (1+tx, -4 gb+ty)
            sA = sA if (sA[0] + sA[1]) % 2 == 0 else (sA[0] + 1, sA[1], 0); sB = sB if (sB[0] + sB[1]) % 2 == 1 else (sB[0] + 1, sB[1], 1); LA, LB = f"{sA[0]} {sA[1]} {sA[2]} {V*nA}", f"{sB[0]} {sB[1]} {sB[2]} {V*nB}"; J.append((order, tx, ty, f"P x 0 \n{LA}\n{LB}\n" if order == 'AB' else f"P x 0 \n{LB}\n{LA}\n"))
    t0 = time.time()
    for order, tx, ty, txt in J:
        a = (OC0, OC1, 'W', 'N') if order == 'AB' else (OC1, OC0, 'N', 'W'); sol, end, P = run2(txt, RD, PL, a[0], a[1], sec, NT, TB, 5, a[2], a[3], -24, reach, f'{order}{tx}{ty}', K0=60 if order == 'AB' else 250, K1=250 if order == 'AB' else 60, env=dict(UP0='0' if order == 'AB' else '1', DC=os.environ.get('DC', '0'), LAG=os.environ.get('LAG', '8'))); print(f'{order} {tx}{ty}: {len(sol)} solutions', [check(s) for s in sol], end[:150], '| furthest', min(P, default=None), 'most', max(P.values(), default=0), flush=True)
        if sol: pickle.dump(sol, open(f'perp2_{order}{tx}{ty}_{RD}{OC0}{OC1}.pkl', 'wb'))
    print(f'{time.time()-t0:.0f} s')
