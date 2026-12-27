# The corners of the double spiral as patches: which walls (row/column, phase) go in and out, how far the inner lap lies inside, and what trail each corner leaves.
import sys; sys.path.insert(0, 'D:/LangtonsAnt/tools'); import certify as c
sq = [tuple(map(int, l.replace(',', ' ').split()[:2])) for l in open('D:/LangtonsAnt/sources/two-lap-spiral/board.txt') if l.strip()]
N = 330000; tr = c.Ant(sq).run(N); pos = c.path(tr, (0, 0, 0))[0]; runs = [(s, n) for s, n in c.wall_runs(tr) if n >= 2 and s > 250000]
prev = None
for s, n in runs[:24]:
    a, b = pos[s], pos[s + 32]; d = {(4, 0): 'east (bottom)', (-4, 0): 'west (top)', (0, 4): 'north (right)', (0, -4): 'south (left)'}[(b[0] - a[0], b[1] - a[1])]; e = pos[s + 32 * n]
    if prev: print(f'      corner part: {s - prev[0]} turns, moves by {(a[0] - prev[1][0], a[1] - prev[1][1])}')
    print(f'step {s}: {n:3d} V {d:14s} from {a} to {e}'); prev = (s + 32 * n, e)
