# Picture: the last two laps of the double spiral (blue, orange) over the black squares (grey), whole and at the upper left corner.
import math, sys
from PIL import Image, ImageDraw, ImageFont
D = ((0, 1), (1, 0), (0, -1), (-1, 0))
black = {tuple(map(int, l.replace(',', ' ').split()[:2])) for l in open('D:/LangtonsAnt/sources/two-lap-spiral/board.txt') if l.strip()}
CX, CY = 69, -215; x = y = h = 0; N = 330000; ang = 0.0; a0 = math.atan2(y - CY, x - CX); lap = []; pos = []
for n in range(N):
    p = (x, y); pos.append(p); lap.append(ang)
    if p in black: black.discard(p); h = (h - 1) % 4
    else: black.add(p); h = (h + 1) % 4
    x += D[h][0]; y += D[h][1]
    a = math.atan2(y - CY, x - CX); d = a - a0
    if d > math.pi: d -= 2 * math.pi
    if d < -math.pi: d += 2 * math.pi
    ang += d; a0 = a
tot = ang; print('laps so far:', round(tot / 2 / math.pi, 2))
A, B = {}, {}                                   # last lap, the lap before it
for p, w in zip(pos, lap):
    back = abs(tot - w) / 2 / math.pi
    if back < 1: A[p] = 1
    elif back < 2: B[p] = 1
def draw(x0, x1, y0, y1, s):
    im = Image.new('RGB', ((x1 - x0 + 1) * s, (y1 - y0 + 1) * s), (255, 255, 255)); px = ImageDraw.Draw(im)
    for X in range(x0, x1 + 1):
        for Y in range(y0, y1 + 1):
            p = (X, Y); a, b, k = p in A, p in B, p in black
            c = (110, 60, 130) if a and b else (225, 120, 20) if a else (30, 110, 200) if b else (205, 205, 205) if k else None
            if c:
                if (a or b) and not k: c = tuple(v + (255 - v) * 45 // 100 for v in c)
                u, v = (X - x0) * s, (y1 - Y) * s; px.rectangle([u, v, u + s - 1, v + s - 1], fill=c)
    return im
xs = [p[0] for p in A] + [p[0] for p in B]; ys = [p[1] for p in A] + [p[1] for p in B]; m = 12
whole = draw(min(xs) - m, max(xs) + m, min(ys) - m, max(ys) + m, 2)
cx, cy = min(xs), max(ys); zoom = draw(cx - 2, cx + 150, cy - 196, cy + 6, 5)
H = 1000; whole = whole.resize((int(whole.width * H / whole.height), H), Image.LANCZOS); zoom = zoom.resize((int(zoom.width * H / zoom.height), H), Image.LANCZOS)
im = Image.new('RGB', (whole.width + zoom.width + 60, H + 110), (255, 255, 255)); im.paste(whole, (20, 90)); im.paste(zoom, (whole.width + 40, 90)); t = ImageDraw.Draw(im)
f = ImageFont.truetype('C:/Windows/Fonts/segoeui.ttf', 26); t.text((20, 10), 'The double spiral of 404RubberDuck: last lap orange, the lap before it blue, both laps purple, older black squares grey', fill=(20, 20, 20), font=f)
t.text((20, 48), 'whole spiral after 330,000 steps', fill=(90, 90, 90), font=f); t.text((whole.width + 40, 48), 'upper left corner: the two laps cross and change places', fill=(90, 90, 90), font=f)
im.save('D:/LangtonsAnt/exotic/double/double_spiral.png'); print(im.size)
