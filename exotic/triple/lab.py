"""lab.py : patches of spirals.  Orientation everywhere: upper right corner of the spiral, the ant comes up the right side (north) and leaves along the top (west); outside is up and right.
Everything moves by (2,2) per cycle, so in the moving frame walls and trails stand still.  A patch is a list of passes per cycle; each pass comes in along an ideal wall and has to leave along an ideal wall.
Walls are the 32 turns V (4 squares per copy, 2 rows further out per pass).  'class 0' = squares with x+y even are entered vertically (the parity every ant keeps for ever)."""
import numpy as np
D = ((0, 1), (1, 0), (0, -1), (-1, 0)); PAT = ("XX..", "XXXX", "XX.."); V = "RRRLRLLLLRRRRLRLLLLRLRRRRLLLLRLR"

def top0(x, y): return 0 <= -y < 3 and PAT[-y][x % 4] == 'X'

def _steady():
    """walk west along the ideal wall top0; returns poses and local pictures in steady motion"""
    for y in range(-3, 6):
        for x0 in range(4):
            for h in range(4):
                b = {(x, yy) for x in range(-300, 60) for yy in range(-2, 1) if top0(x, yy)}; p = (x0, y); hh = h; tr = []; rec = []
                for n in range(1400):
                    rec.append((p, hh, None)); k = p in b; tr.append('L' if k else 'R'); hh = (hh + (3 if k else 1)) % 4; b ^= {p}; p = (p[0] + D[hh][0], p[1] + D[hh][1])
                    if n % 16 == 0 and (abs(p[1]) > 12 or p[0] > 20): break
                else:
                    if (V * 40).find(''.join(tr[600:1200])) >= 0 and p[0] < -100: return x0, y, h
    raise SystemExit('no steady walk')
_S = _steady()
def _snap():
    x0, y, h = _S; b = {(x, yy) for x in range(-300, 60) for yy in range(-2, 1) if top0(x, yy)}; p = (x0, y); out = {}; n = 0
    while p[0] > -120:
        n += 1; k = p in b; h = (h + (3 if k else 1)) % 4; b ^= {p}; p = (p[0] + D[h][0], p[1] + D[h][1])
        if p[0] < -60:
            vert = h % 2 == 0
            if (vert, 0) not in out: out[(vert, 0)] = (p, h, frozenset(z for z in b if abs(z[0] - p[0]) <= 12))
        if len(out) == 2: break
    # phase of the moved wall
    while p[0] > -200: k = p in b; h = (h + (3 if k else 1)) % 4; b ^= {p}; p = (p[0] + D[h][0], p[1] + D[h][1])
    for q in range(4):
        if all(((x, yy + 2) in b) == top0(x + q, yy) for x in range(-150, -20) for yy in range(-6, 5)): return out[(True, 0)], out[(False, 0)], q
    raise SystemExit('moved wall not ideal')
SNAPV, SNAPH, DPHI = _snap()          # just entered vertically / horizontally, and phase change of the wall
assert DPHI == 2

class Wall:
    """kind 't': top wall, outermost row off, ant going west; kind 'r': right wall, outermost column off, ant going north. ph = phase 0..3. After a pass: off+2, ph+2"""
    def __init__(s, kind, off, ph): s.kind, s.off, s.ph = kind, off, ph % 4
    def black(s, x, y): return top0(x + s.ph, y - s.off) if s.kind == 't' else top0(-y + s.ph, x - s.off)
    def moved(s): return Wall(s.kind, s.off + 2, s.ph + 2)
    def snapshot(s, at):
        """state in the middle of a pass, the ant near coordinate `at` along the wall and just entered vertically: (pose, function black)"""
        (px, py), h, pic = SNAPV if s.kind == 't' else SNAPH; along = at if s.kind == 't' else -at            # position in the frame of top0: x (going west); for right walls x = -y
        t = -s.ph + 4 * round((along - px + s.ph) / 4); a = px + t; pic = {(x + t, y + s.off) for x, y in pic}; new = s.moved()
        def blk(x, y):
            u, v = (x, y) if s.kind == 't' else (-y, x)
            if abs(u - a) <= 10: return (u, v) in pic
            return new.black(x, y) if u > a else s.black(x, y)
        if s.kind == 't': return (a, py + s.off, h), blk
        u, v = a, py + s.off; return (v, -u, (h + 1) % 4), blk                                               # clockwise quarter turn (x,y) -> (y,-x)
    def cls(s): (x, y, h), _ = s.snapshot(20); assert h % 2 == 0; return (x + y) % 2

def walls(kind, off): return [Wall(kind, off, p) for p in range(4) if Wall(kind, off, p).cls() == 0]

if __name__ == '__main__':
    print('steady start', _S, 'phase change', DPHI, 'snapshots', SNAPV[:2], SNAPH[:2])
    for k in 'tr': print(k, [(o, w.ph) for o in range(2) for w in walls(k, o)])
