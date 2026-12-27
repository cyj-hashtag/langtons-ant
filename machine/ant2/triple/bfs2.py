"""bfs2.py seconds K RD cap longest in.pkl out.pkl : explores the family of every-lap corners again, with the diagonal pruning; parents = corners whose trail begins (from the right) in a new way first"""
import sys, pickle, time; from bfs import *
T0 = time.time(); sec, K, RD, cap, L = float(sys.argv[1]), int(sys.argv[2]), sys.argv[3], int(sys.argv[4]), int(sys.argv[5]); os.environ['RD'] = RD; known = {}; done = set()
def head(c): r = c[-1][0]; return frozenset((d, y) for d, y in c if d > r - 30)
for q in pickle.load(open(sys.argv[6], 'rb')): known[sig(q['trail'])] = q
n = max(q['id'] for q in known.values()); heads = {}
for s, q in known.items(): heads.setdefault(head(q['trail']), []).append(s)
used = {}
while time.time() - T0 < sec:
    # next parent: a head that has been used least, narrowest trail
    c = [(used.get(h, 0), min(known[s]['turns'] for s in L2 if s not in done), h) for h, L2 in heads.items() if any(s not in done for s in L2)]
    if not c: break
    u, w, h = min(c, key=lambda z: z[:2]); s = min((s for s in heads[h] if s not in done), key=lambda s: known[s]['turns']); done.add(s); used[h] = u + 1; q = known[s]; P = q['path']; a, b = q['part']; idx = {id(p): j for j, p in enumerate(P)}
    t = tickets(P, f"c{q['id']}", y0=P[a][1] - 40, after=lambda p: idx[id(p)] >= a - 40, upto=lambda p: idx[id(p)] < b + 40); r = solve(t, K, cap, L, t=60); new = 0
    for ln, st, wd in r:
        P2 = settle(path(st, wd)); c2, a2, b2, o2, i2 = info(P2); s2 = sig(c2)
        if not c2 or s2 in known: continue
        bad, tot = consistent([P2], S)
        if bad: continue
        n += 1; new += 1; known[s2] = dict(id=n, parent=q['id'], loans=ln, path=P2, trail=c2, width=c2[-1][0] - c2[0][0] + 1, squares=len(c2), part=(a2, b2), out=o2, inn=i2, turns=b2 - a2); heads.setdefault(head(c2), []).append(s2)
    print(f"{time.time()-T0:.0f} s: corner {q['id']} ({q['turns']} turns, width {q['width']}): {len(t)} exits, {len(r)} solutions, {new} new; known {len(known)}, different heads {len(heads)}", flush=True); pickle.dump(list(known.values()), open(sys.argv[7], 'wb'))
