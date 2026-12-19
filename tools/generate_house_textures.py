"""Reusable raster layers for the v27 house. Does not bake furniture or links into the artwork."""
from PIL import Image,ImageDraw,ImageFilter
from pathlib import Path
import random,math
root=Path(__file__).resolve().parents[1]/'assets/art/chibi/house';tex=root/'textures';decor=root/'decor';tex.mkdir(parents=True,exist_ok=True);decor.mkdir(parents=True,exist_ok=True)
r=random.Random(27)
# Ceramic tiles, offset joints, low contrast strokes.
im=Image.new('RGB',(560,144),'#79534e');d=ImageDraw.Draw(im)
colors=['#aa776d','#936475','#a27073','#b18372','#96666d','#b48376','#a77983']
for j in range(4):
 for i in range(-1,15):
  x=i*42+(21 if j%2 else 0);y=j*36;c=r.choice(colors)
  d.rounded_rectangle((x+1,y+1,x+42,y+35),radius=6,fill='#694b4b')
  d.rounded_rectangle((x+3,y+1,x+40,y+31),radius=5,fill=c)
  d.line((x+8,y+5,x+33,y+5),fill='#d4a08b',width=2)
  for k in range(6):
   xx=x+r.randint(6,35);yy=y+r.randint(9,27);d.line((xx,yy,xx+r.randint(2,7),yy),fill='#8b5e61',width=1)
im.save(tex/'roof.png')
# Neutral multiply textures preserve chosen wall / floor color.
im=Image.new('RGB',(300,300),'#faf7f1');d=ImageDraw.Draw(im)
for i in range(0,300,42):
 d.line((i,0,i,300),fill='#e8dfd3',width=2);d.line((i+2,0,i+2,300),fill='#fffdf8',width=2)
for i in range(2500):
 x,y=r.randrange(300),r.randrange(300);d.point((x,y),fill=r.choice(['#f4efe6','#ece6dc','#f9f5ef']))
im.save(tex/'wall.png')
im=Image.new('RGB',(520,260),'#fbf2df');d=ImageDraw.Draw(im)
for j in range(5):
 y=j*52;d.line((0,y,520,y),fill='#baa18b',width=3);d.line((0,y+3,520,y+3),fill='#fffdf6',width=2)
 for i in range(-1,5):
  x=i*150+(75 if j%2 else 0);d.line((x,y,x,y+52),fill='#cbb29d',width=2)
 for _ in range(22):
  x=r.randrange(520);yy=y+r.randrange(7,48);ll=r.randrange(12,65);d.line((x,yy,x+ll,yy+r.randrange(-2,3)),fill=r.choice(['#e4d3bd','#f2e3cd','#e8d7c3']),width=1)
im.save(tex/'floor.png')
# A transparent hanging vine overlay, separate from the room and any interaction hit target.
im=Image.new('RGBA',(480,300));d=ImageDraw.Draw(im)
for branch in range(5):
 pts=[];length=r.randint(125,265);x0=r.randrange(15,310)
 for y in range(-15,length,9):pts.append((x0+math.sin(y*.025+branch)*30+y*.33,y))
 d.line(pts,fill='#68774e',width=5,joint='curve')
 for i,(x,y) in enumerate(pts[1::2]):
  side=-1 if i%2 else 1;end=(x+side*r.randint(14,32),y+r.randint(4,21));mx=(x+end[0])*.5;my=(y+end[1])*.5
  d.polygon([(x,y),(mx-side*4,my-12),end,(mx+side*7,my+8)],fill=r.choice(['#7a9858','#9ab46a','#b5c77a','#658653']))
  d.line([(x,y),(end[0]-side*4,end[1]-3)],fill='#c2cf90',width=1)
  if i%5==1:
   for a in range(5):
    z=a*2*math.pi/5;cx=end[0]+math.cos(z)*7;cy=end[1]+math.sin(z)*7;d.ellipse((cx-6,cy-6,cx+6,cy+6),fill=r.choice(['#d0abca','#e0bfd6','#e7c7cb']))
   d.ellipse((end[0]-3,end[1]-3,end[0]+3,end[1]+3),fill='#efce8e')
im.save(decor/'ivy.png')
