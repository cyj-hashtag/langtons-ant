from west import *
I = [dict(trail=[(0, 0)]), dict(trail=[(0, 0), (1, 1)]), dict(trail=[(0, 0), (2, 0)]), dict(trail=[(0, 0), (0, 1)])]; os.environ['KA'] = '0'
out, late = wmany(I, 5, 4, 60, 900, 4, maxsol=6)
for it, o in zip(I, out):
    print('trail', it['trail'], 'ways', len(o))
    for g in o[:4]: P = g['path']; print('    ', g['name'], 'loans', g['loans'], 'rest', g['trail'], 'path d from', P[0][0] - P[0][1], 'to', P[-1][0] - P[-1][1], 'medium', sorted(g['medium'].c))
