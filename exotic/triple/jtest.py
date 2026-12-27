"""jtest.py n : joint search on random strips, compared with brute force (all rests of lap 2, each tested alone)"""
import sys; from jt import *; from exits3 import rests3; from quick3 import test3
n = int(sys.argv[1]); I = [i for i in pickle.load(open('rnd.pkl', 'rb')) if i['w'] <= int(sys.argv[2])]; random.Random(4).shuffle(I); I = I[:n]; t0 = time.time(); SM = dict(SITM='1', SUCCM='30', SETM='1', SETG='200', ITAB='20')
def f(i): r = joint(I[i], tag=str(i), sec=20, env=SM); return ['+' if q[1] else '-' if 'complete' in q[2] and 'lost 0' in q[2] else '?' for q in r], [q[2] for q in r]
with ThreadPoolExecutor(20) as ex: R = list(ex.map(f, range(len(I))))
print(len(I), 'strips; joint search:', sum('+' in r[0] for r in R), 'with a third lap;', sum(r[0].count('?') for r in R), f'open; {time.time()-t0:.0f} s'); [print('   ', z) for z in R[0][1][:2]]
def g(i): rs, k, bad, info = rests3(I[i], 5, 4, 8, 20, 1, 20, 60, 3000); return rs, bad, info
t0 = time.time()
with ThreadPoolExecutor(12) as ex: G = list(ex.map(g, range(len(I))))
al = []; [al.extend(dict(r, src=i) for r in G[i][0] if r['trail']) for i in range(len(I))]; s = test3(al, 5, 4, 8, 5); hit = {a['src'] for a, z in zip(al, s) if '+' in z}; print('brute force:', len(al), 'rests,', len(hit), 'strips with a third lap,', sum(any('complete' not in z for z in q[2]) for q in G), f'not complete; {time.time()-t0:.0f} s'); jo = {i for i, r in enumerate(R) if '+' in r[0]}; print('same strips:', jo == hit, 'only joint', sorted(jo - hit)[:10], 'only brute force', sorted(hit - jo)[:10])
