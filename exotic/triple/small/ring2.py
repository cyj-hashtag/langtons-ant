"""ring2.py : a double spiral from parts.  Pattern of one pair of laps (from the certificate of 404RubberDuck's spiral): 10 runs of V with corner words between them; three inner corners are replaced, then the walls are shortened."""
import sys, pickle, time; sys.path.insert(0, 'D:/LangtonsAnt/exotic/triple'); sys.path.insert(0, 'D:/LangtonsAnt/tools'); T3 = 'D:/LangtonsAnt/exotic/triple/'
import certify as ce
from lab import V, D
def original():
    sq = [tuple(map(int, l.replace(',', ' ').split()[:2])) for l in open('D:/LangtonsAnt/sources/two-lap-spiral/board.txt') if l.strip()]; T = ce.Ant(sq).run(160000)
    for t0, seg in ce.guess(T):
        if len(seg) == 10: return [(a, k, ''.join('L' if t else 'R' for t in W)) for a, k, W in seg], ce.path(T[:t0], (0, 0, 0))[1]
def build(seg, cycles=14):
    """word of the walk; seg = [(copies, growth, corner word)]"""
    return [''.join(V * (a + k * m) + W for a, k, W in seg) for m in range(cycles)]
def board(words, h0, limit=None):
    """first visits decide the board; None if the walk contradicts itself (turns at a square must alternate)"""
    x = y = 0; h = h0; col = {}; B = []; n = 0; lens = []; new = 0; late = []
    for wd in words:
        new = 0
        for c in wd:
            u = (x, y); L = c == 'L'; o = col.get(u)
            if o is None:
                if L: B.append(u); new += 1
            elif o != L: return None, n
            col[u] = not L; h = (h + (3 if L else 1)) & 3; x += D[h][0]; y += D[h][1]; n += 1
        lens.append(new)
    return (B, lens), (x, y, h)
def prove(B, h0, seg, laps=1):
    b = list(B)
    for _ in range(h0): b = [(-y, x) for x, y in b]                       # turn the picture so that the ant faces north
    s = [(a, k, [1 if c == 'L' else 0 for c in W]) for a, k, W in seg]; two = [(a, 2 * k, W) for a, k, W in s] + [(a + k, 2 * k, W) for a, k, W in s]
    i = next(i for i, z in enumerate(two) if z[1] > 0); lead = sum(32 * z[0] + len(z[2]) for z in two[:i]); rot = two[i:] + [(a + k, k, W) for a, k, W in two[:i]]
    return b, ce.check(b, lead, rot)
if __name__ == '__main__':
    seg, pose = original(); print('original pattern (copies, growth, turns of the corner):', [(a, k, len(W)) for a, k, W in seg], 'heading', pose[2]); pickle.dump((seg, pose[2]), open(T3 + 'small/orig.pkl', 'wb')); W = build(seg, 8); r, e = board(W, pose[2]); print('rebuilt:', (len(r[0]), r[1]) if r else ('contradiction at', e))
    new = pickle.load(open(T3 + 'small/inner.pkl', 'rb'))['good'][0]['word']; s2 = [(a, k, new if len(X) == 1641 else X) for a, k, X in seg]; print(sum(len(X) == 1641 for a, k, X in seg), 'corners replaced')
    # after each new corner the wall is 22 copies longer
    s3 = []; ext = 0
    for a, k, X in s2: s3.append((a + ext, k, X)); ext = 22 if len(X) == len(new) and X == new else 0
    s3[0] = (s3[0][0] + ext, s3[0][1], s3[0][2]); print('new pattern', [(a, k, len(X)) for a, k, X in s3]); r, e = board(build(s3, 10), pose[2]); print('same size as before:', (len(r[0]), 'new black squares per pair of laps', r[1]) if r else ('contradiction at', e)); pickle.dump((s3, pose[2]), open(T3 + 'small/step1.pkl', 'wb'))
