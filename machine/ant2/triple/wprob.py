"""wprob.py : problem files for wave.cpp"""
import pickle, sys
from lab import Wall, walls, D, V
from patch import Trail
def vpath(w, at, copies):
    """walk along the ideal top wall w (going west), starting near x=at: start square, heading and the turns of `copies` copies of V"""
    (x, y, h), blk = w.snapshot(at); b = {}; s = (x, y, h); t = []
    for _ in range(32 * copies): k = b.get((x, y), blk(x, y)); b[(x, y)] = not k; h = (h + (3 if k else 1)) % 4; x += D[h][0]; y += D[h][1]; t.append('L' if k else 'R')
    return s, ''.join(t)
def block(name, n, S, T, ws, at=90, copies=12):
    """ws: one pair (wall, m) per pass"""
    out = [f"P {name} {n} {S[0]} {S[1]} {T.q if T else 0} {len(T.c) if T else 0} " + ' '.join(f'{x} {y}' for x, y in (sorted(T.c) if T else []))]
    for w, m in ws: (x, y, h), t = vpath(w, at, copies); out.append(f'{x + 2 * m} {y + 2 * m} {h} {t}')          # the wall w after m earlier passes: the same walk moved by (2,2) m times
    return '\n'.join(out) + '\n'
def north(w, at, copies):
    """walk along the ideal right wall w (going north) from y near `at`: start and turns, first visits marked"""
    (x, y, h), blk = w.snapshot(at); b = {}; s = (x, y, h); t = []; first = []
    for _ in range(32 * copies): first.append((x, y) not in b); k = b.get((x, y), blk(x, y)); b[(x, y)] = not k; h = (h + (3 if k else 1)) % 4; x += D[h][0]; y += D[h][1]; t.append('L' if k else 'R')
    return s, ''.join(t), first
def corners(name, S, T, w, at=-60, copies=12):
    """one pass that comes up the right wall w and leaves it at any of the first visits of one copy of V (tag C: already disturbed)"""
    (x, y, h), t, first = north(w, at, copies + 2); out = []
    for i in range(32 * copies, 32 * (copies + 1)):
        if first[i]: out.append(f"C {name}_{i % 32} 1 {S[0]} {S[1]} {T.q if T else 0} {len(T.c) if T else 0} " + ' '.join(f'{a} {b}' for a, b in (sorted(T.c) if T else [])) + f"\n{x} {y} {h} {t[:i] + ('R' if t[i] == 'L' else 'L')}\n")
    return out
def shifted(w, m):
    """the wall after m passes"""
    for _ in range(m): w = w.moved()
    return w
if __name__ == '__main__':
    f = open('w0.txt', 'w'); w = walls('t', 0)[0]
    f.write(block('white1', 1, (2, 2), None, [(w, 0)])); f.write(block('white2', 2, (4, 4), None, [(w, 0), (w, 1)])); f.close()
    c = corners('white', (2, 2), None, walls('r', 0)[0]); open('c0.txt', 'w').write(''.join(c)); print(len(c), 'ways to leave the wall')
    T = pickle.load(open('corner.pkl', 'rb'))[0]['trail']; print('trail', len(T.c), T.q, T.span()); f = open('w1.txt', 'w')
    for ty in range(T.q):
        for tx in range(-T.mid(), -T.mid() + 4):
            if (tx + ty) % 2 == 0: f.write(block(f't14_{tx}_{ty}', 2, (4, 4), T.shift(tx, ty), [(w, 0), (w, 1)]))
    f.close()
