"""exits3.py in.pkl item RD OC KA seconds threads TB EXT maxsol out.pkl [west|north] : ways of the next lap with different squares near the left end (fast program); every rest is checked by the plain rule"""
import sys, pickle, time; from one import *; from laps import canon; from lefts import left
def rests3(it, RD, OC, KA, sec, NT, TB, EXT, maxsol, kind='west', pick=(0, 1, 2, 3), rows=0):
    B, meta = probs(it, kind); out = {}; bad = 0; n = 0; info = []
    def f(k): nm, b, lo = B[k]; return nm, lap(b, lo, RD, OC, KA, sec, NT, TB, maxsol=maxsol, ext=EXT, rows=rows, pop=0, tag=f'x{it["name"]}{RD}{OC}{k}'.replace('>', '_'))
    with ThreadPoolExecutor(4) as ex: R = list(ex.map(f, [k for k in pick if k < len(B)]))
    for nm, (sol, end, P) in R:
        Ts = meta[nm][0]; info.append(end.split('time')[1] if 'time' in end else end)
        for st, w in sol:
            n += 1; P = settle(path(st, w)); b, tot = consistent([P], S, Ts)
            if b: bad += 1; continue
            N = trail([P], S, Ts); xe = P[-1][0] - P[-1][1]; xs = P[0][0] - P[0][1]; c = sorted((x - y, y) for x, y in N if xe + 24 < x - y < xs - 24); k = canon(c) if c else ()
            if k not in out: out[k] = dict(trail=c, name=f"{it['name']}>{len(out)}", w=w, start=st, medium=Ts, row=P[-1][1], kind=kind, chain=it.get('chain', []) + [dict(trail=it['trail'], name=it['name'], w=it.get('w'), start=it.get('start'), medium=it.get('medium'))])
    return list(out.values()), n, bad, info
if __name__ == '__main__':
    I = pickle.load(open(sys.argv[1], 'rb')); it = I[int(sys.argv[2])]; RD, OC, KA, sec, NT, TB, EXT, ms = map(int, sys.argv[3:11]); kind = sys.argv[12] if len(sys.argv) > 12 else 'west'; t0 = time.time(); R, n, bad, info = rests3(it, RD, OC, KA, sec, NT, TB, EXT, ms, kind, rows=0); pickle.dump(R, open(sys.argv[11], 'wb')); print(f"{it['name']} {kind} channel {RD},{OC} EXT {EXT}: {n} ways, {bad} wrong, {len(R)} rests, squares {sorted(Counter(len(r['trail']) for r in R).items())[:8]}; {time.time()-t0:.0f} s"); [print('   ', z) for z in info]
    pic = lambda e, w: ' / '.join(''.join('#' if (d, y) in e else '.' for d in range(w)) for y in (0, 1))
    for w in (12, 16): C = Counter(left(r['trail'], w) for r in R if r['trail']); print('  left ends of width', w, ':', len(C)); [print('      ', pic(e, w), k) for e, k in C.most_common(14 if w == 16 else 0)]
