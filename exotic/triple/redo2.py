"""redo2.py : second laps going west across the trails of c4 and O, with the corrected rest; writes w2.pkl"""
import pickle, sys, time; from early import *; from laps import canon; from law3 import balance
def lst(q):
    q = q[0] if isinstance(q, list) else q; q = q['trail'] if isinstance(q, dict) else q
    return sorted((x - y, y) for x, y in q.c) if hasattr(q, 'c') else q
if __name__ == '__main__':
    t0 = time.time(); I = [dict(trail=lst(pickle.load(open('c4.pkl', 'rb'))), name='c4'), dict(trail=lst(pickle.load(open('o39.pkl', 'rb'))), name='O')]; S3, late, n = run(I, 5, 4, 8, 20, 8, 11, 3, maxsol=4000); out = {}; bad = Counter()
    for s in S3:
        P = settle(path(s['start'], s['w'])); b, tot = consistent([P], S, s['medium'])
        if b: bad['wrong readings'] += 1; continue
        N = trail([P], S, s['medium']); xe = P[-1][0] - P[-1][1]; xs = P[0][0] - P[0][1]; c = sorted((x - y, y) for x, y in N if xe + 24 < x - y < xs - 24); m = len(s['medium'].c); bad[(len(c) - m) % 4] += 1
        k = (s['strip'], canon(c)); row = P[-1][1] - P[0][1]
        if k not in out or len(s['w']) < len(out[k]['w']): out[k] = dict(trail=c, name=f"{s['strip']}w{len(out)}", first=s['strip'], w=s['w'], start=s['start'], medium=s['medium'], loans=s['loans'], row=row)
    out = list(out.values()); pickle.dump(out, open('w2.pkl', 'wb')); print(len(S3), 'ways, late', late, 'of', n, '| changes modulo 4:', dict(bad), '|', len(out), 'different rests, squares', sorted(Counter(len(o['trail']) for o in out).items()), f'{time.time()-t0:.0f} s')
