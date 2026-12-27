"""xcorner.py RD OC RDB seconds threads TB corners(c4,O or fam:a:b) rlo rhi : lap B makes an undisturbed outer corner (north -> west); lap A comes from the right on a wall going west, r rows above the beginning of B's corner, and looks for a way through to the left, below B's top wall.  All rows, phases and both orders in the cycle"""
import sys, threading; from jver import *
Q = pickle.load(open('cross_kit.pkl', 'rb')); fam = pickle.load(open('fam2.pkl', 'rb'))
end = lambda p, w: path(p, w + 'R')[-1][:3]
def back(p, w):
    for h in range(4):
        e = end((0, 0, h), w)
        if e[2] == p[2]: return (p[0] - e[0], p[1] - e[1], h)
def setup(corner, r, tx, before, nN=26, nW=30, nA=16, gap=4):
    """B's corner begins at (1,0) heading 1 (parity of the crossing files: squares with even x+y are entered vertically)"""
    p = (1, 0, 1); sB = back(p, V * nN); wB = V * nN + corner + V * nW; e = end((0, 0, 0), V * nA); y = r; x = 1 + 4 * gap + tx; x += (x + y) % 2; return sB, wB, (x - e[0], y - e[1], 0), V * nA
def one(corner, r, tx, before, RD, OC, RDB, sec, NT, TB, ms=3, tag=''):
    sB, wB, sA, wA = setup(corner, r, tx, before); PB = path(sB, wB); T = trail([PB], S); lo = min(x - y for x, y in T if PB[-1][0] - PB[-1][1] + 24 < x - y); f = f'/dev/shm/xc_{os.getpid()}_{tag}.txt'; open(f, 'w').write(f"C xc 1 2 2 2 0 \n{sA[0]} {sA[1]} {sA[2]} {wA}\nB {sB[0]} {sB[1]} {sB[2]} {wB} {before}\n")
    e = dict(os.environ, RD=str(RD), OC=str(OC), RDB=str(RDB), K='60', KA='8', DS=str(lo - 4), DA=str(lo - 2), MAXSOL=str(ms), TB=str(TB), SEC=str(sec), LV3='0', POP='1', SITM='1', SUCCM='1', SETM='1', SETG='1', ITAB='13'); o = subprocess.run(['./joint', f, str(NT)], capture_output=True, text=True, env=e); os.remove(f)
    sol = [((int(y[1]), int(y[2]), int(y[3])), y[4]) for y in (z.split() for z in o.stdout.split('\n') if z.startswith('    W0'))]; m = re.search(r'^END (.*)$', o.stdout, re.M); p = re.search(r'^POP(.*)$', o.stdout, re.M); return sol, m.group(1) if m else 'FAILED ' + o.stdout[-100:].replace('\n', ' '), min((int(a.split(':')[0]) for a in p.group(1).split()), default=None) if p else None, lo, (sB, wB)
if __name__ == '__main__':
    RD, OC, RDB, sec, NT, TB = map(int, sys.argv[1:7]); cs = sys.argv[7]; rlo, rhi = int(sys.argv[8]), int(sys.argv[9])
    C = [(c, Q[c]) for c in cs.split(',')] if not cs.startswith('fam') else [(f['name'], f['word']) for f in fam[int(cs.split(':')[1]):int(cs.split(':')[2])]]
    J = [(nm, w, r, tx, b) for nm, w in C for r in range(rlo, rhi + 1) for tx in (0, 2) for b in (0, 1)]; t0 = time.time(); found = []; st = Counter(); far = []; lines = []
    def g(j):
        nm, w, r, tx, b = j; sol, en, mn, lo, B = one(w, r, tx, b, RD, OC, RDB, sec, NT, TB, tag=f'{nm}_{r}_{tx}_{b}'); st['FAILED' if en.startswith('FAILED') else 'complete' if 'complete' in en else 'found' if 'MAXSOL' in en else 'open'] += 1
        if mn is not None: far.append((mn - lo, nm, r, tx, b))
        for s, wd in sol:
            PA = settle(path(s, wd)); PB = path(*B); inside = PA[-1][1] < PB[-1][1] - 5
            if not inside: st['passes above'] += 1; continue
            PP = [PB, PA] if b else [PA, PB]; bad, tot = consistent(PP, S); found.append(dict(name=nm, r=r, tx=tx, before=b, start=s, w=wd, B=B, wrong=bad)); lines.append(f'FOUND {nm} row {r} phase {tx} order {b}: lap A ends on row {PA[-1][1]}, B on {PB[-1][1]}; wrong readings {bad} of {tot}')
    with ThreadPoolExecutor(max(1, 40 // NT)) as ex: list(ex.map(g, J))
    far.sort(); print(f'channel {RD},{OC} B {RDB}, {cs}, rows {rlo}..{rhi}: {len(J)} cases', dict(st), 'found', len(found), f'{time.time()-t0:.0f} s; nearest to the other side', far[:6]); 
    print('\n'.join(sorted(lines)[:30]))
    if found: pickle.dump(found, open(f'xcorner_{cs.replace(":", "_").replace(",", "_")}_{RD}{OC}.pkl', 'wb'))
