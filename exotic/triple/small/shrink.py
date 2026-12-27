"""shrink.py in.pkl out.pkl : shortens the walls of a double spiral from parts (vertical by p, horizontal by q copies of V) as long as the walk is consistent; counts the black squares of the start"""
import sys, pickle, time; from ring2 import *
def shrunk(seg, p, q, vert, hor):
    s = []
    for i, (a, k, W) in enumerate(seg): s.append((a - (p if i in vert else q if i in hor else 0), k, W))
    return s if min(a for a, k, W in s) >= 0 else None
def count(seg, h0, cycles=45):
    r, e = board(build(seg, cycles), h0)
    if r is None: return None
    return len(r[0]), r[1], r[0]
if __name__ == '__main__':
    seg, h0 = pickle.load(open(sys.argv[1], 'rb')); vert = (2, 4, 7, 9); hor = (0, 3, 5, 8); t0 = time.time()       # 0 top outer, 2 left inner, 3 bottom inner, 4 right inner, 5 top inner, 7 left outer, 8 bottom outer, 9 right outer
    full = count(seg, h0); print('full size:', full[0] if full else None, 'new black squares in the last cycles', full[1][-3:] if full else None, f'{time.time()-t0:.0f} s', flush=True); best = None; ok = {}
    pm = min(seg[i][0] for i in vert); qm = min(seg[i][0] for i in hor); print('largest possible p, q:', pm, qm)
    for p in range(pm, -1, -1):
        for q in range(qm, -1, -4 if best else -1):
            s = shrunk(seg, p, q, vert, hor); r = board(build(s, 6), h0)[0]
            if r is None: continue
            c = count(s, h0)
            if c is None: continue
            ok[p, q] = c[0]
            if best is None or c[0] < best[0]: best = (c[0], p, q, s, c[1]); print('works: p', p, 'q', q, '->', c[0], 'black squares, late ones', c[1][-3:], f'{time.time()-t0:.0f} s', flush=True)
            break
        if time.time() - t0 > 80: break
    if best: pickle.dump((best[3], h0), open(sys.argv[2], 'wb')); print('best', best[:3], [(a, k, len(W)) for a, k, W in best[3]])
