"""final.py : the smallest double spiral so far as a plain board (ant on (0,0) facing north), proved with the real ant; writes double_small.txt"""
import sys, pickle, time; from ring2 import *
M = sorted([m for p in range(4) for m in pickle.load(open(f'mom_{p}.pkl', 'rb'))], key=lambda z: z[0]); t0 = time.time()
for k, i, t, h, B, seg, n in M[:3]:
    b = list(B)
    for _ in range(h): b = [(-y, x) for x, y in b]
    s = [(a, g, [1 if c == 'L' else 0 for c in w]) for a, g, w in seg]; words = build(seg, 30); T = ''.join('L' if z else 'R' for z in ce.Ant(b).run(300000)); same = T == ''.join(words)[t:t + 300000]
    for m0 in range(2, 24, 2):
        i0 = next(i for i, z in enumerate(s) if z[1] > 0); f = lambda j, m: (s[j][0] + s[j][1] * m, 2 * s[j][1], s[j][2]); two = [f(j, m0) for j in range(i0, len(s))] + [f(j, m0 + 1) for j in range(len(s))] + [f(j, m0 + 2) for j in range(i0)]
        if min(z[0] for z in two) < 1: continue
        lead = sum(len(w) for w in build(seg, m0)) + sum(32 * (s[j][0] + s[j][1] * m0) + len(s[j][2]) for j in range(i0)) - t
        try: ok = ce.check(b, lead, two); break
        except ce.Fail as e: ok = None
    print(k, 'squares; real ant as designed:', same, '; proved:', bool(ok), ok and {q: ok[q] for q in ('t0', 'lap', 'growth', 'shift')}, f'{time.time()-t0:.0f} s')
    if ok and same: open('double_small.txt', 'w', newline='\n').write(''.join(f'{x} {y}\n' for x, y in sorted(b))); xs = [x for x, y in b]; ys = [y for x, y in b]; print('saved double_small.txt, box', (min(xs), max(xs)), (min(ys), max(ys))); break
