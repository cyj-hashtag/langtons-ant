"""jver.py : independent check of solutions of the joint search: rest of lap 2 by the plain rule, lap 3 by the single-lap program, then all laps by the plain rule"""
import sys; from jt import *; from quick3 import test3
def restof(st, w, Ts):
    P = settle(path(st, w)); b, tot = consistent([P], S, Ts); N = trail([P], S, Ts); xe = P[-1][0] - P[-1][1]; xs = P[0][0] - P[0][1]; return b, sorted((x - y, y) for x, y in N if xe + 24 < x - y < xs - 24), P
def third(rest, RD=5, OC=4, KA=8, sec=10, before=8, NT=1, TB=20, kind='west'):
    it = dict(trail=rest, name='r'); B, meta = probs(it, kind, before); out = []
    for nm, b, lo in B:
        sol, end, P = lap(b, lo, RD, OC, KA, sec, NT, TB, pop=0, tag=f'jv{os.getpid()}{nm}{len(rest)}{random.random()}')
        for st, w in sol: b2, c, P3 = restof(st, w, meta[nm][0]); out.append((nm, b2, len(c), len(w), st, w, meta[nm][0]))
        out += [] if sol else [(nm, end.split()[-1])]
    return out
if __name__ == '__main__':
    n = int(sys.argv[1]); I = [i for i in pickle.load(open('rnd.pkl', 'rb')) if i['w'] <= int(sys.argv[2])]; random.Random(4).shuffle(I); I = I[:n]; SM = dict(SITM='1', SUCCM='30', SETM='1', SETG='200', ITAB='20')
    def f(i):
        out = []
        for nm, sol, end, me, P in joint(I[i], tag=f'v{i}', sec=20, env=SM):
            if not sol: out.append((nm, 'no second lap with a third behind it')); continue
            st, w = sol[0]; b, c, P2 = restof(st, w, me[0]); r = [third(c, before=bf) if c else 'clean' for bf in (8, 24)]; out.append((nm, 'lap 2 wrong readings', b, 'squares', len(c), 'third lap, before 8:', ''.join('+' if len(z) > 2 else '-' for z in r[0]), 'before 24:', ''.join('+' if len(z) > 2 else '-' for z in r[1])))
        return I[i]['trail'], out
    with ThreadPoolExecutor(20) as ex: R = list(ex.map(f, range(len(I))))
    for t, o in R: print(t); [print('     ', z) for z in o]
