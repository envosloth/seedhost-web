from PIL import Image, ImageDraw,ImageColor
from random import seed,randint as R,random as r,choice as pick
from math import sin,exp,cos
seed(318)
w,h=640,320
im=Image.new('RGB',(w,h));d=ImageDraw.Draw(im)
def rgb(c):return ImageColor.getrgb('#'+c) if isinstance(c,str) else c
def mix(a,b,f):return tuple(round(x+(y-x)*min(1,max(0,f))) for x,y in zip(rgb(a),rgb(b)))
def box(x,y,a,b,c):d.rectangle((int(x),int(y),int(x+a-1),int(y+b-1)),rgb(c))
def glow(x,y,radius,c,alpha):
 for i in range(max(0,x-radius),min(w,x+radius)):
  for j in range(max(0,y-radius),min(h,y+radius)):
   k=((i-x)**2+(j-y)**2)/radius**2
   if k<1: im.putpixel((i,j),mix(im.getpixel((i,j)),c,alpha*(1-k)**3))
def grad(stops,x):
 for (a,b),(e,f) in zip(stops,stops[1:]):
  if x<=e:return mix(b,f,(x-a)/(e-a))
 return rgb(stops[-1][1])
for y in range(h):box(0,y,w,1,grad([(0,'07141e'),(46,'0b2332'),(113,'236074'),(160,'75b8ad'),(192,'ffcd88'),(220,'316275'),(300,'081a20')],y))
# curtains of northern light
for x in range(w):
 y0=98-0.19*(x-260)+15*sin(x*.028)+3*sin(x*.085); f=(.8+.16*cos(x*.37)+.09*sin(x*1.1))*(.56+.4*cos(x*.046))
 for y in range(0,160):
  t=y-y0; k=exp(-((t/(7 if t>0 else 38))**2))*.37*f*(min(1,y/45));im.putpixel((x,y),mix(im.getpixel((x,y)),'48edac',k))
for _ in range(415):
 x,y=R(0,639),R(4,131);tone=mix(im.getpixel((x,y)),'e5fff4',r()**2*.97);box(x,y,1,1,tone)
 if r()<.055:
  box(x-1,y,3,1,tone);box(x,y-1,1,3,tone);box(x,y,1,1,'efffcd');glow(x,y,6,'94ffdb',.17)
glow(399,76,58,'b3ffe6',.19);glow(399,76,26,'dbffcf',.25)
for x in range(-13,14):
 for y in range(-13,14):
  if x*x+y*y<161 and (x-5)**2+(y+4)**2>113:box(399+x,76+y,1,1,'ffface' if y<7 else 'cefad0')
for _ in range(34):
 x,y=R(90,635),R(96,161);c=mix(im.getpixel((x,y)),'d5f5cf',r()*.25)
 for n in range(R(3,10)):box(x+R(-25,20),y+R(-2,2)*2,R(6,35),pick([1,2,3]),c)
# stepped ridges with broken light on the rock
for layer,peaks in enumerate([[(0,105),(266,107),(313,139),(363,93),(387,128),(403,117),(429,146),(492,93),(512,106),(551,65),(628,126),(640,100)],[(0,140),(250,90),(340,163),(385,135),(401,148),(443,115),(475,157),(543,109),(640,60)],[(0,100),(230,90),(364,181),(456,142),(509,165),(612,98),(640,104)]]):
 for (a,b),(e,f) in zip(peaks,peaks[1:]):
  for x in range(a,e):
   z=int(b+(f-b)*(x-a)/(e-a)+2*sin(x*.3)+2*sin(x*.15)+R(-1,1));c=['306275','1f4859','163d46'][layer]
   for y in range(z,212):
    light=(.09+sin((x+y*.45)*.34)*.055) if f>b else 0
    box(x,y,1,1,mix(c,'94d7b9',light+max(0,(y-z)/200)))
   if layer==0 and z<114:box(x,z,1,max(1,int((114-z)*(.5 if f>b else .16)*r())),'78a5aa' if f>b else '4a7786')
