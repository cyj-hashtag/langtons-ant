"""level.py in.pkl out.pkl RD OC seconds LV parts KA [n per right end] : one more lap (a wall going west) behind every trail in in.pkl (all cores share every trail); keeps for every new right end (16 diagonals) a few laps"""
import sys, time; from dwest import *
def rend(c, w=16): r = c[-1][0]; q = r % 2; a = tuple(sorted((d - r, y) for d, y in c if d > r - w)); b = tuple(sorted((d - r, 1 - y) for d, y in c if d > r - w)); return min(a, b)
if __name__ == '__main__':
    RD, OC, t, LV, parts, KA = map(int, sys.argv[3:9]); per = int(sys.argv[9]) if len(sys.argv) > 9 else 3; os.environ['KA'] = str(KA); I = pickle.load(open(sys.argv[1], 'rb')); t0 = time.time(); out, late = dwest(I, RD, OC, 80, 1300, t, LV, parts, maxsol=400); K = {}
    for g in sorted(out, key=lambda g: (len(g['trail']), g['loans'])):
        if not g['trail']: print('NOTHING LEFT', g['name'], g['loans']); continue
        K.setdefault(rend(g['trail']), {}).setdefault(canon(g['trail']), g)
    keep = [g for v in K.values() for g in list(v.values())[:per]]
    for g in keep: g['name'] = str(I[g['item']].get('name')) + '>' + g['name'].split('.')[1] + ':' + str(g['row'])
    pickle.dump(keep, open(sys.argv[2], 'wb')); hit = {g['item'] for g in out}; print(f'{sys.argv[1]} channel {RD},{OC} KA {KA}: {len(hit)} of {len(I)} trails crossed, {len(out)} ways, {len(K)} different right ends, kept {len(keep)}; late parts {sum(late.values())} of {len(late) * parts}; {time.time()-t0:.0f} s', sorted((len(g['trail']), g['loans'], g['row']) for g in keep)[:6], flush=True)
