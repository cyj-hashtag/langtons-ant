"""variants.py paths.pkl index out.txt name [from_y] : every way to leave a settled path at one of its first readings (tag C: the walk goes on by itself from there)"""
import pickle, sys
def tickets(pa, name, y0=-100, medium=None, S=(2, 2), after=None, upto=None):
    i0 = next(i for i, (x, y, h, c) in enumerate(pa) if y >= y0 and h % 2 == 0); x, y, h, _ = pa[i0]; w = ''.join(p[3] for p in pa); seen = set(p[:2] for p in pa[:0]); out = []; T = medium
    head = f"{len(T.c)} " + ' '.join(f'{a} {b}' for a, b in sorted(T.c)) if T else '0 '
    for i in range(i0, len(pa)):
        u = pa[i][:2]
        if u in seen: continue
        seen.add(u)
        if after is not None and not after(pa[i]): continue
        if upto is not None and not upto(pa[i]): break
        out.append(f"C {name}_{i} 1 {S[0]} {S[1]} {T.q if T else 0} {head}\n{x} {y} {h} {w[i0:i] + ('R' if w[i] == 'L' else 'L')}\n")
    return out
if __name__ == '__main__':
    pa = pickle.load(open(sys.argv[1], 'rb'))[int(sys.argv[2])]; t = tickets(pa, sys.argv[4], after=lambda p: p[1] > -52, upto=lambda p: p[0] > -30); open(sys.argv[3], 'w').write(''.join(t)); print(len(t), 'points to leave the path')
