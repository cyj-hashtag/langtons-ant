"""proof.py in.pkl [name] : board of a double spiral from parts -> real ant -> certificate; saves the board (ant on (0,0) facing north)"""
import sys, pickle, time; from ring2 import *; from shrink import count
seg, h0 = pickle.load(open(sys.argv[1], 'rb')); t0 = time.time(); n, late, B = count(seg, h0, 60); b = [(x, y) for x, y in B]
for _ in range(h0): b = [(-y, x) for x, y in b]
print(n, 'black squares; late ones', late[-5:]); a = ce.Ant(b); N = 300000; T = ''.join('L' if t else 'R' for t in a.run(N)); W = ''.join(build(seg, 30)); print('real ant,', f'{N:,}', 'steps, exactly as designed:', T == W[:N], f'{time.time()-t0:.0f} s', flush=True)
s = [(x, k, [1 if c == 'L' else 0 for c in w]) for x, k, w in seg]; ok = None
for m0 in range(0, 40, 4):                                      # blocks of two pairs of laps, beginning with pair number m0
    i = next(i for i, z in enumerate(s) if z[1] > 0 and z[0] + m0 >= 1); f = lambda j, m: (s[j][0] + s[j][1] * m, 2 * s[j][1], s[j][2]); two = [f(j, m0) for j in range(i, len(s))] + [f(j, m0 + 1) for j in range(len(s))] + [f(j, m0 + 2) for j in range(i)]
    if min(z[0] for z in two) < 1: continue
    lead = sum(len(w) for w in build(seg, m0)) + sum(32 * (s[j][0] + s[j][1] * m0) + len(s[j][2]) for j in range(i))
    try: ok = ce.check(b, lead, two); print('PROVED from pair', m0, ':', ok, f'{time.time()-t0:.0f} s'); break
    except ce.Fail as e: print('   not from pair', m0, ':', e, f'{time.time()-t0:.0f} s', flush=True)
    if time.time() - t0 > 85: break
if ok and len(sys.argv) > 2: open(sys.argv[2] + '.txt', 'w', newline='\n').write(''.join(f'{x} {y}\n' for x, y in sorted(b))); print('saved', sys.argv[2] + '.txt')
