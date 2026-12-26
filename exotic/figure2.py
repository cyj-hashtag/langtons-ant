# picture: the curtain that needs one black square every four rows
from PIL import Image,ImageDraw,ImageFont
D=[(0,1),(1,0),(0,-1),(-1,0)]; xl=-15; dots=9
b={(x,0) for x in range(xl,-4)}|{(-3,0),(xl,-1),(xl+1,-1)}|{(-4,-1-4*k) for k in range(dots)}; food={(-4,-1-4*k) for k in range(dots)}
x,y,h=xl+1,-1,2; T=[0,208*2,208*5,208*8]; S={}
for i in range(max(T)+1):
    if i in T: S[i]=(set(b),(x,y))
    c=(x,y) in b; (b.discard if c else b.add)((x,y)); h=(h+(3 if c else 1))%4; x+=D[h][0]; y+=D[h][1]
x0,x1,y0,y1=xl-3,5,-37,3; Z=9; W=(x1-x0+1)*Z; H=(y1-y0+1)*Z; f=ImageFont.truetype('arial.ttf',20); im=Image.new('RGB',(4*(W+18)+18,H+50),'white'); d=ImageDraw.Draw(im)
for k,t in enumerate(T):
    ox=18+k*(W+18); oy=40; d.text((ox,8),'step %s'%format(t,','),fill=(30,30,30),font=f); s,a=S[t]; row=-4*(t//208)
    for (cx,cy) in s:
        if not(x0<=cx<=x1 and y0<=cy<=y1): continue
        col=(235,150,20) if (cx,cy) in food and cy<row else (200,60,30) if cy==row else (30,110,200) if cx<=xl+1 and cy>row else (60,60,60); d.rectangle([ox+(cx-x0)*Z,oy+(y1-cy)*Z,ox+(cx-x0)*Z+Z-2,oy+(y1-cy)*Z+Z-2],fill=col)
    d.rectangle([ox+(a[0]-x0)*Z-1,oy+(y1-a[1])*Z-1,ox+(a[0]-x0)*Z+Z,oy+(y1-a[1])*Z+Z],fill=(20,160,70)); d.rectangle([ox-2,oy-2,ox+W,oy+H],outline=(210,210,210))
im.save('curtain_fed.png'); print(im.size)
