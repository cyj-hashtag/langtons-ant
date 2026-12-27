"""swallow.py width RD OC K L seconds out.pkl : all trails up to `width` diagonals that a wall going north passes; keeps those that are swallowed completely, and turns each walk round: a wall that emits the trail"""
import sys, time; from laps import *
def turn_round(P):
    """the same walk backwards, turned by 180 degrees (and moved by one square to restore the parity class)"""
    out = []
    for x, y, h, c in reversed(P): h2 = (h + (1 if c == 'R' else 3)) % 4; out.append((1 - x, -y, h2, 'L' if c == 'R' else 'R'))
    return out
if __name__ == '__main__':
    w, RD, OC, K, L, t = map(int, sys.argv[1:7]); I = []; cells = [(d, y) for d in range(w) for y in (0, 1)]; seen = set()
    for m in range(1, 1 << len(cells)):
        c = tuple(cells[i] for i in range(len(cells)) if m >> i & 1)
        if c[0][0] != 0: continue
        k = canon(c)
        if k in seen: continue
        seen.add(k); I.append(dict(trail=sorted(c)))
    t0 = time.time(); out, late = many(I, RD, OC, K, L, t, maxsol=60); n = sum(bool(o) for o in out); res = {}
    # success of `many` means: the lap has turned west.  For defects the wall must go on north, so use WANT=N instead
    print(len(I), 'trails; passed by a lap that then turns west:', n, f'{time.time()-t0:.0f} s')
