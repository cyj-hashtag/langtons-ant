"""compose.py fam.pkl emitters.pkl corner out.pkl [kmax] [most] : first laps = known corner + k copies of V + one emitter; keeps the self-consistent ones with their trails"""
import sys, pickle, time; from west import *; from emit import vruns
def west_start(P):
    """index of the first whole V (phase 0) of the top wall"""
    w = ''.join(p[3] for p in P)
    for i, j in vruns(w):
        if j - i >= 64 and P[i][2] == P[min(i + 32, len(P) - 1)][2] and P[min(i + 32, len(P) - 1)][0] - P[i][0] == -4: return i
if __name__ == '__main__':
    F = {q['id']: q for q in pickle.load(open(sys.argv[1], 'rb'))}; E = pickle.load(open(sys.argv[2], 'rb')); c = int(sys.argv[3]); km = int(sys.argv[5]) if len(sys.argv) > 5 else 3; most = int(sys.argv[6]) if len(sys.argv) > 6 else 10**9; P = F[c]['path']; w = ''.join(p[3] for p in P); i = west_start(P); st = P[0][:3]; out = []; seen = set(); t0 = time.time()
    print('corner', c, 'top wall from', P[i][:3], 'diagonal', P[i][0] - P[i][1], 'emitter heading', E[0]['h'])
    for k in range(km + 1):
        for e in E:
            if e['h'] != P[i][2] or len(out) >= most: continue
            u = w[:i] + V * k + e['word'] + V * 16; Q = path(st, u); bad, tot = consistent([Q], S)
            if bad: continue
            N = trail([Q], S); xe = Q[-1][0] - Q[-1][1]; xs = Q[0][0] - Q[0][1]; t = sorted((x - y, y) for x, y in N if xe + 24 < x - y < xs - 24)
            if canon(t) in seen: continue
            seen.add(canon(t)); out.append(dict(trail=t, name=(c, k, e['turns'], e['move']), path=Q, word=u, start=st, climb=e['move']))
    ref = F[c]['trail']; dif = [max([d for d in range(-90, 60) if [z for z in q['trail'] if z[0] == d] != [z for z in ref if z[0] == d]] + [-99]) for q in out]; print(len(out), 'first laps;', f'{time.time()-t0:.0f} s; first difference from the bare corner at diagonals', sorted(set(dif), reverse=True)); G = {}
    for q, d in zip(out, dif): G.setdefault(d, []).append(q)
    pickle.dump([dict(dc=d + 1, items=v[:400]) for d, v in sorted(G.items(), reverse=True)], open(sys.argv[4], 'wb')); print([(d, len(v)) for d, v in sorted(G.items(), reverse=True)])
