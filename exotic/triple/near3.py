"""near3.py RD OC RDB seconds threads TB gmin gmax : lap 3 goes west close behind laps A and B of the known crossing (both fixed, both must keep their readings); g = rows below lap B's arriving wall.  All phases, all three places in the cycle"""
import sys; from perp2 import *; import xvar as XV
def fixed(k=26, nA=60, nB=30, tail=34, cl=None): PA, PB, pK = XV.laps(cl or XV.C[1], 0, nB, k, nA, tail); mv = lambda P: [(x, y - 1, h, c) for x, y, h, c in P]; return mv(PA), mv(PB)               # one row down: even parity
line = lambda P: f"{P[0][0]} {P[0][1]} {P[0][2]} {''.join(z[3] for z in P)}"
def near(g, tx, place, RD, OC, RDB, sec, NT, TB, PA, PB, ms=1, KA=10, exe='./lapf'):
    y = -61 - g; (x0, y0, h0), t = vpath(WW, 100, 11); dy = y - y0; x = x0 + dy + tx; x -= (x + y) % 2; e = path((x, y, h0), t + 'R')[-1]; 
    # start of the free part about 44 diagonals right of the crossing
    txt = f"C n3 1 2 2 2 0 \n{x} {y} {h0} {t}\nF 2\n{line(PA)} {1 if place >= 1 else 0}\n{line(PB)} {1 if place >= 2 else 0}\n"; f = f'/dev/shm/n3_{os.getpid()}_{g}_{tx}_{place}.txt'; open(f, 'w').write(txt); env = dict(os.environ, RD=str(RD), OC=str(OC), RDB=str(RDB), K='200', KA=str(KA), DS='-30', DA='-14', MAXSOL=str(ms), TB=str(TB), SEC=str(sec), POP='1'); o = subprocess.run([exe, f, str(NT)], capture_output=True, text=True, env=env).stdout; os.remove(f)
    sol = [((int(q[1]), int(q[2]), int(q[3])), q[4]) for q in (z.split() for z in o.split('\n') if z.startswith('    W0'))]; m = re.search(r'^END (.*)$', o, re.M); p = re.search(r'^POP(.*)$', o, re.M); return sol, m.group(1) if m else 'FAILED ' + o[-200:], min((int(a.split(':')[0]) for a in p.group(1).split()), default=None) if p else None
if __name__ == '__main__':
    RD, OC, RDB, sec, NT, TB, g0, g1 = map(int, sys.argv[1:9]); PA, PB = fixed(); print('A and B alone', consistent([PA, PB], S)); J = [(g, tx, pl) for g in range(g0, g1 + 1) for tx in (0, 2) for pl in (0, 1, 2)]; t0 = time.time(); R = []
    def f(j): return j, near(*j, RD, OC, RDB, sec, NT, TB, PA, PB)
    with ThreadPoolExecutor(max(1, 40 // NT)) as ex: R = list(ex.map(f, J))
    st = Counter(r[1].split()[-1] if not r[1].startswith('FAILED') else 'FAILED' for j, r in R); print(f'channel {RD},{OC}, rows {g0}..{g1}: {len(J)} cases', dict(st), f'{time.time()-t0:.0f} s'); far = sorted((r[2], j) for j, r in R if r[2] is not None); print('furthest', far[:10]); G = []
    for j, (sol, end_, mn) in R:
        for s_, w in sol:
            P3 = path(s_, w + w[-32:] * 6); PP = [[P3, PA, PB], [PA, P3, PB], [PA, PB, P3]][j[2]]; b, tot = consistent(PP, S); G.append((j, s_, w, b)); print('FOUND', j, 'wrong readings', b, 'of', tot)
    if G: pickle.dump(G, open(f'near3_{RD}{OC}_{g0}.pkl', 'wb'))
