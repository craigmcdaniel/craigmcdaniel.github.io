"""Generate the Ozymandias stick-figure story. Requires Pillow and DejaVu Sans.
Usage: python generate.py [output-directory]
"""
import math, random, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

OUT = Path(sys.argv[1] if len(sys.argv)>1 else '.')
OUT.mkdir(parents=True, exist_ok=True)
W,H,S = 880,500,2
FONTDIR=Path('/usr/share/fonts/truetype/dejavu')
def font(name,size):
    try: return ImageFont.truetype(str(FONTDIR/name),int(size*S))
    except OSError: return ImageFont.load_default(size=int(size*S))
BOLD='DejaVuSans-Bold.ttf'
MONO='DejaVuSansMono.ttf'
fonts={n:font(BOLD,n) for n in (23,28,30)}
small=font(MONO,12)
INK='#19272b'; GOLD='#ebbd65'; LIGHT='#f7d99a'; TEAL='#77d5c6'
def clamp(x): return max(0,min(1,x))
def smooth(x):
    x=clamp(x); return x*x*(3-2*x)
def mix(a,b,t): return a+(b-a)*t
def rgb(c): return tuple(bytes.fromhex(c.lstrip('#')))
def blend(a,b,t): return tuple(round(mix(x,y,t)) for x,y in zip(rgb(a),rgb(b)))
def points(p): return [(round(x*S),round(y*S)) for x,y in p]
def poly(d,p,c): d.polygon(points(p),fill=c)
def line(d,p,c=INK,w=3):
    d.line(points(p),fill=c,width=max(1,round(w*S)),joint='curve')
    r=w*S/2
    for x,y in (points(p)[0],points(p)[-1]):
        d.ellipse((x-r,y-r,x+r,y+r),fill=c)
def ellipse(d,x,y,rx,ry,c,outline=None,w=1):
    d.ellipse(((x-rx)*S,(y-ry)*S,(x+rx)*S,(y+ry)*S),fill=c,outline=outline,width=w*S)
def rect(d,b,c,r=0,outline=None,w=1):
    d.rounded_rectangle(tuple(round(v*S) for v in b),radius=r*S,fill=c,outline=outline,width=w*S)
def label(d,x,y,t,f,c,anchor=None):
    d.text((x*S,y*S),t,font=f,fill=c,anchor=anchor)

# Fixed scenery with engraved desert contours and distant ruins.
bg=Image.new('RGB',(W*S,H*S)); d=ImageDraw.Draw(bg)
for y in range(H*S):
    t=y/(H*S)
    col=blend('#142b39','#df9a61',min(1,t/0.68)) if t<0.68 else blend('#df9a61','#aa6843',(t-.68)/.32)
    d.line((0,y,W*S,y),fill=col)
ellipse(d,693,118,64,64,'#eab76f')
ellipse(d,693,118,72,72,None,'#c28d59',1)
for r in (81,90):
    d.arc(((693-r)*S,(118-r)*S,(693+r)*S,(118+r)*S),194,343,fill='#bf8958',width=S)
poly(d,[(0,320),(90,268),(150,287),(255,246),(375,303),(492,270),(590,306),(740,248),(880,283),(880,370),(0,370)],'#a66c51')
poly(d,[(0,315),(102,294),(220,315),(345,287),(452,318),(566,295),(680,311),(788,278),(880,300),(880,390),(0,390)],'#bf8056')
# distant broken pillars
for x,y,h in [(52,314,43),(70,311,61),(92,308,34),(772,301,50),(794,296,32)]:
    poly(d,[(x,y),(x+10,y),(x+8,y-h),(x+3,y-h-3)],'#885d4a')
    line(d,[(x+1,y-h+7),(x+10,y-h+7)],'#9f7152',2)
poly(d,[(0,350),(130,335),(275,344),(420,333),(595,340),(743,330),(880,342),(880,500),(0,500)],'#cf925f')
line(d,[(0,350),(130,335),(275,344),(420,333),(595,340),(743,330),(880,342)],'#e2ad77',2)
rng=random.Random(21)
for i in range(150):
    x=rng.randrange(W); y=rng.randrange(353,498); length=rng.randrange(3,15)
    line(d,[(x,y),(x+length,y-1)],rng.choice(['#bb8053','#dfaa73','#c58756']),1)
for y in (421,446,477):
    line(d,[(0,y+3),(160,y),(325,y+2),(510,y-1),(700,y+2),(880,y)],'#bd8154',1)

