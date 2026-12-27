"""exits.py in.pkl item RD OC KA seconds EXT maxsol out.pkl : all different ways to step out of a strip (equal situations merged, but different squares near the left end kept apart)"""
import sys, pickle, time; from next import *
def exits(it, RD, OC, KA, t, EXT, maxsol, jobs=44, before=8, cap=30000000):
    d = tempfile.mkdtemp(prefix='ex', dir='/dev/shm'); B, meta = wproblems(as_trail(it['trail']), 't', before)
    for nm, b, lo in B: open(f'{d}/{nm}.txt', 'w').write(b)
    def one(j):
        nm, b, lo = j; q = subprocess.Popen(['./dp', f'{d}/{nm}.txt', '100', '4', '0', '6000', str(OC), '0', '2'], stdout=subprocess.PIPE, text=True, env=dict(os.environ, RD=str(RD), DS=str(lo - 4), DA=str(lo - 2), KA=str(KA), LV='100000', MAXSOL=str(maxsol), MEMO='1', EXT=str(EXT), CAP=str(cap)))
        try: o = q.communicate(timeout=t)[0]; l = 0
        except subprocess.TimeoutExpired: q.kill(); o = q.communicate()[0]; l = 1
        r = {}; ln = None
        for z in o.split('\n'):
            if z.startswith('  SOL'): ln = int(re.search(r'loans (\d+)', z).group(1))
            elif z.startswith('    W'):
                y = z.split()
                if len(y) == 5: r.setdefault(y[4], (ln, (int(y[1]), int(y[2]), int(y[3]))))
        return nm, r, l
    with ThreadPoolExecutor(jobs) as ex: R = list(ex.map(one, B))
    subprocess.run(['rm', '-rf', d]); out = {}; bad = 0; n = 0
    for nm, r, l in R:
        Ts, lo, rr = meta[nm]
        for w, (ln, st) in r.items():
            n += 1; P = settle(path(st, w)); b, tot = consistent([P], S, Ts)
            if b: bad += 1; continue
            N = trail([P], S, Ts); xe = P[-1][0] - P[-1][1]; xs = P[0][0] - P[0][1]; c = sorted((x - y, y) for x, y in N if xe + 24 < x - y < xs - 24); k = canon(c) if c else ()
            if k not in out: out[k] = dict(trail=c, name=f"{it['name']}>{len(out)}", w=w, start=st, medium=Ts, loans=ln, row=P[-1][1] - P[0][1], chain=it.get('chain', []) + [dict(trail=it['trail'], name=it['name'])])
    return list(out.values()), n, sum(l for _, _, l in R), bad
if __name__ == '__main__':
    I = pickle.load(open(sys.argv[1], 'rb')); it = I[int(sys.argv[2])]; RD, OC, KA, t, EXT, ms = map(int, sys.argv[3:9]); t0 = time.time(); R, n, late, bad = exits(it, RD, OC, KA, t, EXT, ms); pickle.dump(R, open(sys.argv[9], 'wb')); from lefts import left
    print(f"{it['name']} channel {RD},{OC} EXT {EXT}: {n} ways, {bad} wrong, late {late} of 4, {len(R)} rests, squares {sorted(Counter(len(r['trail']) for r in R).items())[:6]}, left ends of width 14: {len(Counter(left(r['trail'], 14) for r in R))}; {time.time()-t0:.0f} s", flush=True)
