"""xtrail.py : writes xtrail.pkl, the strip that the straight crossing of laps A and B leaves per cycle (item for west.py / quick.py)"""
from look_b import *
k = 40; bt, (sB, wB) = problem(k, 1); PB = path(sB, wB); PA = path(g['start'], V * a + m + V * 14); N = trail([PA, PB], S); t = sorted((x - y, y) for x, y in N if -40 < x - y < 40); print(len(t), 'squares, diagonals', t[0][0], t[-1][0]); print(t)
pickle.dump([dict(trail=t, name='X150')], open('xtrail.pkl', 'wb')); pickle.dump(dict(A=m, B1=r, B2=Kx, startA=g['start'], a=a), open('straight_cross.pkl', 'wb'))
