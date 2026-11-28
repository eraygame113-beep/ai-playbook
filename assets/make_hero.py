import random
random.seed(11)
P=5; W,H=320,180
r=[]
def px(x,y,w,h,c,op=None):
    o=f' opacity="{op}"' if op else ''
    r.append(f'<rect x="{x*P}" y="{y*P}" width="{w*P}" height="{h*P}" fill="{c}"{o}/>')
def lerp(a,b,t): return tuple(round(a[i]+(b[i]-a[i])*t) for i in range(3))
def hx(c): return '#%02x%02x%02x'%c
GY=118
top=(20,16,40); mid=(74,47,87); low=(222,150,98)
for y in range(GY):
    t=y/GY
    c=lerp(top,mid,t/0.55) if t<0.55 else lerp(mid,low,(t-0.55)/0.45)
    px(0,y,W,1,hx(c))
for _ in range(90):
    px(random.randrange(W),random.randrange(0,60),1,1,"#f3e9ff",random.choice(["0.3","0.55","0.85"]))
# ground gradient
for y in range(GY,H):
    t=(y-GY)/(H-GY); px(0,y,W,1,hx(lerp((58,40,58),(26,19,30),t)))
px(0,GY,W,1,"#6a4a5c")
# tower
tx,tw,tt=52,16,40
px(tx,tt,tw,GY-tt,"#3f3045"); px(tx,tt,2,GY-tt,"#55425c"); px(tx+tw-2,tt,2,GY-tt,"#2e2233")
for y in range(tt+8,GY-6,12): px(tx+7,y,2,4,"#f5c76e","0.9")
px(tx-3,tt-3,tw+6,3,"#55425c")
for i in range(0,tw+6,4): px(tx-3+i,tt-6,2,3,"#55425c")
# human, larger, arms open toward crowd
h0x,h0y=tx+6,tt-22
S="#efe7f5"; K="#f0cfb0"; L="#9b8fb5"
px(h0x+1,h0y,3,3,K)                 # head
px(h0x,h0y+3,5,7,S)                 # torso/coat
px(h0x+5,h0y+1,1,1,S);px(h0x+6,h0y,1,1,S);px(h0x+5,h0y+2,1,2,S)  # raised right arm
px(h0x-1,h0y+4,1,3,S)               # left arm
px(h0x+1,h0y+10,1,6,L); px(h0x+3,h0y+10,1,6,L)  # legs
# voice arcs
cx,cy=h0x+8,h0y+3
for k,rad in enumerate([4,8,12,16]):
    for dy in range(-rad,rad+1):
        x=cx+rad-round(abs(dy)*abs(dy)/(2*rad))
        if abs(dy)%2==0: px(x,cy+dy,1,1,"#ffd9a8",str(round(0.8-k*0.17,2)))
# crowd with depth: back rows smaller
O="#d97757"; Od="#b65f43"; E="#1a1220"
def clawd(x,y,s):
    px(x,y,8*s,5*s,O); px(x,y+4*s,8*s,s,Od)
    px(x-s,y+2*s,s,2*s,O); px(x+8*s,y+2*s,s,2*s,O)
    for lx in (1,3,4,6): px(x+lx*s,y+5*s,s,s,Od)
    px(x+2*s,y+s,s,2*s,E); px(x+5*s,y+s,s,2*s,E)
rows=[(GY+3,1,100,316,13),(GY+11,1,92,316,12),(GY+24,2,84,312,21),(GY+41,2,76,312,22),(GY+60,3,96,300,31)]
for y,s,x0,x1,step in rows:
    x=x0+random.randrange(0,step)
    while x<x1-8*s:
        clawd(x,y-6*s+random.randrange(0,2),s); x+=step+random.randrange(-2,4)
svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W*P} {H*P}" width="{W*P}" height="{H*P}" shape-rendering="crispEdges">'+''.join(r)+'</svg>'
open('assets/hero.svg','w').write(svg)
