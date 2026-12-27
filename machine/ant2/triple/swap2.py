"""swap2.py RD OC K L seconds LV parts out.pkl gaps : two walls going west, the lower one (pass 1) g rows below the upper one; the lower lap has to climb through"""
import sys, time; from swap import *
def parallel(gaps, name='p'):
    B = {}
    for g in gaps:
        for w1 in walls('t', -g):
            a = walls('t', 0)[0]; d0 = 26; (x, y, h), t = vpath(a, d0 + 44, 11); (x1, y1, h1), t1 = vpath(w1, d0 - g + 44, 11); nm = f'{name}{g}.{w1.ph}'; B[nm] = (f"C {nm} 2 2 2 0 0 \n{x} {y} {h} {t}\n{x1} {y1} {h1} {t1}\n", d0 - 40)
    return B
if __name__ == '__main__':
    RD, OC, K, L, t, LV, parts = map(int, sys.argv[1:8]); a, b = map(int, sys.argv[9].split('-')); B = parallel(range(a, b + 1)); t0 = time.time(); sol, late = solve(B, RD, OC, K, L, t, LV, parts); good = []
    for s in sol:
        P = [settle(path(*z)) for z in s['laps']]; bad, tot = consistent(P, S); s['bad'] = bad
        if bad == 0: s['rows'] = [p[-1][1] for p in P]; good.append(s)
    pickle.dump(good, open(sys.argv[8], 'wb')); print(f'parallel walls, channel {RD},{OC}, gaps {a}-{b}: {len(sol)} solutions, {len(good)} pass the check; late {({k: v for k, v in late.items() if v})} of {parts}; {time.time()-t0:.0f} s', [(g['name'], g['loans'], g['rows']) for g in sorted(good, key=lambda g: g['loans'])[:8]], flush=True)
