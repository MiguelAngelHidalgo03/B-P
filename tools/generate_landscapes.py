"""Deterministic PNG artwork for the first modular cozy landscape pass.
No external assets or dependencies beyond Pillow and NumPy. Draws raster layers, not a UI screenshot.
Run from anywhere: python tools/generate_landscapes.py (requires pillow, numpy).
"""
from PIL import Image, ImageDraw, ImageFilter
from pathlib import Path
import math, random, numpy as np
ROOT=Path(__file__).resolve().parents[1]/'assets/art/chibi/backgrounds'
ROOT.mkdir(parents=True,exist_ok=True)

def rgb(x):return tuple(bytes.fromhex(x))
def mix(a,b,t):return tuple(round(x+(y-x)*t) for x,y in zip(a,b))
def lighten(c,t):return mix(c,(255,239,196),t)
def darken(c,t):return mix(c,(32,35,59),t)

def render(scene,night,portrait=False):
 W,H=(1000,1600) if portrait else (1920,1080)
 R=random.Random(2700+['forest','beach','ocean','meadow','mountain','pond','yard'].index(scene)*31+int(portrait)*9)
 rng=np.random.default_rng(42+int(portrait)); scale=min(W/1600,H/900)
 # Colors are coordinated with the approved illustrated house moodboard.
 if night:
  sky0=rgb('252943');sky1=rgb('b77786');sky2=rgb('e9aa86');far=rgb('6e6988');mid=rgb('4e6478');near=rgb('3a585d');grass=rgb('435e56');fg=rgb('293f47');leaf=rgb('4b685a');sun=rgb('f6dfb4')
 else:
  sky0=rgb('9abed0');sky1=rgb('efdfc0');sky2=rgb('f5d6ac');far=rgb('95a9ab');mid=rgb('7c9a8b');near=rgb('5f8b79');grass=rgb('8ea87c');fg=rgb('55765c');leaf=rgb('63875d');sun=rgb('fff1be')
 if scene=='beach':
  mid=rgb('648fa4') if night else rgb('8fc2c7');near=rgb('416e83') if night else rgb('65a4b2');grass=rgb('b48c7c') if night else rgb('e1be94');fg=rgb('836761') if night else rgb('ba9c74')
 if scene=='ocean':
  sky0=rgb('1e354f') if night else rgb('8bcbd0');sky1=rgb('30687b') if night else rgb('5aa6b8');sky2=rgb('254d65') if night else rgb('327b8d');far=darken(sky1,.20);mid=darken(sky1,.30);near=darken(sky1,.36);grass=rgb('37616b') if night else rgb('508f90');fg=rgb('294d5c');leaf=rgb('538b78')
 arr=np.zeros((H,W,3),dtype=np.uint8)
 for y in range(H):
  t=y/(H-1);c=mix(sky0,sky1,min(1,t/.48)) if t<.48 else mix(sky1,sky2,min(1,(t-.48)/.52));arr[y,:]=c
 im=Image.fromarray(arr);d=ImageDraw.Draw(im)
 def pt(x,y):return (round(x*W),round(y*H))
 def poly(points,fill):d.polygon([pt(x,y) for x,y in points],fill=fill)
 def line(points,fill,width=1):d.line([pt(x,y) for x,y in points],fill=fill,width=max(1,int(width*scale)),joint='curve')
 def oval(x,y,rx,ry,c):d.ellipse((int((x-rx)*W),int((y-ry)*H),int((x+rx)*W),int((y+ry)*H)),fill=c)
 def rect(x0,y0,x1,y1,c):d.rectangle((*pt(x0,y0),*pt(x1,y1)),fill=c)
 def rounded(x0,y0,x1,y1,c,r=8):d.rounded_rectangle((*pt(x0,y0),*pt(x1,y1)),radius=int(r*scale),fill=c)
 def ridge(height,amp,c,phase=0,rough=1):
  points=[]
  for i in range(161):
   x=i/160;y=height+amp*(.58*math.sin(x*math.pi*3.1+phase)+.28*math.sin(x*math.pi*7.5+phase*.6)+.14*math.sin(x*math.pi*17+phase));y+=R.uniform(-.0035,.0035)*rough;points.append((x,y))
  poly([(0,1),*points,(1,1)],c);return points
 def cloud(cx,cy,s):
  c=mix(sky1,sky0,.22) if night else rgb('f5e4d1');shadow=mix(c,sky0,.25)
  for k in range(12):
   dx=(k-5.5)*s*.036;dy=R.uniform(-.013,.009)*s;rx=R.uniform(.023,.037)*s;ry=R.uniform(.009,.021)*s
   oval(cx+dx,cy+dy+.007,rx,ry,shadow);oval(cx+dx,cy+dy,rx,ry,c)
 if scene!='ocean':
  sx=.78 if not portrait else .72;sy=.22 if night else .20;radius=.031 if not portrait else .066
  # Soft sun/moon glow, then a crisp warm disc.
  glow=Image.new('RGBA',(W,H));gd=ImageDraw.Draw(glow)
  for i in range(20,0,-1):
   rr=radius*(1+i*.12);gd.ellipse(((sx-rr)*W,(sy-rr*W/H)*H,(sx+rr)*W,(sy+rr*W/H)*H),fill=(*sun,int(3+(20-i)*1.5)))
  glow=glow.filter(ImageFilter.GaussianBlur(12*scale));im=Image.alpha_composite(im.convert('RGBA'),glow).convert('RGB');d=ImageDraw.Draw(im);oval(sx,sy,radius,radius*W/H,sun)
  if night:
   for _ in range(95):
    x,y=R.random(),R.uniform(.01,.43);r=R.uniform(.5,1.8)*scale;xx,yy=pt(x,y);d.ellipse((xx-r,yy-r,xx+r,yy+r),fill=mix(sky1,sun,R.uniform(.3,.9)))
  for x,y,s in [(.05,.16,.8),(.35,.10,.65),(.67,.33,.7),(.91,.13,.9)]:cloud(x,y,s)
 if scene=='ocean':
  # Rays of light, ripples and submerged coral silhouettes.
  ray=Image.new('RGBA',(W,H));rd=ImageDraw.Draw(ray)
  for i in range(11):
   x=R.uniform(-.15,1);a=R.uniform(.02,.065);rd.polygon([pt(x,0),pt(x+a,0),pt(x+.30,.86),pt(x+.20,.86)],fill=(220,247,218,R.randrange(8,28)))
  im=Image.alpha_composite(im.convert('RGBA'),ray.filter(ImageFilter.GaussianBlur(5*scale))).convert('RGB');d=ImageDraw.Draw(im)
  ridge(.66,.09,far,1);ridge(.77,.06,near,3);ridge(.88,.04,grass,5)
  for i in range(125):
   x,y=R.random(),R.uniform(.14,.94);oval(x,y,R.uniform(.0008,.003),R.uniform(.001,.004),lighten(sky1,R.uniform(.15,.55)))
 elif scene=='beach':
  ridge(.54,.035,far,2);rect(0,.565,1,.84,near)
  for i in range(180):
   x,y=R.random(),R.uniform(.57,.84);length=R.uniform(.004,.07)*(y-.45);line([(x,y),(x+length,y)],mix(near,sun,R.uniform(.15,.53)),R.uniform(1,2.8))
  ridge(.84,.018,grass,1.1);ridge(.92,.016,mix(grass,fg,.17),1)
  for j in range(2):
   points=[(i/100,.84+j*.009+.009*math.sin(i/100*12+1)) for i in range(101)];line(points,lighten(grass,.64),3)
 else:
  ridge(.47,.095 if scene=='mountain' else .067,far,1.5,1.2)
  if scene=='mountain':
   for x,y,s in [(.18,.32,.18),(.45,.25,.23),(.76,.32,.21)]:
    poly([(x-s,.57),(x-.025,y+.02),(x,y),(x+s,.57)],mid);poly([(x-.055,y+.11),(x,y),(x+.065,y+.14),(x+.027,y+.11),(x+.002,y+.13),(x-.018,y+.09)],lighten(far,.67));poly([(x,y),(x+s,.57),(x+.03,.57)],darken(mid,.18))
  ridge(.58,.062,mid,3);ridge(.71,.065,near,5)
  # Layered tree line, small crowns and irregular silhouettes.
  def pine(x,y,s,col):
   dx=s*.23;line([(x,y),(x,y-s*.96)],darken(col,.25),2.7)
   for j in range(5):
    h=s*(.38+j*.135);w=dx*(.55+j*.13);yy=y-s+j*s*.13;poly([(x,yy),(x-w,yy+h*.65),(x-w*.3,yy+h*.60),(x,y-s*.10+j*s*.025),(x+w*.15,yy+h*.59),(x+w,yy+h*.65)],col)
  if scene in ['forest','mountain','yard','pond']:
   for j in range(2):
    for i in range(44):
     x=(i+.5+R.uniform(-.3,.3))/44;y=.70+j*.075+R.uniform(-.018,.018);s=R.uniform(.052,.15)*(1+j*.2);col=mix(near,fg,.22+j*.28);pine(x,y,s,darken(col,R.uniform(0,.1)))
  ridge(.79,.043,grass,2.2);ridge(.91,.025,mix(grass,fg,.32),4)
  if scene=='pond':
   oval(.52,.835,.42,.115,mid);oval(.52,.835,.36,.086,mix(mid,sky1,.18))
   for i in range(90):
    x,y=R.uniform(.2,.82),R.uniform(.775,.88);line([(x,y),(x+R.uniform(.004,.022),y)],lighten(mid,.37),1.6)
   for x,y in [(.26,.86),(.65,.83),(.78,.86)]:oval(x,y,.021,.009,leaf);oval(x+.005,y-.006,.008,.006,rgb('dbabc1'))
 # Foreground grasses, clusters and botanical details. Lower contrast near center for widget readability.
 def leaf_shape(x,y,l,ang,col):
  # Elliptical leaf tapered along the stem, with a vein.
  vx=math.cos(ang)*l;vy=math.sin(ang)*l*W/H;wx=-math.sin(ang)*l*.29;wy=math.cos(ang)*l*.29*W/H
  pts=[(x,y),(x+vx*.38+wx,y+vy*.38+wy),(x+vx*.76+wx*.65,y+vy*.76+wy*.65),(x+vx,y+vy),(x+vx*.76-wx*.65,y+vy*.76-wy*.65),(x+vx*.38-wx,y+vy*.38-wy)]
  poly(pts,col);line([(x,y),(x+vx*.8,y+vy*.8)],lighten(col,.17),.7)
 def flower(x,y,s,color):
  n=5;rx=s*.33;ry=rx*W/H
  for j in range(n):
   a=j*2*math.pi/n;oval(x+math.cos(a)*rx*.75,y+math.sin(a)*ry*.75,rx*.74,ry*.74,color)
  oval(x,y,rx*.42,ry*.42,rgb('e9c476') if not night else rgb('e0ae78'))
 for i in range(240 if scene!='ocean' else 130):
  x=R.random();y=R.uniform(.89,1.03);s=R.uniform(.006,.034);col=mix(grass,fg,R.uniform(.2,.8));tx=x+R.uniform(-.014,.014);ty=y-s*W/H;line([(x,y),(x+(tx-x)*.35,y-s*.5*W/H),(tx,ty)],col,R.uniform(.8,2.7))
  if i%5==0:leaf_shape(x+(tx-x)*.35,y-s*.25*W/H,s*.6,R.choice([-2.7,-.45]),lighten(col,.17))
  if scene not in ['beach','ocean'] and i%7==0:flower(tx,ty,s*.6,R.choice([rgb('d8a6c8'),rgb('f2d5a5'),rgb('dfc9ed'),rgb('f1d9cb')]))
 # Frame the landscape with branches on sides; art is independent of the UI.
 def tree(side,base,wide=False):
  x=-.005 if side==0 else 1.005;sg=1 if side==0 else -1;tc=darken(rgb('94735e'),.36 if night else .12)
  poly([(x-sg*.05,base),(x+sg*.043,base),(x+sg*.03,.47),(x+sg*.01,.24),(x+sg*.055,.12),(x-sg*.05,.05)],tc)
  for b in range(6):
   start=(x+sg*.015,.18+b*.065);end=(x+sg*(.065+b%3*.037),.09+b*.062);line([start,(start[0]+sg*.039,start[1]-.02),end],tc,10-b*.9)
   for j in range(29):
    cx=end[0]+R.uniform(-.06,.07);cy=end[1]+R.uniform(-.045,.047);s=R.uniform(.009,.024);col=mix(leaf,lighten(leaf,.55),R.random());oval(cx,cy,s,s*W/H*.75,col)
    if j%9==0 and scene not in ['beach','ocean']:flower(cx,cy,s*.53,R.choice([rgb('dca5c5'),rgb('ead3bb'),rgb('bdb2df')]))
 if scene in ['forest','meadow','pond','mountain','yard']:
  tree(0,1);tree(1,1)
 elif scene=='beach':
  for side in [0,1]:
   sg=1 if side==0 else -1;x=.025 if side==0 else .975
   pts=[(x,.98),(x+sg*.026,.75),(x+sg*.055,.52)];line(pts,darken(grass,.46),18);line([(x+sg*.004,.97),(x+sg*.03,.75),(x+sg*.06,.52)],lighten(grass,.15),3)
   for i in range(8):
    a=(i/8)*math.pi*2;xx,yy=x+sg*.055,.52;leaf_shape(xx,yy,.12,a,lighten(leaf,R.uniform(0,.25)))
 elif scene=='ocean':
  for i in range(32):
   x=R.choice([R.uniform(0,.17),R.uniform(.83,1)]);y=1.03;s=R.uniform(.08,.27);col=mix(leaf,fg,R.uniform(0,.4));line([(x,y),(x+.013,y-s*.5),(x-.005,y-s)],col,3)
   for j in range(5):leaf_shape(x+.006,y-j*s/5,.035,(-2.6 if j%2 else -.45),lighten(col,.18))
 if scene=='yard':
  # House garden: open lawn, real border, stepping stones and pot space.
  # Draw fence behind the lawn, not a baked screenshot of the UI.
  fence=rgb('b99a73') if night else rgb('ead1a1');rail=darken(fence,.18)
  rect(.055,.54,.945,.56,rail);rect(.055,.62,.945,.64,rail)
  for i in range(28):
   x=.055+i*.032;poly([(x,.68),(x,.525),(x+.009,.505),(x+.019,.525),(x+.019,.68)],fence);line([(x+.004,.53),(x+.004,.67)],lighten(fence,.28),2)
  # shed at right, a warm window and tiled roof.
  wall=rgb('b18a72') if night else rgb('dbb68c');roof=rgb('795769') if night else rgb('a77a67')
  rect(.76,.39,.91,.68,wall);poly([(.733,.405),(.835,.30),(.935,.405)],roof);line([(.733,.407),(.935,.407)],darken(roof,.25),5)
  for i in range(5):line([(.757+i*.019,.38-i*.016),(.88+i*.01,.38-i*.016)],lighten(roof,.14),2)
  rounded(.85,.49,.897,.68,darken(wall,.38),3);rounded(.777,.46,.833,.53,rgb('f6d694') if night else rgb('accbd0'),3);line([(.805,.46),(.805,.53)],darken(wall,.30),3);line([(.777,.495),(.833,.495)],darken(wall,.30),3)
  # taper stepping stones into the distance, center free for the pot overlay.
  for i in range(10):
   t=i/9;y=.65+t*.38;x=.5+math.sin(t*5)*.021;rx=.019+t*.057;ry=.006+t*.016;oval(x,y+.005,rx,ry,darken(grass,.20));oval(x,y,rx,ry,mix(fence,grass,.25));line([(x-rx*.63,y-ry*.25),(x+rx*.43,y-ry*.45)],lighten(fence,.32),2)
  for side in [0,1]:
   for i in range(27):
    x=R.uniform(.04,.23) if side==0 else R.uniform(.77,.96);y=R.uniform(.67,.78);s=R.uniform(.012,.025);oval(x,y,.025,.02,leaf);flower(x,y-.01,s,R.choice([rgb('d8a6c8'),rgb('f2d5a5'),rgb('dfc9ed')]))
 # Gentle texture, not an enlarged tiny pixel image. No blur of the source shapes.
 arr=np.array(im).astype(np.int16);grain=rng.normal(0,1.8,(H,W,1));arr=np.clip(arr+grain,0,255).astype(np.uint8)
 out=Image.fromarray(arr);folder=ROOT/scene;folder.mkdir(parents=True,exist_ok=True);name=('night' if night else 'day')+('-portrait' if portrait else '')+'.png';out.save(folder/name,compress_level=6)
 return out

if __name__=='__main__':
 for scene in ['forest','beach','ocean','meadow','mountain','pond','yard']:
  for night in [False,True]:
   render(scene,night)
   if scene!='yard':render(scene,night,True)
