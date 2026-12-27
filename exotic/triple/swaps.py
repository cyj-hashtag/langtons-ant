"""swaps.py RD OCA OCB seconds threads TB list : complete search for places where two laps change places.  Lap A: straight wall going west (row 0).  Lap B comes from below on a steep (S), slanted (T) or straight (V) wall, at distance g below A's wall when both become free; it leaves north (N) or west above A (W).
Type law: an inner lap differs from the outer one by 2 in (column + row) modulo 4.  list = e.g. S,T,V or S10N0 (one case).  Results in swaps_found.pkl, log line per case"""
import sys; from perp2 import *; import xvar as XV
T98 = XV.T; S30 = 'LRRLRRRRLLLLRLRRRRLRRRRLLLLRLR'; E = pickle.load(open('wd54.pkl', 'rb')); by = {(e['turns'], tuple(e['move'])): e['word'] for e in E}; e1, e0 = by[128, (-10, 6)], by[98, (-9, 1)]
i0 = next(i for i in range(98, -1, -1) if e1[:i] == e0[:i] and e1[i + 30:] == e0[i:] and e1[i:i + 30] == S30); U = e0[:i0]
end = lambda p, w: path(p, w + 'R')[-1][:3]
def back(p, w):
    for h in range(4):
        e = end((0, 0, h), w)
        if e[2] == p[2]: return (p[0] - e[0], p[1] - e[1], h)
FREE, LAG = 6, 8
def case(kind, g, ex, order):
    """texts for the two-lap program; B's arriving word ends on row -g at diagonal about FREE + LAG + 2"""
    wA = V * 44; dB = FREE + LAG + 4; sA0 = end((0, 0, 0), wA); xa = FREE + 6; xa += xa % 2; sA = (xa - sA0[0], -sA0[1], 0)
    if kind == 'V': wB = V * 20; per = 32
    elif kind == 'T': wB = V * 8 + T98 * 5; per = 98
    else: wB = V * 14 + U + S30 * 8; per = 30
    e = end((0, 0, 0), wB); y = -g; x = dB - g; x += (2 - ((x + y) - xa)) % 4          # type: B = A + 2
    sB = (x - e[0], y - e[1], 0) if e[2] == 0 else None
    if sB is None: h = e[2]; sB = (x - e[0], y - e[1], 0)
    LA, LB = f"{sA[0]} {sA[1]} {sA[2]} {wA}", f"{sB[0]} {sB[1]} {sB[2]} {wB}"; return (f"P {kind}{g}{ex}{order} 0 \n{LA}\n{LB}\n" if order == 0 else f"P {kind}{g}{ex}{order} 0 \n{LB}\n{LA}\n"), per
def go(kind, g, ex, order, RD, OCA, OCB, sec, NT, TB, ms=40):
    txt, per = case(kind, g, ex, order); a = 0 if order == 0 else 1; env = dict(UPF=str(a), LAG=str(LAG), DZ='-8', DE='-34', ABOVE=str(1 - a)); env['FP' + str(1 - a)] = str(per); oc = (OCA, OCB) if order == 0 else (OCB, OCA); en = ('W', ex) if order == 0 else (ex, 'W'); return run2(txt, RD, RD + 6, oc[0], oc[1], sec, NT, TB, ms, en[0], en[1], -30, FREE, f'{kind}{g}{ex}{order}', K0=250, K1=250, env=env)
if __name__ == '__main__':
    RD, OCA, OCB, sec, NT, TB = map(int, sys.argv[1:7]); L = sys.argv[7].split(','); J = []
    for z in L:
        if len(z) == 1: J += [(z, g, ex, o) for g in (range(20, 25) if z == 'S' else range(10, 13) if z == 'T' else range(9, 15)) for ex in 'NW' for o in (0, 1)]
        else: m = re.match(r'([STV])(\d+)([NW])(\d)', z); J.append((m.group(1), int(m.group(2)), m.group(3), int(m.group(4))))
    found = []; t0 = time.time()
    for k, g, ex, o in J:
        sol, en, P = go(k, g, ex, o, RD, OCA, OCB, sec, NT, TB); c = [check(s) for s in sol]; print(f'{k} g {g} leaves {ex} order {o}: {len(sol)} solutions {c[:4]}', en.split('time')[1][:110] if 'time' in en else en[:300], '| furthest', min(P, default=None), 'most', max(P.values(), default=0), f'| {time.time()-t0:.0f} s', flush=True)
        for s, b in zip(sol, c): found.append(dict(kind=k, g=g, exit=ex, order=o, laps=s, wrong=b))
        if sol: pickle.dump(found, open(f'swaps_{RD}{OCA}{OCB}_{sys.argv[7].replace(",", "")}.pkl', 'wb'))
    print('DONE', len(found), 'solutions', f'{time.time()-t0:.0f} s', flush=True)
