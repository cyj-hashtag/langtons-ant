"""The curtain of Langton's ant: a black line swept back and forth, with one end that works for ever. No libraries needed.

Rule: on white turn right, on black turn left; flip the square; step forward. x grows to the east, y to the north.

python curtain_demo.py        checks the perfect end exactly, then shows a curtain in a real walk from 8 black squares
"""
D = [(0, 1), (1, 0), (0, -1), (-1, 0)]


def step(b, x, y, h):
    if (x, y) in b: b.discard((x, y)); h = (h + 3) % 4
    else: b.add((x, y)); h = (h + 1) % 4
    return x + D[h][0], y + D[h][1], h


def tip(row, far):
    """left end of the line at the start of a cycle: line in `row` from x = 0, two squares below its tip, ant on (1,row-1) facing south"""
    return {(x, row) for x in range(far)} | {(0, row - 1), (1, row - 1)}



def check_perfect_end(far=60, cycles=5):
    b = tip(0, far + 40); x, y, h = 1, -1, 2; row = 0; chain = set()
    for c in range(cycles):
        # run 1: east below the line, until the ant is far away; the line behind it is 3 rows lower
        while x < far: x, y, h = step(b, x, y, h)
        # an ideal right end: the whole right part of the line is now 3 rows lower and the ant comes back below it. Same parity of x+y+heading, as for every ant.
        def send_back(r):
            for q in [q for q in b if q[0] >= far - 8]: b.discard(q)
            b.update((i, r) for i in range(far - 8, far + 40)); p = parity
            for hh in (0, 2, 3, 1):
                for xx in (far, far + 1):
                    if (xx + r - 1 + hh) % 2 == p:
                        t = set(b); s = (xx, r - 1, hh)
                        for _ in range(40): s = step(t, *s)
                        if s[0] < far - 8: return xx, r - 1, hh
        parity = (1 - 1 + 2) % 2
        x, y, h = send_back(row - 3)
        while x >= far - 12: x, y, h = step(b, x, y, h)
        while x < far: x, y, h = step(b, x, y, h)          # run 2 west, the tip, run 3 east above the line
        x, y, h = send_back(row - 3)
        row -= 4; chain |= {(0, row + 3), (0, row + 4), (1, row + 1), (1, row + 2)}
        want = {(i, row) for i in range(12)} | {(0, row - 1), (1, row - 1)} | chain
        for _ in range(4000):                              # run 4 west, until ant and picture are as at the start, 4 rows lower
            x, y, h = step(b, x, y, h)
            if (x, y, h) == (1, row - 1, 2) and {q for q in b if q[0] < 12} == want: break
        else: raise AssertionError('the left end is not repeated')
    return cycles


def check_fed_curtain(xl, dots=14):
    """A complete curtain: tip at x = xl (odd, -9 or less), line up to x = -5, gap at -4, black at -3, and one black square every 4 rows below the gap.
    Exact check: at the start of two consecutive cycles everything in the rows the ant can still read is the same picture, 4 rows lower.
    So on ground with an endless column of such squares the walk repeats for ever, with a drift of 4 rows per cycle."""
    b = {(x, 0) for x in range(xl, -4)} | {(-3, 0), (xl, -1), (xl + 1, -1)} | {(-4, -1 - 4 * k) for k in range(dots)}
    x, y, h = xl + 1, -1, 2; starts = []; top = -99; n = 0
    for c in range(8):
        starts.append((n, set(b))); m = 0
        while True:
            top = max(top, y + 4 * c); x, y, h = step(b, x, y, h); n += 1; m += 1
            if m > 60 and (x, y, h) == (xl + 1, -1 - 4 * (c + 1), 2): break
    def seen(k): return {(px, py + 4 * k) for px, py in starts[k][1] if py + 4 * k <= top}
    low = -4 * (dots - 8)
    p5 = {q for q in seen(5) if q[1] >= low}; p6 = {q for q in seen(6) if q[1] >= low}
    assert p5 == p6, 'not periodic'
    return starts[6][0] - starts[5][0]


if __name__ == '__main__':
    n = check_perfect_end(); print('perfect end: %d cycles, every time exactly the same picture 4 rows lower, with a chain of 4 squares left behind' % n)
    print('with one black square every 4 rows, steps per cycle:', ', '.join('tip at %d: %d' % (q, check_fed_curtain(q)) for q in (-9, -11, -13, -15, -25, -41)))
    b = {(3, 2), (4, 3), (4, 6), (-8, -4), (23, -4), (30, -8), (28, -17), (-26, -26)}; x = y = h = 0
    for t in range(1, 6901):
        x, y, h = step(b, x, y, h)
        if t in (4800, 5800, 6516, 6890):
            print('\nstep', t)
            for r in range(-8, -25, -1): print(''.join('A' if (c, r) == (x, y) else '#' if (c, r) in b else '.' for c in range(-14, 38)))
