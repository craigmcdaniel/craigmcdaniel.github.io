"""Original procedural SVG wireframe illustration for the portfolio hero."""
import math, random
from pathlib import Path
out=Path(__file__).resolve().parents[1] / 'assets'
out.mkdir(parents=True, exist_ok=True)
a=[]
def add(s): a.append(s)
def path(d,stroke='#70e3dc',w=1,fill='none',opacity=1,extra=''):
    add(f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{w}" opacity="{opacity}" stroke-linecap="round" stroke-linejoin="round" {extra}/>')
def circ(x,y,r,c,o=1,fill='none',w=1):
    add(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r:.2f}" stroke="{c}" stroke-width="{w}" fill="{fill}" opacity="{o}"/>')
add('''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="620" viewBox="0 0 1200 620">
<defs>
 <linearGradient id="bg" x2="1" y2="1"><stop stop-color="#08121d"/><stop offset=".58" stop-color="#102736"/><stop offset="1" stop-color="#07121d"/></linearGradient>
 <radialGradient id="halo"><stop stop-color="#1c6471" stop-opacity=".65"/><stop offset=".65" stop-color="#124152" stop-opacity=".24"/><stop offset="1" stop-color="#08121d" stop-opacity="0"/></radialGradient>
 <linearGradient id="skin" x2=".85" y2="1"><stop stop-color="#1d4c59"/><stop offset=".5" stop-color="#102e3b"/><stop offset="1" stop-color="#0b1d2a"/></linearGradient>
 <linearGradient id="robe" x2=".4" y2="1"><stop stop-color="#1a4552"/><stop offset="1" stop-color="#091722"/></linearGradient>
 <filter id="glow" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="3"/></filter>
</defs>
<rect width="1200" height="620" fill="url(#bg)"/>
<ellipse cx="870" cy="285" rx="380" ry="330" fill="url(#halo)"/>''')
# Engineering grid fades into the dark left edge.
for x in range(420,1201,32): path(f'M{x} 0 V620','#408296',.55,opacity=.15)
for y in range(12,620,32): path(f'M420 {y} H1200','#408296',.55,opacity=.15)
for r in (174,194,220,249):
    circ(872,268,r,'#4fa4aa',.24 if r!=220 else .42,w=.8)
path('M620 268 H1125 M872 22 V519','#58a5ac',.8,opacity=.28)
rng=random.Random(6)
for i in range(90):
    x=rng.uniform(455,1195);y=rng.uniform(10,615)
    circ(x,y,rng.choice([.65,.8,1.25]),rng.choice(['#71d5ce','#b3a36c']),rng.uniform(.18,.65),fill='#4e9fa7',w=.3)
add('<g transform="translate(850 248) scale(1.12)">')
# Local coordinates of the silhouette.
left='M -94 -53 C -135 -57 -201 -92 -270 -112 C -242 -74 -207 -27 -171 -5 C -142 15 -118 23 -94 30 Z'
right='M 94 -53 C 135 -57 201 -92 270 -112 C 242 -74 207 -27 171 -5 C 142 15 118 23 94 30 Z'
face='M -108 -31 C -116 -68 -103 -107 -76 -132 C -48 -157 44 -164 78 -133 C 107 -110 119 -73 109 -29 L 99 27 C 98 68 81 107 50 126 C 23 145 -17 149 -47 130 C -78 113 -94 82 -99 49 Z'
robe='M -62 111 C -101 129 -167 144 -204 201 L -251 340 L 250 340 L 211 202 C 173 152 110 130 63 111 Z'
add('<defs>')
for name,d in [('earL',left),('earR',right),('face',face),('body',robe)]:
    add(f'<clipPath id="{name}"><path d="{d}"/></clipPath>')
add('</defs>')
# Robe and its triangular woven surface
path(robe,'#59bbc0',1.8,'url(#robe)')
add('<g clip-path="url(#body)">')
for y in range(118,350,12):
    for x in range(-260,265,14):
        def rp(x,y): return (x+7*math.sin(y/27+x/45),y+5*math.cos(x/21))
        p,q,r,s=rp(x,y),rp(x+14,y),rp(x,y+12),rp(x+14,y+12)
        path(f'M{p[0]:.1f} {p[1]:.1f} L{q[0]:.1f} {q[1]:.1f} L{s[0]:.1f} {s[1]:.1f} L{p[0]:.1f} {p[1]:.1f} L{r[0]:.1f} {r[1]:.1f}', '#45919c',.65,opacity=.55)
add('</g>')
for side in (-1,1):
    add(f'<g transform="scale({side} 1)">')
    for k in range(5):
        path(f'M {48+k*9} 125 C {88+k*12} 153 {95+k*17} 191 {124+k*22} 290', '#75d3cd',1.2,opacity=.65)
    path('M 47 119 C 76 148 79 181 107 232 C 123 261 148 290 167 329','#96d8cf',2,opacity=.8)
    add('</g>')
# The shorter, broad skull and long ears are characteristic of Yoda.
add('<g transform="scale(1.08 .86)">')
# Pointed ears: clipped cross-mesh and distinctive cartilage folds.
for name,shape,sign in [('earL',left,-1),('earR',right,1)]:
    path(shape,'#7ee7dd',2,'url(#skin)')
    add(f'<g clip-path="url(#{name})">')
    for j in range(-12,9):
        y=j*9
        path(f'M {sign*90} {y+10} Q {sign*190} {y-8} {sign*278} {y-100}', '#61b6b8',.75,opacity=.72)
    for j in range(0,29):
        x=94+j*6.5
        path(f'M{sign*x:.1f} -125 Q{sign*(x+13):.1f} -30 {sign*(x-8):.1f} 48', '#5aaeb2',.65,opacity=.68)
    for j in range(18):
        x=95+j*11
        path(f'M{sign*x} -100 L{sign*(x+24)} 32','#4b929e',.55,opacity=.55)
    add('</g>')
    add(f'<g transform="scale({sign} 1)">')
    path('M 105 -32 C 145 -43 200 -74 246 -94 C 207 -53 169 -13 125 7 C 139 -7 148 -21 159 -33 C 140 -22 124 -13 107 -9', '#9be6d9',1.9,opacity=.95)
    path('M 119 9 C 144 3 164 -12 174 -24 M 135 -26 Q 146 -38 162 -37', '#b8e8cf',1.4,opacity=.8)
    add('</g>')
# Face surface; wire lattice follows cheek, brow, bridge and socket relief.
path(face,'#69d3cb',5,'none',.55,'filter="url(#glow)"')
path(face,'#69d3cb',2,'url(#skin)')
add('<g clip-path="url(#face)">')
def gauss(x,y,cx,cy,sx,sy):
    return math.exp(-((x-cx)/sx)**2-((y-cy)/sy)**2)
def proj(x,y):
    z=18*max(0,1-(x/116)**2-((y+2)/167)**2)**.6
    z+=31*gauss(x,y,0,14,19,54)
    for cx in (-51,51):
        z+=15*gauss(x,y,cx,40,30,29)+13*gauss(x,y,cx,-54,41,16)-11*gauss(x,y,cx,-18,27,16)
    z+=9*gauss(x,y,0,101,49,22)
    return (x+.23*z,y-.25*z)
def coord(p): return f'{p[0]:.1f} {p[1]:.1f}'
step=8
for y in range(-163,153,step):
    for x in range(-128,129,step):
        p,q,r,s=[proj(xx,yy) for xx,yy in [(x,y),(x+step,y),(x,y+step),(x+step,y+step)]]
        bright=.35+.3*max(0,1-abs(x)/130)+.15*math.cos(y/28)
        path(f'M{coord(p)} L{coord(q)} L{coord(s)} L{coord(p)} L{coord(r)} L{coord(s)}', '#65c4c2',.6,opacity=round(bright,2))
add('</g>')
# Crown of forehead wrinkles
for k in range(7):
    y=-119+k*8; span=46+k*8
    path(f'M {-span} {y+8} C {-span*.5:.1f} {y-9} {span*.5:.1f} {y-10} {span} {y+7}', '#90d7ca',1.1,opacity=.72)
    path(f'M {-span+5} {y+11} Q 0 {y-4} {span-5} {y+10}', '#244d58',1.2,opacity=.9)
# Characteristic heavy brows, almond eyes and nested iris rings
for sign in (-1,1):
    add(f'<g transform="scale({sign} 1)">')
    path('M 12 -39 C 28 -62 61 -70 86 -43 C 66 -52 38 -51 14 -30', '#a0e3d2',2.2,'#173d48')
    for k in range(6):
        path(f'M {17+k*2} {-35-k*3} Q 48 {-61-k*2} {81-k*2} {-40-k*2}', '#78cfc3',.8,opacity=.9)
    path('M 18 -18 C 33 -36 62 -40 81 -22 C 65 -3 39 1 18 -18 Z', '#8ee1ce',2.4,'#102b36')
    circ(49,-19,14,'#a6e7ca',1,fill='#21525a',w=1.7)
    for r in (5,8,11): circ(49,-19,r,'#70c6b9',.85,w=.85)
    for j in range(16):
        an=j*math.tau/16
        x1=49+8*math.cos(an); y1=-19+8*math.sin(an)
        x2=49+13*math.cos(an); y2=-19+13*math.sin(an)
        path(f'M{x1:.1f} {y1:.1f} L{x2:.1f} {y2:.1f}', '#9ad2ad',.8)
    circ(49,-19,4,'#d4c489',1,fill='#08141c')
    path('M 20 -6 Q 47 16 80 -11 M 25 2 Q 49 22 78 -2 M 30 9 Q 52 27 75 6', '#79bfb6',1.1,opacity=.85)
    # Cheek furrows and temple contours
    for k in range(5):
        path(f'M {83+k*3} {-8+k*5} Q {94+k} {25+k*5} {61+k*4} {48+k*8}', '#64aaa9',1.1,opacity=.9)
    path('M 28 26 Q 57 19 77 31 Q 65 51 40 58 M 28 37 Q 50 47 59 70 M 34 44 Q 52 57 56 80', '#a0d9c4',1.7,opacity=.85)
    add('</g>')
# Broad, angular nose and nostrils
path('M -12 -39 C -11 -19 -15 -1 -27 16 C -39 27 -27 38 -14 39 Q 0 47 14 39 C 30 37 38 25 26 16 C 13 -1 12 -21 12 -39', '#95ded0',2.1,'#17404a')
for k in range(5):
    off=(k-2)*4
    path(f'M{off} -36 Q{off*1.2:.1f} 1 {off*2.7:.1f} 28','#67c2ba',.9,opacity=.85)
for sign in (-1,1):
    add(f'<g transform="scale({sign} 1)">')
    path('M 12 30 Q 19 21 25 29 Q 22 36 15 35', '#a3d8bc',1.3,'#0b222d')
    add('</g>')
# Mouth, lips, chin and fine carved age lines
path('M -40 74 Q -20 62 0 66 Q 21 63 40 75 Q 23 78 0 76 Q -25 81 -40 74 Z', '#95d0bd',1.6,'#16343e')
path('M -32 81 Q 0 93 32 80 M -26 88 Q 0 99 26 87 M -40 102 Q 0 114 39 101 M -29 114 Q 0 127 29 113', '#79bcb3',1.15,opacity=.85)
path('M -44 66 Q -36 59 -31 58 M 44 66 Q 36 59 31 58', '#9bd3bc',1.25)
# Fine wisps around the temples and crown
for sign in (-1,1):
    add(f'<g transform="scale({sign} 1)">')
    for k in range(9):
        path(f'M{77+k*3} {-120+k*2} Q{96+k*3} {-151+k*4} {108+k*4} {-130+k*5}', '#b0d4c6',.85,opacity=.75)
    for k in range(4):
        path(f'M{9+k*3} {-52-k*5} Q{5+k*2} -68 {14+k*3} -80', '#8ccdc0',1,opacity=.8)
    add('</g>')
# Soft highlight along outer rim
path(face,'#76e8d8',1.1,opacity=.8)
add('</g></g></svg>')
svg=''.join(a)
(out/'yoda-wireframe.svg').write_text(svg)
(out/'yoda-wireframe-mobile.svg').write_text(svg.replace('width="1200" height="620" viewBox="0 0 1200 620"','width="730" height="620" viewBox="470 0 730 620"',1))
