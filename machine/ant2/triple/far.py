import pickle, collections
o = pickle.load(open('/hy-tmp/ant2/triple/far65_0.pkl', 'rb')); s = {}
for g in o: s.setdefault(g['chain'][-1]['name'], set()).add((g['cls'], g['row'], len(g['trail'])))
c = collections.Counter(k[0] for k in s); print('crossable patterns by distance d0 (of 32 each):', sorted(c.items(), reverse=True)); print(sorted(s.items(), key=lambda z: (-z[0][0], len(z[0][1])))[:12])
