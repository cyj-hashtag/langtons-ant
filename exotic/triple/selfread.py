"""selfread.py : a wall or corner that repeats with shift s per lap reads, at the first visit of a square u, the parity of all visits (of the finished lap) to u+s, u+2s, ...
For each first visit: are those visits already over ('self-reading'), or do they still lie in the future?"""
from collections import defaultdict
D = ((0, 1), (1, 0), (0, -1), (-1, 0)); V = "RRRLRLLLLRRRRLRLLLLRLRRRRLLLLRLR"
Z = "RLRRRRLLLLRLRLRRLRRRRLLLLRLRRRRLRRRRLLLLRLRRRRLRLLRRLRLLRRLLLLRRLLRLRRRRLRLLRRLLRRLRLLRRRRLLRLRRLL"
def path(w, h, x=0, y=0):
    P = []
    for c in w: P.append((x, y)); h = (h + (1 if c == 'R' else 3)) % 4; x += D[h][0]; y += D[h][1]
    return P, (x, y, h)
def test(word, n, s, lo, hi):
    out = {}
    for h in range(4):
        P, end = path(word * n, h); 
        if (end[2] - h) % 4: continue
        t = defaultdict(list)
        for i, u in enumerate(P): t[u].append(i)
        good = bad = future = 0
        for i in range(lo * len(word), hi * len(word)):
            u = P[i]
            if t[u][0] != i: continue
            later = earlier = 0
            for j in range(1, 60):
                for k in t.get((u[0] + j * s[0], u[1] + j * s[1]), ()): later += k > i; earlier += k < i
            c = (earlier + later) % 2; need = word[i % len(word)] == 'L'
            if c != need: bad += 1
            else: good += 1; future += later % 2
        out[h] = dict(step=(end[0] / n, end[1] / n), first_visits_ok=good, wrong=bad, of_these_need_the_future=future)
    return out
if __name__ == '__main__':
    for name, w, n in (('V', V, 60), ('Z', Z, 40)):
        for s in ((2, 2), (-2, 2), (2, -2), (-2, -2)):
            for h, r in test(w, n, s, n // 3, 2 * n // 3).items():
                if r['wrong'] == 0: print(name, 'heading', h, 'shift', s, r)
