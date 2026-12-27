"""jt.py : wrapper of the joint search.  joint(it, kind2, RD, OC, KA, RD3, OC3, sec, NT, ...) -> list of (alignment name, solutions (start, word), end line)"""
import sys, pickle, time, os, subprocess, re; from one import *; from laps import canon
from channel import *
def arrivals(D, kind='west'):
    """arriving walls of lap 3 in all alignments, long enough before diagonal D; kind west, north or both"""
    out = []
    for tx, ty in ((0, 0), (2, 0), (1, 1), (3, 1)):
        if kind in ('west', 'both'): (x, y, h), t = vpath(WW, D + 34, 11); out.append((x + tx, y + ty, h, t))
        if kind in ('north', 'both'): y = -61 + ty; x = D + 36 + y + tx - ty; x += (x + y + 1) % 2; out.append((x, y, 1, V * 20))
    return out
def text(b, lo, hi, RD, before, kind3='west'):
    D = hi + before + RD + 10; A = arrivals(D, kind3); return b + f'A {len(A)}\n' + ''.join(f'{x} {y} {h} {w} {D}\n' for x, y, h, w in A)
def joint(it, kind2='west', RD=5, OC=4, KA=8, RD3=5, OC3=4, sec=30, NT=1, TB=20, maxsol=1, before=8, kind3='west', tag='', pick=None, env={}, exe='./joint'):
    B, meta = probs(it, kind2, before); J = [(nm, b, lo) for nm, b, lo in B]; J = J if pick is None else [J[k] for k in pick if k < len(J)]; out = []
    for nm, b, lo in J:
        hi = max(z[0] - z[1] for z in meta[nm][0].c) if hasattr(meta[nm][0], 'c') else lo; f = f'/dev/shm/jo_{os.getpid()}_{tag}_{nm}.txt'; open(f, 'w').write(text(b, lo, hi, RD, before, kind3)); e = dict(os.environ, RD=str(RD), OC=str(OC), KA=str(KA), RD3=str(RD3), OC3=str(OC3), DS=str(lo - 4), DA=str(lo - 2), MAXSOL=str(maxsol), TB=str(TB), SEC=str(sec), **env)
        o = subprocess.run([exe, f, str(NT)], capture_output=True, text=True, env=e); os.remove(f); sol = [((int(y[1]), int(y[2]), int(y[3])), y[4]) for y in (z.split() for z in o.stdout.split('\n') if z.startswith('    W0'))]; m = re.search(r'^END (.*)$', o.stdout, re.M); p = re.search(r'^POP(.*)$', o.stdout, re.M); out.append((nm, sol, m.group(1) if m else 'FAILED ' + o.stdout[-200:] + o.stderr[-200:], meta[nm], {int(a) - lo: int(c) for a, c in (z.split(':') for z in p.group(1).split())} if p else {}))
    return out
