# Draws assets/hero.svg: a person on a tower, a sea of small orange creatures piling up to reach them.
import random
random.seed(5)
P=4; W,H=400,225
r=[]
def px(x,y,w,h,c,op=None):
    o=f' opacity="{op}"' if op else ''
    r.append(f'<rect x="{x*P}" y="{y*P}" width="{w*P}" height="{h*P}" fill="{c}"{o}/>')
def lerp(a,b,t): t=max(0,min(1,t)); return tuple(round(a[i]+(b[i]-a[i])*t) for i in range(3))
def hx(c): return '#%02x%02x%02x'%c
GY=170
top=(16,13,34); mid=(70,44,84); low=(232,160,102)
for y in range(GY):
    t=y/GY
    px(0,y,W,1,hx(lerp(top,mid,t/0.5) if t<0.5 else lerp(mid,low,(t-0.5)/0.5)))
# sun glow on horizon
for y in range(GY-40,GY):
    t=(y-(GY-40))/40
    px(0,y,W,1,"#ffcf8a",str(round(0.18*t*t,3)))
for _ in range(140):
    px(random.randrange(W),random.randrange(0,85),1,1,"#f3e9ff",random.choice(["0.25","0.5","0.85"]))
for y in range(GY,H):
    px(0,y,W,1,hx(lerp((60,40,58),(22,16,28),(y-GY)/(H-GY))))
# tower
tx,tw,tt=58,22,52
px(tx,tt,tw,GY-tt,"#3b2d42"); px(tx,tt,3,GY-tt,"#56435f"); px(tx+tw-3,tt,3,GY-tt,"#2a2030")
for y in range(tt+6,GY,5): px(tx,y,tw,1,"#33273a","0.6")
for y in range(tt+10,GY-8,16): px(tx+9,y,4,6,"#f5c76e","0.9")
px(tx-4,tt-4,tw+8,4,"#56435f")
for i in range(0,tw+8,5): px(tx-4+i,tt-8,3,4,"#56435f")
# person: hair, face, coat, raised arm, cape
hx0,hy0=tx+8,tt-30
SK="#f1c9a5"; HR="#2b1d1a"; CT="#e9e3f1"; CS="#c9c0d8"; PN="#5b5070"; BT="#2a2233"; CP="#a33c3c"
px(hx0-2,hy0+6,3,14,CP); px(hx0-3,hy0+12,1,9,CP)          # cape behind
px(hx0,hy0,5,2,HR); px(hx0,hy0+2,1,2,HR)                   # hair
px(hx0+1,hy0+2,4,4,SK); px(hx0+4,hy0+3,1,1,"#3a2a2a")      # face + eye
px(hx0+2,hy0+6,2,1,SK)                                      # neck
px(hx0,hy0+7,6,8,CT); px(hx0,hy0+7,1,8,CS)                 # coat
px(hx0+6,hy0+5,2,2,CT); px(hx0+7,hy0+2,2,3,CT); px(hx0+8,hy0,2,2,SK)  # raised arm + hand
px(hx0-1,hy0+8,1,5,CT); px(hx0-1,hy0+13,1,1,SK)            # other arm
px(hx0+1,hy0+15,2,7,PN); px(hx0+3,hy0+15,2,7,PN)           # legs
px(hx0+1,hy0+21,2,1,BT); px(hx0+3,hy0+21,3,1,BT)           # boots
# voice arcs
cx,cy=hx0+11,hy0+1
for k,rad in enumerate([5,10,15,20]):
    for dy in range(-rad,rad+1,2):
        x=cx+rad-round(dy*dy/(2*rad))
        px(x,cy+dy,1,1,"#ffe0b0",str(round(0.75-k*0.16,2)))
# creatures
def clawd(x,y,s,shade,outline=True):
    O=hx(lerp((217,119,87),(120,62,58),shade)); D=hx(lerp((182,95,67),(90,46,46),shade)); E="#160f1c"
    if outline: px(x-s-1,y-1,10*s+2,6*s+2,"#24151f","0.55")
    px(x,y,8*s,5*s,O); px(x,y+4*s,8*s,s,D); px(x,y,8*s,s,hx(lerp((240,150,112),(150,80,70),shade)))
    px(x-s,y+2*s,s,2*s,O); px(x+8*s,y+2*s,s,2*s,O)
    for lx in (1,3,4,6): px(x+lx*s,y+5*s,s,s,D)
    px(x+2*s,y+s,s,2*s,E); px(x+5*s,y+s,s,2*s,E)
items=[]
# far sea to the horizon (small, dim), then nearer rows
for _ in range(420):
    y=random.uniform(GY-2,H-4); x=random.uniform(84,W-4)
    items.append((y,int(x),1,0.6-0.6*(y-GY)/(H-GY)+0.15*random.random()))
# the pile: a mound against the tower, peaking just under the person
peak_y=tt+2; base_x=tx+tw+130
for _ in range(480):
    y=random.uniform(peak_y,GY+6)
    t=(y-peak_y)/(GY+6-peak_y)          # 0 at peak, 1 at base
    xmax=tx+tw+(base_x-(tx+tw))*(t**1.4)
    x=random.uniform(tx+tw-2,xmax+4)
    items.append((y,int(x),1,0.25*t+0.15*random.random()))
# climbers on the tower wall
for y in range(tt+8,GY-6,9):
    items.append((y,tx+tw-4+random.randrange(-2,2),1,0.2))
# big front row
for x in range(96,W-10,24): items.append((H-14+random.randrange(-3,3),x+random.randrange(-7,7),2,0.0))
for y,x,s,sh in sorted(items,key=lambda i:(i[2],i[0])):
    clawd(int(x),int(y)-6*s,s,max(0,min(1,sh)))
svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W*P} {H*P}" width="{W*P}" height="{H*P}" shape-rendering="crispEdges">'+''.join(r)+'</svg>'
open('assets/hero.svg','w').write(svg)
