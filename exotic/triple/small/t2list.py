"""t2list.py : what compact second laps leave behind (behind c4): list for the search of third laps"""
import sys, pickle; from ring2 import *; sys.path.insert(0, T3); from sols import path, consistent, trail; from patch import Trail
F = {q['id']: q for q in pickle.load(open(T3 + 'fam.pkl', 'rb'))}; S23 = pickle.load(open('heads23.pkl', 'rb')); K = pickle.load(open('kit.pkl', 'rb')); T = Trail({(d + y - 21, y + 1) for d, y in F[4]['trail']}, 2); out = []; W = [(h['word'], 26 - (h['z'][1] - h['p'][1]), 'head') for h in S23['H']] + [(v[2], k, 'climb') for k, v in K['IC'].items()]
for w, de, kind in W:
    st = path((2, -25, 1), V[:0] + 'R')[0]; P0 = path((2, -25 - 4 * 14, 1), V * 14 + w + V * 14); bad, tot = consistent([P0], (2, 2), T); N = trail([P0], (2, 2), T); xe = P0[-1][0] - P0[-1][1]; xs = P0[0][0] - P0[0][1]; c = sorted((x - y, y) for x, y in N if xe + 24 < x - y < xs - 24)
    if bad == 0 and c: out.append(dict(trail=c, name=f'{kind}{len(w)}d{de}', word=w, delta=de))
    else: print('not consistent', kind, len(w), bad)
seen = {}; [seen.setdefault(tuple(q['trail']), q) for q in out]; out = list(seen.values()); print(len(out), 'second laps', [(q['name'], len(q['trail']), q['trail'][0][0], q['trail'][-1][0]) for q in out]); pickle.dump(out, open('T2c.pkl', 'wb'))
