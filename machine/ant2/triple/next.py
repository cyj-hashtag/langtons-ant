"""next.py in.pkl out.pkl RD OC KA seconds parts LV [max] : laps going west across the strips of in.pkl; keeps all different rests (every one checked by the plain rule)"""
import pickle, sys, time; from early import *; from laps import canon
def rests(I, RD, OC, KA, t, parts, LV, maxsol=4000, before=8):
    S3, late, n = run(I, RD, OC, KA, t, before, parts, LV, maxsol=maxsol); out = {}; bad = 0
    for s in S3:
        P = settle(path(s['start'], s['w'])); b, tot = consistent([P], S, s['medium'])
        if b: bad += 1; continue
        N = trail([P], S, s['medium']); xe = P[-1][0] - P[-1][1]; xs = P[0][0] - P[0][1]; c = sorted((x - y, y) for x, y in N if xe + 24 < x - y < xs - 24); k = canon(c) if c else ()
        if k not in out or len(s['w']) < len(out[k]['w']): out[k] = dict(trail=c, name=f"{s['strip']}>{len(out)}", chain=I[s['item']].get('chain', []) + [dict(trail=I[s['item']]['trail'], name=s['strip'])], w=s['w'], start=s['start'], medium=s['medium'], loans=s['loans'], row=P[-1][1] - P[0][1])
    return list(out.values()), len(S3), late, n, bad
if __name__ == '__main__':
    RD, OC, KA, t, parts, LV = map(int, sys.argv[3:9]); I = pickle.load(open(sys.argv[1], 'rb')); I = I[:int(sys.argv[9])] if len(sys.argv) > 9 else I; t0 = time.time(); R, w, late, n, bad = rests(I, RD, OC, KA, t, parts, LV); pickle.dump(R, open(sys.argv[2], 'wb')); print(f'{sys.argv[1]} channel {RD},{OC}: {w} ways ({bad} with wrong readings), late {late} of {n}, {len(R)} different rests; squares', sorted(Counter(len(r["trail"]) for r in R).items())[:12], f'{time.time()-t0:.0f} s', flush=True)
