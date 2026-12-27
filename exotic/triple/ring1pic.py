"""ring1pic.py : picture of Gundersen's first spiral, rebuilt from its four corners with shorter walls (ring1.pkl): last lap orange, the lap before blue, older black squares grey"""
import pickle; from PIL import Image, ImageDraw, ImageFont; from lab import D
b = {tuple(z) for z in pickle.load(open('ring1.pkl', 'rb'))}; start = set(b); x = y = h = 0; N = 66000; pos = []
for _ in range(N): pos.append((x, y)); k = (x, y) in b; b ^= {(x, y)}; h = (h + (3 if k else 1)) % 4; x += D[h][0]; y += D[h][1]
import math; cx = sum(p[0] for p in pos[-6000:]) / 6000; cy = sum(p[1] for p in pos[-6000:]) / 6000; tot = 0; a0 = None; lap = {}; i = N - 1
while i >= 0 and abs(tot) < 4 * math.pi:
    a = math.atan2(pos[i][1] - cy, pos[i][0] - cx)
    if a0 is not None: d = (a - a0 + math.pi) % (2 * math.pi) - math.pi; tot += d
    a0 = a; lap.setdefault(pos[i], 1 if abs(tot) < 2 * math.pi else 2); i -= 1
xs = [p[0] for p in lap]; ys = [p[1] for p in lap]; m = 6; S = 6; W = max(xs) - min(xs) + 2 * m; H = max(ys) - min(ys) + 2 * m; im = Image.new('RGB', (W * S, H * S + 70), (255, 255, 255)); t = ImageDraw.Draw(im)
for X in range(min(xs) - m, max(xs) + m):
    for Y in range(min(ys) - m, max(ys) + m):
        p = (X, Y); k = p in b; c = {1: (225, 120, 20), 2: (30, 110, 200)}.get(lap.get(p)) or ((185, 185, 185) if k else None)
        if not c: continue
        if p in lap and not k: c = tuple(v + (255 - v) * 55 // 100 for v in c)
        u, v = (X - min(xs) + m) * S, (max(ys) + m - 1 - Y) * S + 70; t.rectangle([u, v, u + S - 1, v + S - 1], fill=c)
f = ImageFont.truetype('C:/Windows/Fonts/segoeui.ttf', 24); t.text((12, 6), f"Gundersen's first spiral with shorter walls ({len(start)} instead of 741 black squares)", fill=(20, 20, 20), font=f); t.text((12, 36), f'after {N:,} steps: last lap orange, the lap before it blue, older black squares grey', fill=(100, 100, 100), font=f); im.save('gundersen_661.png'); print(im.size, len(lap))
