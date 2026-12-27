"""perp.py mode RD OC seconds threads TB K [maxsol] : two straight walls cross at a right angle, one of them undisturbed.  mode A: lap B goes north undisturbed, lap A (west) looks for a way through; mode B: lap A goes west undisturbed, lap B (north) looks for a way through.  All alignments, both orders in the cycle"""
import sys; from jver import *
def wall(h, n): return path((0, 0, h), V * n)
def build(mode, tx, ty, before, RD, nfix=44, nfree=20, gap=3):
    if mode == 'A':   # fixed: north wall through (0,0); free: west wall
        Pn = wall(1, nfix); mid = Pn[len(Pn) // 2]; f = (Pn[0][0] - mid[0], Pn[0][1] - mid[1], 1); a = wall(0, nfree); e = a[-1]; s = (a[0][0] - e[0] + 4 * gap + tx, a[0][1] - e[1] + ty, 0); return f, V * nfix, s, V * nfree, 0
    Pw = wall(0, nfix); mid = Pw[len(Pw) // 2]; f = (Pw[0][0] - mid[0], Pw[0][1] - mid[1], 0); a = wall(1, nfree); e = a[-1]; s = (a[0][0] - e[0] + tx, a[0][1] - e[1] - 4 * gap + ty, 1); return f, V * nfix, s, V * nfree, 0
def run1(mode, tx, ty, before, RD, OC, sec, NT, TB, K, ms, env={}):
    f, wf, s, w, d0 = build(mode, tx, ty, before, RD); nm = f'{mode}{tx}{ty}{before}'; fn = f'/dev/shm/pp_{os.getpid()}_{nm}.txt'; open(fn, 'w').write(f"C {nm} 1 2 2 2 0 \n{s[0]} {s[1]} {s[2]} {w}\nB {f[0]} {f[1]} {f[2]} {wf} {before}\n"); e = dict(os.environ, RD=str(RD), OC=str(OC), K=str(K), DS='-20', MAXSOL=str(ms), TB=str(TB), SEC=str(sec), LV3='0', POP='1', WANTN='1' if mode == 'B' else '0', SITM='1', SUCCM='1', SETM='1', SETG='1', ITAB='13', **env)
    if mode == 'B': e.update(DZ='-14', RDZ='5', OCZ='7')
    o = subprocess.run(['./joint2', fn, str(NT)], capture_output=True, text=True, env=e); os.remove(fn); sol = [((int(y[1]), int(y[2]), int(y[3])), y[4]) for y in (z.split() for z in o.stdout.split('\n') if z.startswith('    W0'))]; m = re.search(r'^END (.*)$', o.stdout, re.M); p = re.search(r'^POP(.*)$', o.stdout, re.M); P = {int(a): int(c) for a, c in (z.split(':') for z in p.group(1).split())} if p else {}; return nm, sol, m.group(1) if m else 'FAILED ' + o.stdout[-200:] + o.stderr[-200:], P, (f, wf, before)
if __name__ == '__main__':
    mode = sys.argv[1]; RD, OC, sec, NT, TB, K = map(int, sys.argv[2:8]); ms = int(sys.argv[8]) if len(sys.argv) > 8 else 50; J = [(tx, ty, b) for tx in range(4) for ty in range(4) for b in (0, 1) if (tx + ty) % 2 == 0 and ty < 2]; t0 = time.time()
    with ThreadPoolExecutor(max(1, 40 // NT)) as ex: R = list(ex.map(lambda j: run1(mode, *j, RD, OC, sec, NT, TB, K, ms), J))
    print(f'mode {mode} channel {RD},{OC}: {time.time()-t0:.0f} s'); allw = []
    for nm, sol, end, P, fx in R:
        g = []
        for st, w in sol:
            e = w[-32:]; P1 = path(st, w + e * 10); P2 = path(fx[0], fx[1]); PP = [P2, P1] if fx[2] else [P1, P2]; b, tot = consistent(PP, S); g.append(b); allw.append(dict(name=nm, start=st, w=w, fixed=fx, wrong=b))
        print('  ', nm, len(sol), 'ways', sorted(Counter(g).items())[:3], '|', end.split('time')[1][:150] if 'time' in end else end, '| smallest diagonal', min(P, default=None), max(P.values(), default=0))
    if allw: pickle.dump(allw, open(f'perp_{mode}{RD}{OC}.pkl', 'wb'))
