"""third.py fam.pkl lap2.pkl K out.pkl [cap] [longest] [how many corners of the family] : third lap: a known corner path (or a straight wall) until it touches the trail behind laps 1 and 2, then free with K loans"""
import sys, pickle, time
from near import *
if __name__ == '__main__':
    F = {q['id']: q for q in pickle.load(open(sys.argv[1], 'rb'))}; L2 = pickle.load(open(sys.argv[2], 'rb')); K = int(sys.argv[3]); cap = int(sys.argv[5]) if len(sys.argv) > 5 else 20; L = int(sys.argv[6]) if len(sys.argv) > 6 else 900; nc = int(sys.argv[7]) if len(sys.argv) > 7 else 2; t0 = time.time()
    G = {('t', i): dict(trail=q['trail']) for i, q in enumerate(L2)}; cs = [1, 4] + [i for i in sorted(F, key=lambda i: F[i]['turns']) if i not in (1, 4)][:max(0, nc - 2)]; H = dict(F); H.update(G); B, meta = make(H, cs, list(G)); 
    # the same first contact and the same squares near it give the same walk: keep all, wave is fast
    res = run([b.replace(f"C n", "C n", 1) for b in B], K, cap, L, t=85, env=dict(RD='14')); good = []
    for name, ln, st, w in res:
        c, t, tx, ty, Ts, ct, n = meta[name]; P = settle(path(st, w)); bad, tot = consistent([P], S, Ts)
        if bad == 0: good.append(dict(corner=c, lap2=t[1], shift=(tx, ty), medium=Ts, loans=ln, path=P, contact=ct, of=n))
    pickle.dump(good, open(sys.argv[4], 'wb')); print(f'K {K}: {len(B)} tickets, {len(res)} solutions, {len(good)} pass the check, {time.time()-t0:.0f} s')
    for g in good[:20]: print('   corner', g['corner'], 'behind inner corner', L2[g['lap2']]['name'], 'shift', g['shift'], 'loans', g['loans'], 'contact after', g['contact'], 'of', g['of'], 'way out', g['path'][-1][:2])
