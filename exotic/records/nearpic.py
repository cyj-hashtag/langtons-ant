# Pictures of a near miss at chosen steps: last lap coloured by time, black squares dark, start squares ringed; plus where the turns stop matching the lap(s) before
import sys; from PIL import Image, ImageDraw, ImageFont
import debris as d
def pic(sq, n, lap, S=9, R=36):
    b, p, h, pos = d.state(sq, n); im = Image.new('RGB', ((2 * R + 1) * S,) * 2, (255, 255, 255)); t = ImageDraw.Draw(im); last = {}
    for i, z in enumerate(pos[-lap:]): last[z] = i / lap
    ever = set(pos)
    for X in range(-R, R + 1):
        for Y in range(-R, R + 1):
            z = (X, Y); u, v = (X + R) * S, (R - Y) * S; k = z in b
            if z in last: f = last[z]; c = (int(255 * f), int(120 * (1 - f) + 40), int(230 * (1 - f)))
            elif k: c = (90, 90, 90)
            elif z in ever: c = (235, 235, 235)
            else: continue
            if z in last and not k: c = tuple(w + (255 - w) * 6 // 10 for w in c)
            t.rectangle([u, v, u + S - 1, v + S - 1], fill=c)
    for z in sq: u, v = (z[0] + R) * S, (R - z[1]) * S; t.ellipse([u - 3, v - 3, u + S + 2, v + S + 2], outline=(0, 160, 0), width=2)
    u, v = (p[0] + R) * S, (R - p[1]) * S; t.ellipse([u - 5, v - 5, u + S + 4, v + S + 4], outline=(255, 0, 0), width=3)
    return im
sq = [tuple(map(int, u.split(','))) for u in sys.argv[1].split()]; ims = [pic(sq, int(n), 1450) for n in sys.argv[3:]]; W = sum(i.width for i in ims) + 20 * len(ims); im = Image.new('RGB', (W, ims[0].height + 30), (255, 255, 255)); x = 0; t = ImageDraw.Draw(im); f = ImageFont.truetype('C:/Windows/Fonts/segoeui.ttf', 20)
for i, n in zip(ims, sys.argv[3:]): im.paste(i, (x, 30)); t.text((x + 5, 2), 'step ' + n, fill=(0, 0, 0), font=f); x += i.width + 20
im.save(sys.argv[2]); print(im.size)
