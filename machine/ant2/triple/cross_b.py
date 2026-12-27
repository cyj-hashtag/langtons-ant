"""cross_b.py RD OC K L seconds LV parts out.pkl [cut] : lap A (straight through, 150 turns) is fixed; lap B comes with its climb and looks for every way through A's wall to a straight wall going north.  cut = how many turns of the known crossing word are kept (negative: the climb is cut)"""
import sys, pickle, time; from west import *; from sols import path, consistent; import xvar as X
import re, tempfile, subprocess, os
from concurrent.futures import ThreadPoolExecutor
def problem(cut=0, climb=None, nB=14, nA=34, tail=16):
    c = climb or X.Q['B1']; PA, PB, _ = X.laps(c, 0, nB, 30, nA, tail); wa = ''.join(z[3] for z in PA); wb = ''.join(z[3] for z in PB)[:32 * nB + len(c) + cut]; a, b = PA[0], PB[0]
    # frame of wave: the free lap goes WEST or NORTH; order of the passes is A, B, so the free one is the last: tag G = first pass fixed
    return f"G B 2 2 2 0 0 \n{a[0]} {a[1]} {a[2]} {wa}\n{b[0]} {b[1]} {b[2]} {wb}\n", PA, PB
def solveB(b, RD, OC, K, L, t, LV, parts, DS, jobs=44, maxsol=500):
    d = tempfile.mkdtemp(prefix='cb', dir='/dev/shm'); open(f'{d}/a.txt', 'w').write(b)
    def one(p):
        q = subprocess.Popen(['./waveg', f'{d}/a.txt', str(K), '4', '0', str(L), str(OC), str(p), str(max(2, parts))], stdout=subprocess.PIPE, text=True, env=dict(os.environ, RD=str(RD), DS=str(DS), LV=str(LV if parts > 1 else 100000), MAXSOL=str(maxsol), WANT='N'))
        try: return q.communicate(timeout=t)[0], 0
        except subprocess.TimeoutExpired: q.kill(); return q.communicate()[0], 1
    with ThreadPoolExecutor(jobs) as ex: R = list(ex.map(one, range(parts)))
    subprocess.run(['rm', '-rf', d]); sol = {}
    for o, l in R:
        ln = None
        for z in o.split('\n'):
            if z.startswith('  SOL'): ln = int(re.search(r'loans (\d+)', z).group(1))
            elif z.startswith('    W1'): y = z.split(); sol.setdefault(y[4], (ln, (int(y[1]), int(y[2]), int(y[3]))))
            elif 'does not fit' in z: print(z)
    return sol, sum(l for o, l in R)
if __name__ == '__main__':
    RD, OC, K, L, t, LV, parts = map(int, sys.argv[1:8]); cut = int(sys.argv[9]) if len(sys.argv) > 9 else 0; b, PA, PB = problem(cut); dc = X.pK[0] - X.pK[1]; t0 = time.time(); sol, late = solveB(b, RD, OC, K, L, t, LV, parts, dc - 30); out = []
    for w, (ln, st) in sol.items():
        P = path(st, w); e = w[-32:]; P = path(st, w + e * 12); bad = consistent([PA, P], S)[0]; out.append(dict(w=w, start=st, loans=ln, bad=bad, x=P[-1][0], n=len(w)))
    out.sort(key=lambda g: (g['bad'], len(g['w']))); pickle.dump(out, open(sys.argv[8], 'wb')); print(f'lap B through the wall of A, channel {RD},{OC}, cut {cut}: {len(out)} ways; late {late} of {parts}; {time.time()-t0:.0f} s', [(g['bad'], g['loans'], g['n'], g['x']) for g in out[:10]], flush=True)
