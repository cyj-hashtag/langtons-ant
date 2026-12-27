from build import *
def cl(L): 
    M = {}
    for W in L: r = W['rel']; k = (r[1] % 2, (r[0] - r[1]) % 4); M.setdefault(k, set()).add(((k[0] + W['move'][1]) % 2, (k[1] + W['move'][0] - W['move'][1]) % 4))
    return {k: sorted(v) for k, v in sorted(M.items())}
print('class = (row mod 2, column - row mod 4), relative to the anchor; in -> out')
for c in ('c4', 'O'): print('one lap over', c, cl(K3['w1'][c]))
print('one lap over a slanted piece', cl(K3['t1']))
for i, A in enumerate(K3['xa'][:3]): print('third lap at crossing 12, way', i, cl(A['third']))
S1 = {}
for A in K3['xa']: S1.setdefault((A['rel'][0] % 4, A['rel'][1], A['move'][0] % 4, A['move'][1] % 4), []).append(cl(A['third']))
print('ways of A1:', {k: len(v) for k, v in S1.items()})
for c in ('c4', 'O'):
    S2 = {}
    for W in K3['ww'][c]: S2.setdefault((W['rel'][1] % 2, (W['rel'][0] - W['rel'][1]) % 4, W['move'][0] % 4, W['move'][1] % 4), []).append(tuple(sorted(cl(W['third']).items(), key=str)))
    print('two laps over', c); [print('    ', k, len(v), {str(z): v.count(z) for z in set(v)}) for k, v in S2.items()]
