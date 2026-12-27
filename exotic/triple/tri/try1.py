from build import *; from collections import Counter
t0 = time.time(); why = Counter(); good = []
c2ok = {k: [w for w in v if (w['move'][1] % 2 == 0) == (k == 'c4')] for k, v in K3['c2'].items()}; [v.sort(key=lambda w: len(w['word'])) for v in c2ok.values()]; print({k: [(w['move'], len(w['word'])) for w in v[:3]] for k, v in c2ok.items()})
for o in itertools.product(('c4', 'O'), repeat=6):
    if o[:5].count('O') > 1: continue
    for iA, A in enumerate(K3['xa'][:12]):
        for iW, W2 in enumerate(K3['ww'][o[4]][:60]):
          for tt, tc in itertools.product(((), (12, 14)), ((), (12,), (12, 14, 14))):
            ch = dict(o=o, A=A, W2=W2, own=None, tt=tt, tc=tc, c2=[c2ok[o[1]][0], c2ok[o[2]][0], c2ok[o[3]][0], c2ok[o[0]][0]])
            for k12 in (30, 31):
                for n2 in (60, 61):
                    try: it, info = spiral(ch, k12, 200, n2, 400, 400); good.append((o, iA, iW, k12, n2, tt, tc, info))
                    except Bad as e: why[str(e)] += 1
print(len(good), 'closed', dict(why.most_common(14)), f'{time.time()-t0:.0f} s')
for g in good[:6]: print(g)
print(Counter(g[0].count('O') for g in good), Counter(g[0] for g in good).most_common(5)); pickle.dump(good, open(T3 + 'tri/closed.pkl', 'wb'))
