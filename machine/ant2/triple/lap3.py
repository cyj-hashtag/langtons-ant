"""lap3.py : takes the second laps of endA.pkl that a third lap can cross, computes the third laps and checks all three laps together by the plain rule (consistency of every first reading).  Writes three.pkl"""
import sys, time; from level2 import *; from quick import test
I = pickle.load(open('endA.pkl', 'rb')); r = test(I, 5, 4, 8, 3); G = [it for it, z in zip(I, r) if '+' in z]; print(len(G), 'second laps with a third behind them'); K2, late, nj, n, hit = collect(G, 5, 4, 12, 7, 11, 8, 6); clean = K2.pop('clean', []); out = []
for k, v in K2.items():
    for g in v.values():
        a = G[g['item']]; P2 = settle(path(a['start'], a['w'])); P3 = settle(path(g['start'], g['w'])); b2 = consistent([P2], S, a['medium']); b3 = consistent([P3], S, g['medium']); out.append(dict(lap2=a, lap3=g, ok=(b2[0] == 0 and b3[0] == 0)))
print(n, 'ways,', len(out), 'kept, all consistent:', all(o['ok'] for o in out), '; clean', len(clean), '; late', late, 'of', nj); out.sort(key=lambda o: (len(o['lap3']['trail']), o['lap3']['loans']))
for o in out[:6]: print('   lap 2:', o['lap2']['name'], 'loans', o['lap2']['loans'], 'row', o['lap2']['row'], len(o['lap2']['trail']), 'squares left | lap 3: loans', o['lap3']['loans'], 'row', o['lap3']['row'], len(o['lap3']['trail']), 'squares left')
print('second laps used:', len({o['lap3']['item'] for o in out}), 'left ends', len({lend(o['lap3']['trail']) for o in out}), 'right ends', len({rend(o['lap3']['trail'], 12) for o in out})); pickle.dump(out, open('three.pkl', 'wb'))