def person(d,x,ground,pose='walk',phase=0,reach=None,hero=False,scale=1):
    # Coordinates relative to feet; direction is toward the altar.
    direction=-1 if hero else 1
    def P(a,b): return (x+direction*a*scale,ground+b*scale)
    def L(p,c,w): line(d,[P(a,b) for a,b in p],c,w*scale)
    step=math.sin(phase)*8 if pose=='walk' else 0
    head=(-1,-75)
    # light rim gives a clean ink silhouette
    limbs=[[(0,-59),(0,-30)],[(-0,-30),(-12-step,0)],[(0,-30),(12+step,0)]]
    if pose=='pray':
        arms=[[(0,-53),(15,-65),(17,-90)],[(0,-53),(-9,-73),(-4,-91)]]
    elif pose=='reach' and reach:
        tx,ty=reach
        # reach supplied in world coordinates
        ax,ay=P(0,-53)
        for off in (-4,4):
            hand=(tx+off,ty)
            line(d,[(ax,ay),((ax+hand[0])/2-5,(ay+hand[1])/2+8),hand],LIGHT,8*scale)
            line(d,[(ax,ay),((ax+hand[0])/2-5,(ay+hand[1])/2+8),hand],INK,5*scale)
        arms=[]
    else:
        arms=[[(0,-53),(-11-step,-42),(-16-step,-32)],[(0,-53),(11+step,-44),(15+step,-33)]]
    for a in limbs+arms: L(a,LIGHT,8);L(a,INK,5)
    hx,hy=P(*head)
    ellipse(d,hx,hy,15*scale,15*scale,LIGHT)
    ellipse(d,hx,hy,12*scale,12*scale,INK)
    if hero:
        # glasses and distinctive scarf
        for gx in (-5,5):
            xx,yy=P(gx,-76); ellipse(d,xx,yy,4*scale,4*scale,None,TEAL,2)
        L([(-1,-59),(-13,-55),(-23,-59)],'#226f69',4)
    else:
        poly(d,[P(-13,-86),P(-15,-96),P(-6,-91),P(0,-100),P(6,-91),P(14,-96),P(13,-86)],GOLD)
        L([(-13,-86),(13,-86)],INK,2)

# Individual masonry blocks, built bottom-up.
blocks=[]
for row,n in enumerate((3,3,2,2,2,1)):
    width=190-row*8
    if row==5: width=162
    x0=505-width/2
    for j in range(n):
        bw=width/n
        blocks.append(dict(x=x0+(j+.5)*bw,y=392-row*25-12,w=bw-2,h=23,row=row))
N=len(blocks)
BUILD=4.0; PRAY=1.25; FALL=1.85; WALK=1.8; HOLD=3.2
T=BUILD+PRAY+FALL+WALK+HOLD
FPS=12
def block(d,x,y,w,h,ang=0,row=0):
    a=math.radians(ang); co,si=math.cos(a),math.sin(a)
    def q(u,v): return (x+u*co-v*si,y+u*si+v*co)
    depth=7
    col=('#a35d38','#b36d40','#be7849','#c88853','#d49560','#e6ab71')[min(row,5)]
    poly(d,[q(-w/2,-h/2),q(-w/2+depth,-h/2-depth),q(w/2+depth,-h/2-depth),q(w/2,-h/2)],'#efbb80')
    poly(d,[q(w/2,-h/2),q(w/2+depth,-h/2-depth),q(w/2+depth,h/2-depth),q(w/2,h/2)],'#81452e')
    poly(d,[q(-w/2,-h/2),q(w/2,-h/2),q(w/2,h/2),q(-w/2,h/2)],col)
    line(d,[q(-w/2,-h/2),q(w/2,-h/2),q(w/2,h/2),q(-w/2,h/2),q(-w/2,-h/2)],'#71462e',1.5)
    if row==5 and abs(ang)<0.1:
        label(d,x,y-8,'TO GOD',small,'#573725','mt')
    else:
        line(d,[q(-w*.25,-2),q(-w*.12,3),q(w*.02,-2)],'#8e5032',1.5)

