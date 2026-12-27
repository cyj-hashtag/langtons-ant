"""twoknown.py : the known crossing (A 150 turns, B climb + 227 turns) replayed through the two-lap program, in both orders in the file"""
from perp2 import *; import xvar as XV
PA, PB, _ = XV.laps(XV.C[1], 0, 14, 14, 44, 5); a, b = PA[0], PB[0]; wa, wb = ''.join(z[3] for z in PA), ''.join(z[3] for z in PB); LA, LB = f"{a[0]} {a[1]} {a[2]} {wa}", f"{b[0]} {b[1]} {b[2]} {wb}"
for nm, txt, o in (('A first (right)', f"P k 0 \n{LA}\n{LB}\n", ('W', 'N', '0')), ('B first (wrong order)', f"P k 0 \n{LB}\n{LA}\n", ('N', 'W', '1'))):
    sol, end, P = run2(txt, 5, 11, 7, 7, 10, 8, 24, 2, o[0], o[1], -14, 1000, 'kn', env=dict(UP0=o[2], DC='4', LAG='8')); print(nm, len(sol), 'solutions', [check(s) for s in sol], end[:200])
for cut in (0, 30, 60, 90, 120, 140):
    txt = f"P k 0 \n{a[0]} {a[1]} {a[2]} {wa[:len(wa) - 32 * 5 - cut]}\n{LB}\n"; sol, end, P = run2(txt, 5, 11, 7, 7, 10, 8, 24, 2, 'W', 'N', -14, 1000, 'kn', env=dict(UPF='1', LAG='8')); print('last', cut, 'turns of A free:', len(sol), [check(s) for s in sol], end[:120])

for cut in (30, 60, 80, 100):
    kb = len(wb) - 32 * 14 - cut; txt = f"P k 0 \n{a[0]} {a[1]} {a[2]} {wa[:len(wa) - 32 * 5 - 150]}\n{b[0]} {b[1]} {b[2]} {wb[:kb]}\n"; sol, end, P = run2(txt, 10, 16, 5, 15, 14, 8, 25, 2, 'W', 'N', -14, 1000, 'kn', env=dict(UPF='1', LAG='8')); print('last', cut, 'turns of B and all 150 of A free:', len(sol), [check(s) for s in sol], end[:140])
