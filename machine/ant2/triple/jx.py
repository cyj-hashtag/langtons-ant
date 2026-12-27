"""jx.py RD OC RD3 OC3 seconds threads TB maxsol k... [corner=c4|O] : crossing of laps A and B with lap 3 inside.  Lap B (climb, crossing word, k copies north, corner) is fixed; lap A goes west through B's wall and through the trail of B's corner; the set of all third laps is carried along"""
import sys; from jver import *; import cross_a as X
CL = pickle.load(open('climbs.pkl', 'rb')); T98 = X.r[-98:]
def bline(k, corner, climb=None, n=14, tail=28):
    """lap B: whole copies of V, climb (default: the known 120 turns), crossing word, k copies of V, corner, wall"""
    c = climb or X.r; st = X.back(X.pW, 0); e = path(X.pW, X.r + 'R')[-1][:3]                       # pose at the beginning of the crossing word
    w0 = V * n + c; 
    for h in range(4):
        z = path((0, 0, h), w0 + 'R')[-1]
        if z[2] == e[2]: s = (e[0] - z[0], e[1] - z[1], h); break
    return s, w0 + X.Kx + V * k + corner + V * tail, len(w0) + len(X.Kx) + 32 * k + len(corner)
def xproblem(k, corner, climb=None, free=1, nA=34, kind3='west', RD=8):
    sB, wB, m = bline(k, corner, climb); PB = path(sB, wB); lo = min(x - y for x, y in trail([PB], S) if PB[-1][0] - PB[-1][1] + 24 < x - y); sA = X.back(X.pX, nA); wA = V * (nA - free); hi = 34 if climb is None else max(34, max(x - y for x, y in trail([PB], S) if x - y < PB[0][0] - PB[0][1] - 20)); D = hi + int(os.environ.get('LD', 8 + RD + 10)); A = arrivals(D, kind3)
    return f"C x{k} 1 2 2 2 0 \n{sA[0]} {sA[1]} {sA[2]} {wA}\nA {len(A)}\n" + ''.join(f'{x} {y} {h} {w} {D}\n' for x, y, h, w in A) + f'B {sB[0]} {sB[1]} {sB[2]} {wB} 0\n', lo, (sB, wB)
def runx(k, corner, RD, OC, RD3, OC3, sec, NT, TB, maxsol, climb=None, free=1, KA=10, K=40, env={}, tag='', LV3=1, kind3='west', exe='./joint', left=None):
    b, lo, B = xproblem(k, corner, climb, free, kind3=kind3, RD=RD); lo = lo if left is None else left; f = f'/dev/shm/jx_{os.getpid()}_{tag}{k}.txt'; open(f, 'w').write(b); e = dict(os.environ, RD=str(RD), OC=str(OC), KA=str(KA), K=str(K), RD3=str(RD3), OC3=str(OC3), DS=str(lo - 4), DA=str(lo - 2), MAXSOL=str(maxsol), TB=str(TB), SEC=str(sec), LV3=str(LV3), POP='1', **env)
    o = subprocess.run([exe, f, str(NT)], capture_output=True, text=True, env=e); os.remove(f); sol = [((int(y[1]), int(y[2]), int(y[3])), y[4]) for y in (z.split() for z in o.stdout.split('\n') if z.startswith('    W0'))]; m = re.search(r'^END (.*)$', o.stdout, re.M); p = re.search(r'^POP(.*)$', o.stdout, re.M); return sol, m.group(1) if m else 'FAILED ' + o.stdout[-300:] + o.stderr[-300:], {int(a): int(c) for a, c in (z.split(':') for z in p.group(1).split())} if p else {}, lo, B
def restx(st, w, B):
    PA = settle(path(st, w)); PB = path(*B); b, tot = consistent([PA, PB], S); xe = max(PA[-1][0] - PA[-1][1], PB[-1][0] - PB[-1][1]); xs = min(PA[0][0] - PA[0][1], PB[0][0] - PB[0][1]); c = sorted((x - y, y) for x, y in trail([PA, PB], S) if xe + 24 < x - y < xs - 24); return b, c, PA
if __name__ == '__main__':
    RD, OC, RD3, OC3, sec, NT, TB, ms = map(int, sys.argv[1:9]); cs = [a for a in sys.argv[9:] if '=' in a]; corner = X.Q['O'] if 'corner=O' in cs else X.Q['c4']; lv = 0 if 'plain' in ' '.join(cs) else 1; k3 = next((a[4:] for a in cs if a.startswith('arr=')), 'west'); ks = [int(a) for a in sys.argv[9:] if '=' not in a]; env = dict(SITM=os.environ.get('SITM', '6'), SUCCM=os.environ.get('SUCCM', '200'), SETM='6', SETG='1500', ITAB=os.environ.get('ITAB', '23'))
    def f(k): return k, runx(k, corner, RD, OC, RD3, OC3, sec, NT, TB, ms, free=next((int(a[5:]) for a in cs if a.startswith('free=')), 1), K=next((int(a[2:]) for a in cs if a.startswith('K=')), 40), env=env, LV3=lv, kind3=k3, left=-9 if 'only=x' in cs else None, tag=f'{RD}{OC}{RD3}{OC3}{k3}')
    with ThreadPoolExecutor(int(os.environ.get('JOBS', '8'))) as ex: R = list(ex.map(f, ks))
    for k, (sol, end, P, lo, B) in R:
        print('k', k, cs, f'A {RD},{OC} lap 3 {RD3},{OC3}:', len(sol), 'solutions;', end.split('time')[1] if 'time' in end else end, '| left end of the corner trail', lo, 'smallest diagonal reached', min(P, default=None)); G = []
        for st, w in sol[:40]: b, c, PA = restx(st, w, B); r = third(c, RD3, OC3, 10, 10, before=24); ok = [q for q in r if len(q) > 2 and q[1] == 0]; G.append(dict(k=k, start=st, w=w, B=B, wrong=b, trail=c, third=r)); print('      lap A wrong readings', b, 'squares left', len(c), 'third lap found again:', len(ok), 'of', len(r)) if len(G) <= 3 else None
        if G: pickle.dump(G, open(f'jx_{k}_{len(corner)}_{RD}{OC}{RD3}{OC3}{"_all" if ms > 10 else ""}.pkl', 'wb'))
