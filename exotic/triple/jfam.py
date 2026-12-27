"""jfam.py what RD OC RD3 OC3 seconds threads TB jobs part : scan of the crossing with lap 3 inside.  what = fam (all corners of the family, k = 0..3) or climb (all climbs, corners c4, k = 1..5); prints solutions at once, a summary every 50 runs; solutions in jfam_<what>.pkl"""
import sys; from jx import *
what = sys.argv[1]; RD, OC, RD3, OC3, sec, NT, TB, jobs = map(int, sys.argv[2:10]); env = dict(SITM='4', SUCCM='150', SETM='4', SETG='1000', ITAB='22', RDB='9'); fam = pickle.load(open('fam2.pkl', 'rb')); c4 = X.Q['c4']
if what == 'fam': J = [(k, f['word'], None, f"{f['name']}k{k}") for f in fam for k in range(4)]
else: J = [(k, c4, c, f'climb{i}k{k}') for i, c in enumerate(CL) for k in range(1, 6)]
J = J[int(sys.argv[10]) if len(sys.argv) > 10 else 0:]; t0 = time.time(); done = 0; opn = 0; found = []; reach = Counter(); L = threading.Lock() if 'threading' in globals() else None
def f(j):
    global done, opn
    k, corner, climb, nm = j
    try: sol, end, P, lo, B = runx(k, corner, RD, OC, RD3, OC3, sec, NT, TB, 2, climb=climb, env=env, tag=nm)
    except Exception as e: print('error', nm, repr(e)[:200], flush=True); return
    done += 1; opn += 'complete' not in end and 'MAXSOL' not in end; reach[(min(P) - lo) if P else 99] += 1
    for st, w in sol:
        b, c, PA = restx(st, w, B); r = third(c, RD3, OC3, 10, 10, before=24); ok = [q for q in r if len(q) > 2 and q[1] == 0]; found.append(dict(name=nm, k=k, corner=corner, climb=climb, start=st, w=w, B=B, wrong=b, trail=c, third=r)); print('FOUND', nm, 'lap A wrong', b, 'squares', len(c), 'third lap again', len(ok), 'of', len(r), f'{time.time()-t0:.0f} s', flush=True); pickle.dump(found, open(f'jfam_{what}.pkl', 'wb'))
    if done % 50 == 0: print(f'{done} of {len(J)} runs, open {opn}, found {len(found)}, how far beyond the left end: {sorted(reach.items())[:8]}, {time.time()-t0:.0f} s', flush=True)
with ThreadPoolExecutor(jobs) as ex: list(ex.map(f, J))
print(f'DONE {what}: {done} runs, open {opn}, found {len(found)}, reach {sorted(reach.items())[:10]}, {time.time()-t0:.0f} s', flush=True)
