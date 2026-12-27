"""popul.py in.pkl item RD OC KA seconds before parts LV : how many different ways are alive at every diagonal of the strip (all alignments together)"""
import sys, time; from west import *; from collections import Counter
def popul(it, RD, OC, KA, t, before, parts, LV, jobs=44, exe=os.environ.get('EXE', './wavep')):
    d = tempfile.mkdtemp(prefix='po', dir='/dev/shm'); B, meta = wproblems(as_trail(it['trail']), 't', before); J = []
    for nm, b, lo in B: open(f'{d}/{nm}.txt', 'w').write(b); J += [(nm, lo, p) for p in range(parts)]
    left = min(z[0] for z in it['trail'])
    def one(j):
        nm, lo, p = j; q = subprocess.Popen([exe, f'{d}/{nm}.txt', '100', '4', '0', os.environ.get('LMAX', '1500'), str(OC), str(p), str(max(2, parts))], stdout=subprocess.PIPE, text=True, env=dict(os.environ, RD=str(RD), DS=str(lo - 4), DA=str(lo - 2), KA=str(KA), LV=str(LV if parts > 1 else 100000), MAXSOL=os.environ.get('MAXSOL', '100'), STEPS='1', POP='1'))
        try: o = q.communicate(timeout=t)[0]
        except subprocess.TimeoutExpired: q.kill(); return nm, None, 0
        m = re.search(r'^POP(.*)$', o, re.M); return nm, {int(a) - lo: int(b) for a, b in (z.split(':') for z in (m.group(1).split() if m else []))}, o.count('SOL')
    with ThreadPoolExecutor(jobs) as ex: R = list(ex.map(one, J))
    subprocess.run(['rm', '-rf', d]); P = Counter(); late = 0; sol = 0
    for nm, h, s in R:
        sol += s
        if h is None: late += 1
        else: P.update(h)
    return P, late, len(J), sol
if __name__ == '__main__' and len(sys.argv) > 9:
    I = pickle.load(open(sys.argv[1], 'rb')); it = I[int(sys.argv[2])]; RD, OC, KA, t, before, parts, LV = map(int, sys.argv[3:10]); P, late, n, sol = popul(it, RD, OC, KA, t, before, parts, LV); w = max(z[0] for z in it['trail']) - min(z[0] for z in it['trail']); print(it['name'], 'width', w, 'late', late, 'of', n, 'ways to the other side', sol); print('   distance from the left end: ways alive |', ' '.join(f'{d}:{P[d]}' for d in range(w + before, -12, -2)))
