# picture for the notes: the curtain in a real 8-square walk
from PIL import Image,ImageDraw,ImageFont
D=[(0,1),(1,0),(0,-1),(-1,0)]; sq=[(3,2),(4,3),(4,6),(-8,-4),(23,-4),(30,-8),(28,-17),(-26,-26)]; T=[4792,5800,6516,6890]; b=set(sq); x=y=h=0; S={}
for i in range(max(T)+1):
    if i in T: S[i]=(set(b),(x,y))
    c=(x,y) in b; (b.discard if c else b.add)((x,y)); h=(h+(3 if c else 1))%4; x+=D[h][0]; y+=D[h][1]
x0,x1,y0,y1=-14,36,-25,18; Z=9; W=(x1-x0+1)*Z; H=(y1-y0+1)*Z; f=ImageFont.truetype('arial.ttf',26); im=Image.new('RGB',(2*W+60,2*(H+50)+20),'white'); d=ImageDraw.Draw(im)
for k,t in enumerate(T):
    ox=20+(k%2)*(W+20); oy=(k//2)*(H+50)+44; d.text((ox,oy-36),'step %s'%format(t,','),fill=(30,30,30),font=f); s,a=S[t]; row=min(c[1] for c in s if -5<=c[0]<=5 and (c[0]+1,c[1]) in s and (c[0]+2,c[1]) in s)
    for (cx,cy) in s:
        if not(x0<=cx<=x1 and y0<=cy<=y1): continue
        col=(200,60,30) if cy==row and cx<=30 else (30,110,200) if cx in(-11,-10) and cy<=-6 else (60,60,60); d.rectangle([ox+(cx-x0)*Z,oy+(y1-cy)*Z,ox+(cx-x0)*Z+Z-2,oy+(y1-cy)*Z+Z-2],fill=col)
    d.rectangle([ox+(a[0]-x0)*Z-1,oy+(y1-a[1])*Z-1,ox+(a[0]-x0)*Z+Z,oy+(y1-a[1])*Z+Z],fill=(20,160,70)); d.rectangle([ox-2,oy-2,ox+W,oy+H],outline=(210,210,210))
im.save('curtain.png'); print(im.size)
