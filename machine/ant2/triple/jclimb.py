"""jclimb.py RD OC RD3 OC3 seconds threads TB jobs maxj : crossing with lap 3 inside (right parity, B's corner far away), all climbs of lap B with 0..maxj further slanted pieces; solutions in jclimb.pkl"""
import sys, threading; from jx import *
RD, OC, RD3, OC3, sec, NT, TB, jobs, mj = map(int, sys.argv[1:10]); env = dict(SITM='4', SUCCM='200', SETM='4', SETG='1000', ITAB='22', RDB=os.environ.get('RDB', '9')); c4 = X.Q['c4']; J = [(c + T98 * j, f'climb{i}+{j}') for i, c in enumerate(CL) for j in range(mj + 1)]; seen = set(); J = [z for z in J if not (z[0] in seen or seen.add(z[0]))]; t0 = time.time(); found = []; reach = []; opn = [0]; lk = threading.Lock()
def f(j):
    climb, nm = j
    try: sol, end, P, lo, B = runx(30, c4, RD, OC, RD3, OC3, sec, NT, TB, 3, climb=climb, env=env, tag=nm.replace('+', '_'), left=-8)
    except Exception as e: print('error', nm, repr(e)[:300], flush=True); return
    with lk:
        reach.append((min(P) if P else 99, nm, len(climb))); opn[0] += 'complete' not in end and 'MAXSOL' not in end
        for st, w in sol:
            b, c, PA = restx(st, w, B); r = third(c, RD3, OC3, 10, 10, before=24); ok = [q for q in r if len(q) > 2 and q[1] == 0]; found.append(dict(name=nm, climb=climb, start=st, w=w, B=B, wrong=b, trail=c, third=r)); print('FOUND', nm, 'lap A wrong', b, 'squares', len(c), 'third lap again', len(ok), 'of', len(r), f'{time.time()-t0:.0f} s', flush=True); pickle.dump(found, open('jclimb.pkl', 'wb'))
with ThreadPoolExecutor(jobs) as ex: list(ex.map(f, J))
reach.sort(); print(f'A {RD},{OC} lap 3 {RD3},{OC3}: {len(J)} climbs, found {len(found)}, open {opn[0]}, {time.time()-t0:.0f} s; furthest', reach[:8], 'median', reach[len(reach) // 2][0], flush=True)