def frame(t):
    im=bg.copy(); d=ImageDraw.Draw(im)
    # scene card and progress ticks
    stage=0 if t<BUILD else 1 if t<BUILD+PRAY else 2 if t<BUILD+PRAY+FALL else 3
    names=('01  /  BUILD','02  /  DEVOTION','03  /  COLLAPSE','04  /  ARRIVAL')
    rect(d,(22,20,195,46),'#192d38',8)
    label(d,34,25,names[stage],small,TEAL)
    for i in range(4):
        rect(d,(207+i*19,30,220+i*19,34),GOLD if i<=stage else '#66746d',2)
    fallstart=BUILD+PRAY
    ft=min(FALL,max(0,t-fallstart))
    # soft ground shadows
    ellipse(d,510,405,133,12,'#ae7248')
    if stage==1:
        pulse=(math.sin(t*6)+1)/2
        for k in range(13):
            a=math.pi+math.pi*k/12
            r=34+7*pulse
            line(d,[(505+math.cos(a)*r,225+math.sin(a)*r),(505+math.cos(a)*(r+12),225+math.sin(a)*(r+12))],GOLD,2)
        ellipse(d,505,220,8,12,LIGHT)
    active=min(N-1,int(clamp(t/BUILD)*N))
    progress=clamp((t-active*BUILD/N)/(BUILD/N))
    drawblocks=[]
    for i,b in enumerate(blocks):
        if t<BUILD and i>active: continue
        x,y=b['x'],b['y']; ang=0
        if t<BUILD and i==active:
            u=smooth(progress)
            x=mix(263,x,u); y=mix(376,y,u)-math.sin(math.pi*u)*48
        if ft>0:
            delay=(5-b['row'])*.047 + (i%3)*.018
            age=max(0,ft-delay)
            vx=(b['x']-505)*.55 + math.sin(i*2.7)*42
            vx+= (i%2*2-1)*24
            x+=vx*min(age,1.25)
            target=392-(i%4)*8
            fall=175*age*age
            y=min(b['y']+fall,target)
            if b['y']+fall>target:
                hit=math.sqrt(max(0,target-b['y'])/175)
                y-=max(0,math.sin(min(1,(age-hit)*5)*math.pi))*7
            ang=(math.sin(i*5.3)*105+(35 if i%2 else -35))*min(1,age*1.7)
        drawblocks.append((x,y,b['w'],b['h'],ang,b['row']))
    for a in drawblocks: block(d,*a)
    # builder moves along the altar and raises arms in prayer
    if stage==0:
        bx=330+42*smooth(t/BUILD)
        reach=(mix(263,blocks[active]['x'],smooth(progress)),mix(376,blocks[active]['y'],smooth(progress))-math.sin(math.pi*smooth(progress))*48)
        person(d,bx,398,'reach',reach=reach)
    elif stage==1:
        person(d,355,398,'pray')
    elif stage==2:
        u=smooth(ft/FALL)
        person(d,mix(355,-45,u),398,'walk',phase=t*20)
    else:
        pass  # builder has left the scene
    if ft>0 and ft<1.5:
        for i in range(26):
            age=ft-.25-i%4*.035
            if age<0: continue
            a=i*2.4; x=505+math.cos(a)*age*(45+i*3); y=393-abs(math.sin(a))*age*37
            r=max(1,5*(1-age/1.3))
            ellipse(d,x,y,r,r*.6,'#d8a577')
    arrival=fallstart+FALL
    if t>=arrival:
        u=smooth((t-arrival)/WALK)
        x=mix(915,704,u)
        person(d,x,407,'walk' if u<.99 else 'stand',phase=t*18,hero=True,scale=1.12)
        if t>=arrival+WALK:
            # speech appears as a single readable final tableau
            rect(d,(300,150,851,257),'#172a35',15,TEAL,2)
            poly(d,[(690,256),(720,256),(706,307)],'#172a35')
            line(d,[(690,256),(706,307),(720,256)],TEAL,2)
            label(d,575,166,'Upon my works they did look,',fonts[28],'#fff1d0','mt')
            label(d,575,205,'fear they must.',fonts[30],'#fff1d0','mt')
    return im.resize((W,H),Image.Resampling.LANCZOS)

# One palette across the sequence prevents flashing and keeps file size manageable.
samples=[frame(t).resize((440,250)) for t in (0,2,4.5,6.2,8.5,10.5)]
sheet=Image.new('RGB',(880,750))
for i,im in enumerate(samples): sheet.paste(im,((i%2)*440,(i//2)*250))
palette=sheet.quantize(colors=192,method=Image.Quantize.MEDIANCUT)
frames=[]
count=round(T*FPS)
for i in range(count):
    frames.append(frame(i/FPS).quantize(palette=palette,dither=Image.Dither.NONE))
poster=frame(T-.3)
poster.save(OUT/'ozymandias-story-poster.png',optimize=True)
# GIF durations use 10 ms units; longer final hold is part of the story.
durations=[80 if i%3 else 90 for i in range(count)]
frames[0].save(OUT/'ozymandias-story.gif',save_all=True,append_images=frames[1:],duration=durations,loop=0,optimize=True,disposal=1)
print(f'{count} frames; {W}x{H}; output {OUT}')
