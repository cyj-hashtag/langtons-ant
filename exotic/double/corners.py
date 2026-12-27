# Record events (Theorem 9) at the corners of the double spiral, lap by lap
import sys; sys.path.insert(0, 'D:/LangtonsAnt/exotic/records'); import chain9 as c, collections
sq = [tuple(map(int, l.replace(',', ' ').split()[:2])) for l in open('D:/LangtonsAnt/sources/two-lap-spiral/board.txt') if l.strip()]
pos, tr = c.walk(sq, 420000)
import math
for name, k in (('NE', 0), ('SE', 1), ('SW', 2), ('NW', 3)):
    ev = c.events(pos, tr, k, sq); print(name, len(ev), 'events; the last twelve (step, kind, change j):', [(s, kd, y - ev[len(ev) - 12 + i - 1][2]) for i, (s, kd, y) in enumerate(ev[-12:])])
    cnt = collections.Counter((kd, y - ev[i - 1][2]) for i, (s, kd, y) in enumerate(ev) if i); print('     ', dict(cnt))
