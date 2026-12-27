"""quick3.py : yes/no test with the fast program; test3(items, RD, OC, KA, t, kind) -> signs per item.  As a program: quick3.py in.pkl RD OC KA t [west|north] [compare]"""
import sys, pickle, time, os; from one import *
def test3(items, RD, OC, KA, t, kind='west', jobs=44, NT=1, TB=20):
    J = [(i, k, b, lo) for i, it in enumerate(items) for k, (nm, b, lo) in enumerate(probs(it, kind)[0])]
    def f(j):
        i, k, b, lo = j; sol, end, P = lap(b, lo, RD, OC, KA, t, NT, TB, pop=0, tag=f'{i}_{k}'); return i, '+' if sol else '-' if 'complete' in end and 'lost 0' in end else 'l' if 'complete' in end else '?'
    with ThreadPoolExecutor(jobs // NT) as ex: R = list(ex.map(f, J))
    out = [''] * len(items)
    for i, r in R: out[i] += r
    return out
if __name__ == '__main__':
    I = pickle.load(open(sys.argv[1], 'rb')); RD, OC, KA, t = map(int, sys.argv[2:6]); kind = sys.argv[6] if len(sys.argv) > 6 else 'west'; t0 = time.time(); r = test3(I, RD, OC, KA, t, kind); G = [dict(it, signs=q) for it, q in zip(I, r) if '+' in q]; print(f'{sys.argv[1]} {kind} channel {RD},{OC} KA {KA}: {len(G)} of {len(I)} passable, open {sum(q.count("?") for q in r)}, table full {sum(q.count("l") for q in r)}; {time.time()-t0:.0f} s', ' '.join(str(g['name']) + g['signs'] for g in G[:24]), flush=True); pickle.dump(G, open(f'p3_{sys.argv[1]}', 'wb'))
    if len(sys.argv) > 7: d = [(it['name'], it['signs'], q) for it, q in zip(I, r) if 'signs' in it and it['signs'] != q]; print('   compared with the old program:', len(I), 'strips,', len(d), 'different', d[:8])
