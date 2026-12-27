"""cross_a.py RD OC K L seconds LV parts out.pkl [k] [free] : lap B (climbs, crosses, goes k copies north, corner c4) is fixed; lap A comes on its straight wall and looks for every way through B's wall to a straight wall behind it"""
import sys, pickle, time, random; from west import *
Q = pickle.load(open('cross_kit.pkl', 'rb')); pX, pW, r, Kx, c4 = (Q[k] for k in ('pX', 'pW', 'r', 'K', 'c4')); SH = 111; pX = (pX[0], pX[1] - SH, pX[2]); pW = (pW[0], pW[1] - SH, pW[2])          # the window of wave.cpp has rows -130..109
def back(p, n): a = path((0, 0, p[2]), V * n + 'R')[-1]; return (p[0] - a[0], p[1] - a[1], p[2])
def problem(k=16, free=3, n=14, corner=c4, name='A', tail=14):
    nA = n + 18; sA = back(pX, nA); wA = V * (nA - free); sB = back(pW, n); wB = V * n + r + Kx + V * k + corner + V * tail; return f"F {name} 2 2 2 0 0 \n{sA[0]} {sA[1]} {sA[2]} {wA}\n{sB[0]} {sB[1]} {sB[2]} {wB}\n", (sB, wB)
def solveA(b, RD, OC, K, L, t, LV, parts, DS, jobs=44, maxsol=500, env={}):
    d = tempfile.mkdtemp(prefix='ca', dir='/dev/shm'); open(f'{d}/a.txt', 'w').write(b)
    def one(p):
        q = subprocess.Popen(['./wavef', f'{d}/a.txt', str(K), '4', '0', str(L), str(OC), str(p), str(max(2, parts))], stdout=subprocess.PIPE, text=True, env=dict(os.environ, RD=str(RD), DS=str(DS), LV=str(LV if parts > 1 else 100000), MAXSOL=str(maxsol), **env))
        try: return q.communicate(timeout=t)[0], 0
        except subprocess.TimeoutExpired: q.kill(); return q.communicate()[0], 1
    with ThreadPoolExecutor(jobs) as ex: R = list(ex.map(one, range(parts)))
    subprocess.run(['rm', '-rf', d]); sol = {}
    for o, l in R:
        ln = None
        for z in o.split('\n'):
            if z.startswith('  SOL'): ln = int(re.search(r'loans (\d+)', z).group(1))
            elif z.startswith('    W0'): y = z.split(); sol.setdefault(y[4], (ln, (int(y[1]), int(y[2]), int(y[3]))))
    return sol, sum(l for o, l in R)
if __name__ == '__main__':
    RD, OC, K, L, t, LV, parts = map(int, sys.argv[1:8]); k = int(sys.argv[9]) if len(sys.argv) > 9 else 16; free = int(sys.argv[10]) if len(sys.argv) > 10 else 3; b, (sB, wB) = problem(k, free); dc = pX[0] - pX[1]; t0 = time.time(); sol, late = solveA(b, RD, OC, K, L, t, LV, parts, dc - 26); PB = path(sB, wB); out = []
    for w, (ln, st) in sol.items():
        PA = settle(path(st, w)); bad = consistent([PA, PB], S)[0]; out.append(dict(w=w, start=st, loans=ln, bad=bad, row=PA[-1][1] - pX[1], k=k))
    out.sort(key=lambda g: (g['bad'], len(g['w']))); pickle.dump(out, open(sys.argv[8], 'wb')); print(f'lap A through the wall of B, channel {RD},{OC}, k {k}: {len(out)} ways; late {late} of {parts}; {time.time()-t0:.0f} s', [(g['bad'], g['loans'], len(g['w']), g['row']) for g in out[:8]], flush=True)
