import sys, time; sys.path.insert(0, 'D:/LangtonsAnt/tools'); import certify as c
sq = [tuple(map(int, l.replace(',', ' ').split()[:2])) for l in open('D:/LangtonsAnt/sources/two-lap-spiral/board.txt') if l.strip()]
t = time.time(); turns = c.Ant(sq).run(330000); tried = 0
for t0, seg in c.guess(turns):
    tried += 1; print(f'attempt {tried}: pattern from step {t0}, {len(seg)} straight runs, growth {[k for a, k, W in seg]}', flush=True)
    try: print('PROVED:', c.check(sq, t0, seg), f'{time.time()-t:.1f} s'); break
    except c.Fail as e: print('   not proved:', e, f'{time.time()-t:.1f} s', flush=True)
