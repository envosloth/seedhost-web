"""The shared save. Render from the site root with python studio/base.py."""
from PIL import Image, ImageDraw, ImageColor
from random import Random
from math import sin
r=Random(81)
R=r.randint
im=Image.new('RGB',(640,360)); d=ImageDraw.Draw(im)
def rgb(c):return ImageColor.getrgb('#'+c) if isinstance(c,str) else c
def mix(a,b,t):return tuple(round(x+(y-x)*t) for x,y in zip(rgb(a),rgb(b)))
def rect(x,y,w,h,c):d.rectangle((x,y,x+w-1,y+h-1),rgb(c))
def glow(x,y,radius,col,amount):
 for j in range(max(0,y-radius),min(360,y+radius)):
  for i in range(max(0,x-radius),min(640,x+radius)):
   t=max(0,1-((x-i)**2+(y-j)**2)**.5/radius)
   if t:im.putpixel((i,j),mix(im.getpixel((i,j)),col,t*t*amount))
# Blue hour above the inlet
for y,h,a,b in [(0,94,'101934','334679'),(94,67,'334679','dc7880'),(161,32,'dc7880','ffb770'),(193,167,'356485','091b31')]:
 for j in range(h):rect(0,y+j,640,1,mix(a,b,(j//2*2)/h))
for _ in range(240):
 x,y=R(0,639),R(0,121); col=r.choice(['7993b6','c3deeb','6981ab']);rect(x,y,1,1,col)
 if R(0,18)==0:rect(x-1,y,3,1,col);rect(x,y-1,1,3,col);rect(x,y,1,1,'ffffff')
glow(365,125,107,'ff9a66',.6)
rect(353,113,24,24,'fff1b6');rect(356,116,18,18,'fffacf')
for x,y,w in [(280,93,67),(344,131,46),(412,101,57),(505,69,80),(573,122,60),(270,147,85),(448,139,63),(110,120,110)]:
 for _ in range(7):
  a=x+R(0,w);b=y+R(-3,3)*2;z=R(5,32);rect(a,b,z,3,mix('455184','ff9b7e',(y-60)/100));rect(a,b+3,z,1,mix('6873a2','ffba87',(y-60)/100))
for i,col in enumerate(['86577b','514777','2e4267','193750']):
 for x in range(0,640,5):
  y=round((151+12*i+12*sin(x*.033+i*3)+6*sin(x*.077+i)+4*sin(x*.142)-max(0,x-508)*.21)/4)*4
  y=min(y,198);rect(x,y,5,202-y,col)
  if i>1 and R(0,2):
   h=R(3,9);rect(x,y-h,3,h,col);rect(x-1,y-h+3,5,h,col)
for y in range(199,360):
 for _ in range(13):
  x=R(0,639);rect(x,y,R(2,16),1,mix(im.getpixel((x,y)),'7fc4bb' if R(0,1) else '031732',R(6,26)/100))
 for x,col in [(364,'ffad71'),(468,'ffb456'),(533,'f68950')]:
  if R(0,2):rect(x+R(-13,13),y,R(2,12),1,mix(im.getpixel((x,y)),col,R(3,9)/10*(360-y)/161))
# Tile units: 16 px wide, four screen pixels of depth per half diamond.
def point(x,z,h):return round(475+8*(x-z)),round(237+4*(x+z)-9*h)
blocks={};extras=[]
def setblock(x,z,h,c):blocks[x,z,h]=c
def box(x,z,h,w,l,n,c):
 for a in range(x,x+w):
  for b in range(z,z+l):
   for k in range(h,h+n):setblock(a,b,k,c)
def tile(x,z,h,c,w=1,l=1,n=1):
 def p(a,b,y):return point(x+a*w,z+b*l,h+y*n)
 def poly(coords,color):d.polygon([p(*v) for v in coords],rgb(color))
 def ln(a,b,c):d.line([p(*a),p(*b)],rgb(c))
 color={'turf':'528346','soil':'684438','beam':'704132','oak':'bc7645','rock':'797782','roof':'2b424e','leaf':'266448','birch':'d8ceab','glass':'ffac39','deck':'b47a49','path':'c29a60','furrow':'62372c','pine':'215454'}.get(c,c)
 color=mix(color,r.choice(['15192b','ffe69a']),R(0,6)/100)
 top=mix(color,'ffd37c',.18);left=mix(color,'2a1730',.14);right=mix(color,'081632',.47)
 for side,shade in [(0,left),(1,right)]:
  def v(t,k):return (t,1,k) if not side else (1,t,k)
  poly([v(0,0),v(1,0),v(1,1),v(0,1)],shade)
  dark=mix(shade,'101329',.5);light=mix(shade,'ffe19a',.21)
  def stripe(t,k,a,b,col):ln(v(t,k),v(a,b),col)
  if c in ('oak','roof','rock','deck'):
   for j in ([0,.5] if c!='oak' else [0,.33,.67]):stripe(0,j,1,j,dark)
   stripe(0,.88,1,.88,light)
   if c=='rock':stripe(.4,.5,.4,1,dark);stripe(.8,0,.8,.5,dark)
  if c in ('birch','beam'):
   for t in [.12,.5,.88]:stripe(t,0,t,1,dark if c=='beam' else light)
   if c=='birch':stripe(.2,.74,.55,.74,'403543');stripe(.7,.22,1,.22,'403543')
  if c=='turf':
   for j in range(8):stripe(j/8,0,j/8,R(4,6)/10,'543844' if side else '79513a')
  if c=='glass':
   for t in [0,.5,1]:stripe(t,0,t,1,'62332a');stripe(0,t,1,t,'62332a')
   stripe(.14,.16,.14,.37,'fffaad');stripe(.64,.65,.64,.87,'fffaad')
  if c in ('leaf','pine','rock','turf'):
   for _ in range(7):
    t=R(0,6)/8;k=R(1,8)/9;stripe(t,k,t+.14,k,r.choice([dark,light]))
 poly([(0,0,1),(1,0,1),(1,1,1),(0,1,1)],top)
 if c in ('deck','roof','path','beam'):
  for t in [0,.5]:ln((0,t,1),(1,t,1),color)
 if c in ('turf','leaf','pine','path','rock'):
  for _ in range(6):
   t=R(1,6)/8;k=R(1,7)/8;ln((t,k,1),(t+.13,k,1),r.choice([color,mix(top,'ffe99b',.29)]))
# Back bank and stepped shoreline
for x in range(-30,17):
 for z in range(-22,15):
  if x < -8 or z < -10 or x+z < -12 or x>12 and z>3:continue
  if x>9 and z>6 or x>11 and z>4 or x>13 and z>1:continue
  if z>8+round(1.7*sin(x*.64)) or x>14+round(2*sin(z*.45)):continue
  level=max(0,(-z-6)//3,(x-10)//2)
  box(x,z,0,1,1,level,'soil');setblock(x,z,level,'turf')
  if -1<=x<=0 and z>=3 or z in [5,6] and 1<=x<7:setblock(x,z,level,'path')
def tree(x,z,h,birch=False):
 b=max(k for a,j,k in blocks if a==x and j==z and blocks[a,j,k]=="turf")+1
 box(x,z,b,1,1,h,'birch' if birch else 'beam')
 for i,m in enumerate([2,2,1,1] if birch else [2,1,2,1,1,0,0]):
  for a in range(-m,m+1):
   for j in range(-m,m+1):
    if abs(a)+abs(j)<=m+int(birch) or not m or R(0,9)==0:setblock(x+a,z+j,b+h-2+i,'leaf' if birch else 'pine')
for x,z,h in [(-7,-5,4),(-3,-8,5),(1,-8,6),(5,-9,5),(9,-9,7),(12,-5,8),(12,0,6),(-8,0,6)]:tree(x,z,h,x in [-8,12])
# Spruce stair roof, timber frame, stone footings, lit loft
box(-4,-4,1,9,8,1,'rock');box(-4,-4,2,9,8,3,'oak')
for x in [-4,-2,2,4]:
 for z in [-4,3]:box(x,z,2,1,1,3,'beam')
for x in [-3,-1,1,3]:box(x,3,3,1,1,1,'glass')
for z in [-3,-2,1,2]:setblock(4,z,3,'glass')
for z in [-1,0]:box(4,z,2,1,1,3,'beam')
for x in range(-5,6):
 h=10-abs(x)
 if abs(x)<=4:box(x,3,5,1,1,h-5,'beam' if abs(x)==2 else 'oak')
 box(x,-5,h,1,10,1,'roof');setblock(x,4,h,'beam')
box(-4,3,5,9,1,1,'beam');box(0,3,7,1,1,2,'glass');box(0,3,2,1,1,2,'49262a');setblock(0,3,3,'glass')
box(3,-3,6,2,1,6,'rock');box(3,-3,12,2,1,1,'roof')
for x in [-2,2]:box(x,4,2,1,1,3,'beam')
box(-2,4,1,5,1,1,'deck');box(-2,4,5,5,1,1,'roof')
# A wheat patch with an irrigation channel and a landing for two boats
for x in range(6,11):
 for z in range(0,5):
  setblock(x,z,0,'furrow' if x!=8 else '305878')
  if x!=8:extras.append((x,z,1,'wheat'))
for x in range(-1,2):
 for z in range(8,15):setblock(x,z,0,'deck')
for x,z in [(-1,9),(1,9),(-1,14),(1,14),(5,5),(11,4),(-5,4)]:
 setblock(x,z,0,'beam');extras.append((x,z,1,'lamp'))
for x,z in [(2,6),(3,6),(-3,5),(-4,5),(5,2),(9,7),(-7,3),(6,7),(11,5)]:extras.append((x,z,1,'flower'))
# Water sits at the foot of the shore blocks. Break up the lantern reflections.
for i,j in [(355,293),(371,301),(398,285),(480,305)]:
 for k in range(28):
  a=i+R(-6,6);b=j+R(0,44)
  rect(a,b,R(1,8),1,mix(im.getpixel((a,b)),'ffc160',R(1,6)/10*(1-(b-j)/52)))
for i,j in [(308,257),(294,263),(328,275),(434,320),(451,315),(447,328)]:
 d.polygon([(i-6,j),(i,j-3),(i+6,j),(i,j+3)],'#3d7861');rect(i-3,j-1,5,1,'74a765');rect(i,j+1,3,1,'173350')
for x,z in [(-7,7),(-6,7),(-5,7),(-4,7)]:
 if (x,z,0) in blocks:extras.append((x,z,1,'reeds'))
lights=[]
for x,z,h,c in sorted([(*k,v) for k,v in blocks.items()]+extras,key=lambda a:(sum(a[:3]),a[2])):
 if c=='reeds':
  for t in [.1,.5,.9]:
   i,j=point(x+t,z+.65,h);k=R(8,19);rect(i,j-k,3,k,'3b7739');rect(i,j-k,1,k,'93b448')
   for n in range(1,k,6):rect(i,j-n,3,1,'619639')
 elif c=='wheat':
  for _ in range(11):
   i,j=point(x+R(1,9)/10,z+R(1,9)/10,h);k=R(4,8);rect(i,j-k,1,k,'a56828');rect(i,j-k,1,3,r.choice(['ffda68','f8b839','f59c32']))
 elif c=='lamp':
  tile(x+.36,z+.36,h,'beam',.28,.28,1.5);i,j=point(x+.5,z+.5,h+1.5);rect(i-3,j-8,7,9,'332638');rect(i-2,j-7,5,6,'ff9421');rect(i-1,j-6,3,4,'fff7a4');lights.append((i,j-4,18))
 elif c=='flower':
  for _ in range(3):
   i,j=point(x+R(1,9)/10,z+R(1,9)/10,h);rect(i,j-3,1,4,'365833');rect(i-1,j-5,3,3,r.choice(['ed5442','fff7b5']));rect(i,j-4,1,1,'ffbc4f')
 else:
  if all(k in blocks for k in [(x+1,z,h),(x,z+1,h),(x,z,h+1)]):continue
  tile(x,z,h,c)
  if c=='glass':lights.append((*point(x+.8,z+.8,h+.5),16))
for x,y,s in lights:glow(x,y,s,'ffad32',.4)
for x,y,size in [(521,118,5),(518,109,7),(521,100,8),(529,94,6),(542,94,4)]:
 for i in range(size):
  for j in range(size):im.putpixel((x+i,y+j),mix(im.getpixel((x+i,y+j)),'ffdfc8',size/24))
im.save('hero-scene.webp',lossless=True,method=6)