"""picture.py : the small double spiral after 60,000 steps, last lap orange, the lap before blue; the old one at the same scale beside it"""
import math; from PIL import Image, ImageDraw, ImageFont
D = ((0, 1), (1, 0), (0, -1), (-1, 0))
def run(path, N):
    b = {tuple(map(int, l.replace(',', ' ').split()[:2])) for l in open(path) if l.strip()}; n0 = len(b); x = y = h = 0; pos = []
    for _ in range(N): pos.append((x, y)); k = (x, y) in b; b ^= {(x, y)}; h = (h + (3 if k else 1)) % 4; x += D[h][0]; y += D[h][1]
    w = pos[-min(N, 26000):]; cx = (min(p[0] for p in w) + max(p[0] for p in w)) / 2; cy = (min(p[1] for p in w) + max(p[1] for p in w)) / 2; tot = 0; a0 = None; lap = {}
    for p in reversed(pos):
        a = math.atan2(p[1] - cy, p[0] - cx)
        if a0 is not None: tot += (a - a0 + math.pi) % (2 * math.pi) - math.pi
        a0 = a
        if abs(tot) >= 4 * math.pi: break
        lap.setdefault(p, 1 if abs(tot) < 2 * math.pi else 2)
    return b, lap, n0
def draw(b, lap, S):
    xs = [p[0] for p in lap]; ys = [p[1] for p in lap]; m = 4; W = max(xs) - min(xs) + 2 * m; H = max(ys) - min(ys) + 2 * m; im = Image.new('RGB', (W * S, H * S), (255, 255, 255)); t = ImageDraw.Draw(im)
    for X in range(min(xs) - m, max(xs) + m):
        for Y in range(min(ys) - m, max(ys) + m):
            p = (X, Y); k = p in b; c = {1: (225, 120, 20), 2: (30, 110, 200)}.get(lap.get(p)) or ((190, 190, 190) if k else None)
            if c:
                if p in lap and not k: c = tuple(v + (255 - v) * 50 // 100 for v in c)
                u, v = (X - min(xs) + m) * S, (max(ys) + m - 1 - Y) * S; t.rectangle([u, v, u + S - 1, v + S - 1], fill=c)
    return im
S = 3; A = run('D:/LangtonsAnt/sources/two-lap-spiral/board.txt', 60000); B = run('D:/LangtonsAnt/exotic/triple/small/double_small.txt', 60000); a, c = draw(A[0], A[1], 2), draw(B[0], B[1], 2); c2 = draw(B[0], B[1], 5); f = ImageFont.truetype('C:/Windows/Fonts/segoeui.ttf', 22); H = max(a.height, c2.height) + 60; im = Image.new('RGB', (a.width + c2.width + 40, H), (255, 255, 255)); im.paste(a, (0, 50)); im.paste(c, (a.width // 2 - c.width // 2, 50 + a.height // 2 - c.height // 2)); im.paste(c2, (a.width + 40, 50)); t = ImageDraw.Draw(im); t.text((10, 8), f'{A[2]:,} squares, and inside it the new one at the same scale', fill=(20, 20, 20), font=f); t.text((a.width + 50, 8), f'the new one enlarged: {B[2]:,} squares', fill=(20, 20, 20), font=f); im.save('D:/LangtonsAnt/exotic/triple/small/double_small.png'); print(im.size)
