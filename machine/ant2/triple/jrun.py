"""jrun.py in.pkl first last kind2 RD OC RD3 OC3 seconds threads TB jobs [maxsol] : joint search on a list of strips; prints the end lines and saves verified solutions in jr_<...>.pkl"""
import sys; from jver import *
def work(it, i, kind2, RD, OC, RD3, OC3, sec, NT, TB, maxsol, env={}):
    good = []; info = []
    for nm, sol, end, me, P in joint(it, kind2, RD, OC, 10, RD3, OC3, sec, NT, TB, maxsol, tag=f'{i}{kind2}{RD}{OC}{RD3}{OC3}', env=env):
        info.append((nm, len(sol), end.split('time')[1] if 'time' in end else end))
        for st, w in sol: b, c, P2 = restof(st, w, me[0]); good.append(dict(src=it['name'], item=i, name=f"{it['name']}|{nm}", start=st, w=w, medium=me[0], wrong=b, trail=c, kind2=kind2))
    return good, info
if __name__ == '__main__':
    f, a, z, kind2 = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]; RD, OC, RD3, OC3, sec, NT, TB, jobs = map(int, sys.argv[5:13]); ms = int(sys.argv[13]) if len(sys.argv) > 13 else 1; I = pickle.load(open(f, 'rb')); t0 = time.time(); z = min(z, len(I)); env = dict(SITM=os.environ.get('SITM', '4'), SUCCM=os.environ.get('SUCCM', '150'), SETM=os.environ.get('SETM', '4'), SETG=os.environ.get('SETG', '1500'), ITAB=os.environ.get('ITAB', '23'))
    with ThreadPoolExecutor(jobs) as ex: R = list(ex.map(lambda i: work(I[i], i, kind2, RD, OC, RD3, OC3, sec, NT, TB, ms, env), range(a, z)))
    good = [g for r in R for g in r[0]]; print(f'{f} [{a}:{z}] lap 2 {kind2} {RD},{OC}, lap 3 west {RD3},{OC3}: {len({g["item"] for g in good})} strips with a pair of laps, {len(good)} solutions, open {sum("complete" not in q[2] and "MAXSOL" not in q[2] for r in R for q in r[1])}; {time.time()-t0:.0f} s', flush=True)
    if z - a <= 3:
        for r in R: [print('   ', q) for q in r[1]]
    if good:
        for g in good[:400]: g['third'] = third(g['trail'], RD3, OC3, 10, 10, before=24)
        ok = [g for g in good if any(len(q) > 2 and q[1] == 0 for q in g.get('third', []))]; print('   verified: lap 2 without wrong reading', sum(g['wrong'] == 0 for g in good), 'third lap found again', len(ok), 'of', len(good[:400]), '|', [(g['name'], len(g['trail'])) for g in ok[:8]], flush=True); pickle.dump(good, open(f'jr_{os.path.basename(f)[:-4]}_{a}_{kind2}{RD}{OC}_{RD3}{OC3}.pkl', 'wb'))