def pine(x,base,size,palette,side=1):
 top=base-size;u=max(1,int(size*.024));box(x-u//2,top,u, size,palette[0]);
 for i in range(7):
  cy=top+int(size*(.04+i*.113));rad=int(size*(.045+i*.021)*(.86+r()*.28));deep=max(1,int(size*.158));
  for j in range(deep):
   s=int(rad*(.23+.77*j/deep));lo=int(s*(.68+r()*.5));hi=int(s*(.68+r()*.5));box(x-lo,cy+j,lo+hi+1,1,palette[1 if j<deep*.7 else 0]);
   edge=x-lo if side==1 else x+hi
   if r()>.29:box(edge-(0 if side==1 else s//2),cy+j,max(1,s//2),1,palette[2 if j<deep*.71 else 1]);
   if size>32 and j>deep*.48:
    for q in [-1,1]:
     m=x+int(q*s*(.5+.6*r()));box(m,cy+j,R(1,1+size//48),R(1,1+size//25),pick(palette[:2]));
   if size>55 and r()<.45:box(edge,cy+j,2,1,palette[3])
for row,colors in enumerate([['21515c','22545c','2d5d63','44757a'],['133f48','15434a','1a4b50','326065'],['0e3039','10363c','133d42','235151']]):
 for x in range(0,w,3):
  y=int(186+row*10-abs(360-x)*.09+4*sin(x*.05+row));box(x,y,3,214-y,colors[0]);pine(x,y+2,R(5,18+row*4),colors)
for x in range(w):box(x,207,1,6,mix('0b2c34','417571',.3+.3*sin(x*.03)))
for x in [287,305,315,326,337,345,356,368,379,392,402,411,425,438,451,498,511,525,541,556,573,600,625]:
 size=R(28,62) if x<396 else R(69,120);pine(x,211,size,['09252b','0a3032','10403a','1c5049'],1 if x>400 else -1)
# shoreline
for x in range(371,640):
 top=int(201+max(0,413-x)*.39+4*cos(.09*x)+R(0,2));bot=int(221+3*cos(x*.13)+2*sin(x*.22));box(x,top,1,bot-top+1,'0a2021');box(x,top,1,R(2,7),'254534');box(x,bot,1,1,'386557')
for _ in range(350):
 x,y=R(398,639),R(200,219);box(x,y,R(2,7),R(1,3),pick(['102923','233231','152e2b','0a1b20','31433a']))
for x,s in [(410,87),(427,121),(518,95),(543,148),(564,112),(587,177),(620,124)]:pine(x,208,s,['071a20','092327','0c3731','20614a'])
# timber lodge
for y in range(113,72,-3):
 x=int(484+sin(y*.18)*3+(113-y)*.43)
 for i in range(3):
  u=x+R(-5,6);box(u,y,R(3,9),R(2,5),mix(im.getpixel((u,y)),'adc3bc',(y-71)*.006))
box(478,111,12,26,'382c31');box(477,109,14,4,'171e25')
for i in range(14):box(R(479,486),R(115,128),4,2,pick(['7e4c36','553a33']))
def wall(x,y,w,h):
 box(x,y,w,h,'241c20')
 for j in range(y,y+h,4):
  box(x,j,w,3,pick(['653821','824527','653524','754329']));
  for i in range(5):box(x+R(0,w-8),j+R(0,2),R(2,7),1,pick(['502622','a55724']))
 for i in [x,x+w-5]:box(i,y,5,h,'332326');box(i,y,1,h,'98532d')
def roof(x,y,width,half):
 for j in range(half):
  a=x-j;end=x+width+j;box(a,y+j,end-a,1,'14202a');
  if j%4==0:box(a,y+j,end-a,1,'2b4141');
  for n in range(width//3):box(R(x+j,x+width+j-1),y+j,R(1,4),1,pick(['1a2930','1d3136','243333','334443']))
  if j>6:box(a+6,y+j,2*j-11,1,pick(['462623','542b20','6b3920','49241b']))
  for q in [-1,1]:
   a=x+q*j;box(a-3,y+j,7,1,'18191e');box(a-1,y+j,3,1,'915134');box(a-1,y+j,1,1,'ffad4b' if q<0 else 'c37a35')
  if j%4==0:box(x-j-3,y+j,4,2,'456052')
 box(x+half-4,y+half,width+9,4,'161b21');box(x+half-3,y+half+4,width+6,1,'d48234')
def win(x,y,v,u):
 box(x-2,y-2,v+4,u+5,'24171a');box(x,y,v,u,'f49522');
 for i in range(u):box(x,y+i,v,1,mix('ffac28','fff899',i/u))
 box(x+v//2-1,y,2,u,'6c3117');box(x,y+u//2,v,1,'853f0f');box(x-3,y+u+1,v+6,2,'b86521');glow(x+v//2,y+u//2,23,'ff8914',.24)
wall(433,155,76,51);roof(455,119,39,33);win(449,141,12,13);win(486,163,11,17);win(447,169,14,17);box(468,159,4,44,'231f22');wall(477,181,46,25);roof(493,158,18,20);win(485,186,9,12);win(503,186,10,12);wall(418,178,34,27);roof(432,154,21,22);box(426,183,12,22,'241818');win(428,184,8,9)
for y in range(205,215,3):box(423-(y-205),y,18+(y-205)*2,2,'a15c32')
for x in range(454,530,9):box(x,195,3,15,'3f251f');box(x,195,3,2,'d89744')
box(454,199,77,2,'733d21');box(454,198,77,1,'bc7334');box(450,205,83,4,'2e2121');box(449,204,84,1,'d97b29')
for x in range(390,572):
 if 416<x<446 or (448<x<522 and r()<.59):continue
 y=R(202,212);box(x,y,R(2,5),R(2,6),pick(['264932','12291f','163d2b','374729','27462b']));box(x,y,2,1,pick(['7a8136','426339','467744']))
for x in range(361,424,12):box(x,210,3,14,'281f1d');box(x,210,3,1,'cc853b')
box(359,214,65,3,'623722');box(359,214,65,1,'dd8c40');box(359,217,65,2,'231d1c')
def lamp(x,y):
 box(x-2,y-2,5,6,'f98912');box(x-1,y-2,3,5,'fff69e');box(x-3,y-4,7,2,'251e1b');box(x-3,y+4,7,2,'381c0a');glow(x,y,19,'ff8412',.31);glow(x,y,7,'ffce24',.47)
for x,y in [(365,204),(418,191),(452,185),(477,166),(524,190),(391,207)]:
 if x==365 or x==391:box(x-1,y+4,3,9,'49291b')
 lamp(x,y)
# reflected landscape, wind breaks
for y in range(213,h):
 z=y-213
 for x in range(640):
  if y<224 and 359<x<639 and (x<424 or y<221+3*cos(x*.13)+2*sin(x*.22)):continue
  if x%R(4,12)==0 or x==0:k=R(-2,2)*(1+z//14);dy=R(-3,3)
  col=im.getpixel((min(639,max(0,x+k)),min(211,211-int(z*1.15)+dy)))
  im.putpixel((x,y),mix(col,'0c2b36',.27+z*.004))
for _ in range(1600):
 x,y=R(0,639),R(215,319)
 if x>350 and y<226:continue
 c=mix(im.getpixel((x,y)),pick(['79bcab','07212c','113a46']),r()*.43);box(x,y,R(1,13),1,c)
for x in [365,391,422,433,454,476,491,510,524]:
 for _ in range(29):
  y=R(225,277);box(x+R(-6,4),y,R(1,6),1,mix('173035','ffae39',r()*(280-y)/56))
for x,s in [(23,250),(175,173),(232,132),(253,174),(275,121),(288,94),(310,52),(633,244),(584,176),(603,133),(558,101)]:pine(x,R(233,254),s,['061316','071b1b','0c2b22','164331'],1 if x>410 else -1)
for x in range(w):
 y=int(307- max(0,390-x)*.54-max(0,x-489)*.58+sin(x*.06)*5+R(-3,2));box(x,y,1,h-y,'091717');
 for _ in range(6):
  v=y+R(-9,25);box(x,v,R(1,6),R(1,6),pick(['051317','0e2621','13352a','0b211e','071c1c']));
  if r()<.24:box(x,v,2,1,pick(['2a5332','326235','457935','4d8b4b']))
for _ in range(86):
 x,y=R(255,639),R(154,284)
 if 400<x<540 and y<249:continue
 glow(x,y,5,'c1ff3a',.21);box(x,y,pick([1,1,2]),1,pick(['f6fc72','caff75','89b644']))
im.save('hollow.png')
im.resize((1280,640),Image.Resampling.NEAREST).save('C:/Users/angel/AppData/Local/hermes/cache/scratch/valley.png')
