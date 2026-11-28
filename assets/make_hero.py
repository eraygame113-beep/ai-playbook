# Draws assets/hero.svg: a person on a tower calls out while a sea of orange creatures piles up to reach them.
import random, math
random.seed(3)
W,H=1600,900; GY=690
out=[]
def a(s): out.append(s)
a(f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 {W} {H}" width="{W}" height="{H}">')
a('''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0f0c22"/><stop offset=".45" stop-color="#3b2552"/><stop offset=".78" stop-color="#a65a5e"/><stop offset="1" stop-color="#f0a865"/></linearGradient>
<radialGradient id="sun" cx=".78" cy="1" r=".45"><stop offset="0" stop-color="#ffd59a" stop-opacity=".55"/><stop offset="1" stop-color="#ffd59a" stop-opacity="0"/></radialGradient>
<linearGradient id="gnd" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3c2838"/><stop offset="1" stop-color="#120c16"/></linearGradient>
<linearGradient id="twr" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#5a4562"/><stop offset=".35" stop-color="#43334b"/><stop offset="1" stop-color="#241a2a"/></linearGradient>
<pattern id="brick" width="24" height="14" patternUnits="userSpaceOnUse"><path d="M0 13.5H24M12 0V7M0 7H24M0 7V14" stroke="#1c1420" stroke-opacity=".45" stroke-width="1" fill="none"/></pattern>
<linearGradient id="coat" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#bfb6cf"/></linearGradient>
<linearGradient id="cape" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#c2413f"/><stop offset="1" stop-color="#6e1f2a"/></linearGradient>
<radialGradient id="haze" cx="1250" cy="700" r="700" gradientUnits="userSpaceOnUse" gradientTransform="translate(0 700) scale(1 .28) translate(0 -700)"><stop offset="0" stop-color="#ffc27e" stop-opacity=".7"/><stop offset=".5" stop-color="#e98d64" stop-opacity=".28"/><stop offset="1" stop-color="#e98d64" stop-opacity="0"/></radialGradient>
<radialGradient id="warm" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#ffd38a" stop-opacity=".55"/><stop offset="1" stop-color="#ffb060" stop-opacity="0"/></radialGradient>
<radialGradient id="halo" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#fff0c8" stop-opacity=".5"/><stop offset=".4" stop-color="#ffd9a0" stop-opacity=".18"/><stop offset="1" stop-color="#ffd9a0" stop-opacity="0"/></radialGradient>
<radialGradient id="moonhalo" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#efe4ff" stop-opacity=".22"/><stop offset="1" stop-color="#efe4ff" stop-opacity="0"/></radialGradient>
<radialGradient id="vig" cx=".5" cy=".45" r=".75"><stop offset=".55" stop-color="#05030a" stop-opacity="0"/><stop offset="1" stop-color="#05030a" stop-opacity=".6"/></radialGradient>
<filter id="soft" x="-20%" y="-50%" width="140%" height="200%"><feGaussianBlur stdDeviation="6"/></filter>
<filter id="glow"><feGaussianBlur stdDeviation="3"/></filter>
''')
# creature symbols: three light levels x two poses (arms out, arms up)
tones=[("#f6a27c","#d9714f","#a9503a"),("#d98263","#b65e45","#83402f"),("#9b5a4d","#7c4439","#57302a")]
for ti,(hi,mid,lo) in enumerate(tones):
    a(f'<linearGradient id="g{ti}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{hi}"/><stop offset=".55" stop-color="{mid}"/><stop offset="1" stop-color="{lo}"/></linearGradient>')
    for pose,rim in ((0,0),(1,0),(0,1),(1,1)):
        arms = ('<rect x="-25" y="-6" width="6" height="8" rx="3"/><rect x="19" y="-6" width="6" height="8" rx="3"/>' if pose==0
                else '<rect x="-23" y="-22" width="6" height="14" rx="3"/><rect x="17" y="-22" width="6" height="14" rx="3"/>')
        a(f'''<g id="c{ti}{pose}{rim}">
 <ellipse cx="0" cy="17" rx="20" ry="3" fill="#000" opacity=".25"/>
 <g fill="url(#g{ti})" stroke="#20121a" stroke-width="2" stroke-linejoin="round">{arms}
  <rect x="-15" y="6" width="5" height="9" rx="2.5"/><rect x="-6" y="6" width="5" height="9" rx="2.5"/><rect x="1" y="6" width="5" height="9" rx="2.5"/><rect x="10" y="6" width="5" height="9" rx="2.5"/>
  <rect x="-20" y="-14" width="40" height="24" rx="8"/></g>
 <rect x="-17" y="-12" width="34" height="4" rx="2" fill="#fff" opacity=".18"/>
 {'<rect x="13" y="-13" width="6" height="22" rx="3" fill="#ffcf8a" opacity=".75"/><rect x="-19" y="8" width="38" height="2" rx="1" fill="#ffcf8a" opacity=".25"/>' if rim else ''}
 <rect x="-10" y="-8" width="5" height="10" rx="2.5" fill="#140c14"/><rect x="5" y="-8" width="5" height="10" rx="2.5" fill="#140c14"/>
 <rect x="-9" y="-7" width="2" height="2" fill="#fff" opacity=".7"/><rect x="6" y="-7" width="2" height="2" fill="#fff" opacity=".7"/>
</g>''')
a('</defs>')
a(f'<rect width="{W}" height="{GY}" fill="url(#sky)"/><rect width="{W}" height="{GY}" fill="url(#sun)"/>')
for _ in range(220):
    x=random.uniform(0,W); y=random.uniform(0,GY*0.55); r=random.choice([.6,.9,1.3,1.8])
    a(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="#f4ecff" opacity="{random.uniform(.25,.9):.2f}"/>')
a('<circle cx="1325" cy="140" r="120" fill="url(#moonhalo)"/>')
a(f'<circle cx="1330" cy="140" r="34" fill="#f7efe0" opacity=".9"/><circle cx="1318" cy="132" r="34" fill="#2a1d3f" opacity=".85"/>')
a(f'<rect y="{GY}" width="{W}" height="{H-GY}" fill="url(#gnd)"/>')
# stunt biplane flying in toward the tower, a creature at the controls and more on the wings
a('<path d="M1185 318 C1300 330 1380 380 1460 372 S1580 400 1640 430" fill="none" stroke="#fff4e6" stroke-width="16" stroke-linecap="round" opacity=".22" filter="url(#soft)"/>')
for i,(sx,sy,sr) in enumerate([(1215,322,9),(1262,332,11),(1318,352,13),(1380,372,14),(1445,374,15),(1510,388,16),(1575,410,17)]):
    a(f'<circle cx="{sx}" cy="{sy}" r="{sr}" fill="#fff4e6" opacity="{.2-i*.02:.3f}" filter="url(#soft)"/>')
a('''<g transform="translate(1060,322) rotate(7) scale(1.2)">
 <defs>
  <linearGradient id="fus" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff9ec"/><stop offset=".55" stop-color="#eadfca"/><stop offset="1" stop-color="#bfae96"/></linearGradient>
  <linearGradient id="wng" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#de5450"/><stop offset=".6" stop-color="#b8383a"/><stop offset="1" stop-color="#7e2229"/></linearGradient>
  <linearGradient id="cowl" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8a7a96"/><stop offset=".45" stop-color="#4a3d55"/><stop offset="1" stop-color="#1e1624"/></linearGradient>
  <linearGradient id="helm" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9a6a44"/><stop offset="1" stop-color="#5a3622"/></linearGradient>
 </defs>
 <ellipse cx="104" cy="-3" rx="20" ry="4.5" fill="#7e2229"/>
 <line x1="-56" y1="12" x2="-52" y2="34" stroke="#2a1d2e" stroke-width="3"/><line x1="-30" y1="12" x2="-48" y2="34" stroke="#2a1d2e" stroke-width="3"/><line x1="-58" y1="34" x2="-42" y2="34" stroke="#2a1d2e" stroke-width="2.4"/>
 <circle cx="-50" cy="38" r="8.5" fill="#1e1624"/><circle cx="-50" cy="38" r="5.5" fill="#4a3d55"/><circle cx="-50" cy="38" r="2.2" fill="#c9bfd4"/><path d="M-57 42 A8.5 8.5 0 0 0 -43 42" stroke="#ffcf8a" stroke-width="1.4" fill="none" opacity=".6"/>
 <path d="M114 2 L120 10" stroke="#2a1d2e" stroke-width="2"/><circle cx="121" cy="11" r="2.6" fill="#1e1624"/>
 <rect x="-78" y="10" width="124" height="12" rx="6" fill="url(#wng)"/><line x1="-70" y1="11" x2="-71" y2="21" stroke="#6e1c24" stroke-width=".8" opacity=".4"/><line x1="-57" y1="11" x2="-58" y2="21" stroke="#6e1c24" stroke-width=".8" opacity=".4"/><line x1="-44" y1="11" x2="-45" y2="21" stroke="#6e1c24" stroke-width=".8" opacity=".4"/><line x1="-31" y1="11" x2="-32" y2="21" stroke="#6e1c24" stroke-width=".8" opacity=".4"/><line x1="-18" y1="11" x2="-19" y2="21" stroke="#6e1c24" stroke-width=".8" opacity=".4"/><line x1="-5" y1="11" x2="-6" y2="21" stroke="#6e1c24" stroke-width=".8" opacity=".4"/><line x1="8" y1="11" x2="7" y2="21" stroke="#6e1c24" stroke-width=".8" opacity=".4"/><line x1="21" y1="11" x2="20" y2="21" stroke="#6e1c24" stroke-width=".8" opacity=".4"/><line x1="34" y1="11" x2="33" y2="21" stroke="#6e1c24" stroke-width=".8" opacity=".4"/><rect x="-76" y="19" width="120" height="3" rx="1.5" fill="#ffcf8a" opacity=".6"/>
 <path d="M-96 -12 Q-104 0 -96 13 L58 10 L118 1 L118 -9 L58 -17 Z" fill="url(#fus)" stroke="#6a5a4c" stroke-width=".8"/>
 <line x1="-62" y1="-14" x2="-62" y2="11" stroke="#a89880" stroke-width=".8" opacity=".6"/><line x1="-34" y1="-14" x2="-34" y2="11" stroke="#a89880" stroke-width=".8" opacity=".6"/><line x1="18" y1="-14" x2="18" y2="11" stroke="#a89880" stroke-width=".8" opacity=".6"/><line x1="52" y1="-14" x2="52" y2="11" stroke="#a89880" stroke-width=".8" opacity=".6"/><line x1="84" y1="-14" x2="84" y2="11" stroke="#a89880" stroke-width=".8" opacity=".6"/>
 <path d="M-92 -3 L116 -6 L116 -2 L-92 2 Z" fill="#c2413f"/><path d="M-92 3.4 L116 -0.6 L116 0.6 L-92 4.6 Z" fill="#f2a23a"/>
 <circle cx="-80" cy="-8.2" r=".9" fill="#8a7464"/><circle cx="-71" cy="-8.1" r=".9" fill="#8a7464"/><circle cx="-62" cy="-7.9" r=".9" fill="#8a7464"/><circle cx="-53" cy="-7.8" r=".9" fill="#8a7464"/><circle cx="-44" cy="-7.7" r=".9" fill="#8a7464"/><circle cx="-35" cy="-7.6" r=".9" fill="#8a7464"/><circle cx="-26" cy="-7.5" r=".9" fill="#8a7464"/><circle cx="-17" cy="-7.4" r=".9" fill="#8a7464"/><circle cx="-8" cy="-7.3" r=".9" fill="#8a7464"/><circle cx="1" cy="-7.2" r=".9" fill="#8a7464"/><circle cx="10" cy="-7.1" r=".9" fill="#8a7464"/><circle cx="19" cy="-7.0" r=".9" fill="#8a7464"/><circle cx="28" cy="-6.9" r=".9" fill="#8a7464"/><circle cx="37" cy="-6.8" r=".9" fill="#8a7464"/><circle cx="46" cy="-6.6" r=".9" fill="#8a7464"/><circle cx="55" cy="-6.5" r=".9" fill="#8a7464"/><circle cx="64" cy="-6.4" r=".9" fill="#8a7464"/><circle cx="73" cy="-6.3" r=".9" fill="#8a7464"/><circle cx="82" cy="-6.2" r=".9" fill="#8a7464"/><circle cx="91" cy="-6.1" r=".9" fill="#8a7464"/>
 <circle cx="72" cy="-3" r="7" fill="#fff9ec" stroke="#c2413f" stroke-width="2.4"/><circle cx="72" cy="-3" r="3" fill="#f2a23a"/>
 <path d="M-96 11 L58 9 L118 1 L118 4 L58 13 L-94 15 Z" fill="#ffcf8a" opacity=".5"/>
 <path d="M98 -9 L114 -42 Q120 -46 127 -42 L119 -5 Z" fill="#c2413f" stroke="#6e1c24" stroke-width=".8"/>
 <path d="M106 -26 L124 -26 L122 -18 L104 -18 Z" fill="#fff9ec" opacity=".9"/><line x1="112" y1="-38" x2="110" y2="-6" stroke="#6e1c24" stroke-width=".8" opacity=".7"/>
 <ellipse cx="108" cy="-1" rx="17" ry="4" fill="url(#wng)"/><line x1="98" y1="-1" x2="124" y2="-1" stroke="#6e1c24" stroke-width=".7" opacity=".6"/>
 <path d="M-108 -15 Q-112 0 -108 15 L-90 13 L-90 -14 Z" fill="url(#cowl)"/>
 <rect x="-104" y="-19" width="5" height="6" rx="1.5" fill="#6a5a74"/><rect x="-97" y="-20" width="5" height="7" rx="1.5" fill="#5a4c64"/><rect x="-104" y="13" width="5" height="5" rx="1.5" fill="#3a2d44"/>
 <path d="M-90 9 L-70 12 L-70 15 L-90 13 Z" fill="#3a2d40"/><circle cx="-68" cy="14" r="2.5" fill="#cfc2d8" opacity=".5"/><circle cx="-60" cy="16" r="3.5" fill="#cfc2d8" opacity=".3"/><circle cx="-50" cy="18" r="4.5" fill="#cfc2d8" opacity=".15"/>
 <path d="M-108 -7 Q-122 0 -108 7 Z" fill="#c9bfd4"/>
 <ellipse cx="-113" cy="0" rx="4" ry="36" fill="#efe8f6" opacity=".22"/><path d="M-114 -35 Q-110 -18 -113 0 Q-116 18 -112 35" stroke="#efe8f6" stroke-width="2" fill="none" opacity=".35"/>
 <line x1="-40" y1="-14" x2="-30" y2="-42" stroke="#2a1d2e" stroke-width="2.2"/><line x1="-14" y1="-16" x2="-30" y2="-42" stroke="#2a1d2e" stroke-width="2.2"/>
 <line x1="-62" y1="-42" x2="-62" y2="11" stroke="#2a1d2e" stroke-width="3"/><line x1="28" y1="-42" x2="28" y2="11" stroke="#2a1d2e" stroke-width="3"/>
 <line x1="-62" y1="-42" x2="28" y2="11" stroke="#2a1d2e" stroke-width="1" opacity=".7"/><line x1="28" y1="-42" x2="-62" y2="11" stroke="#2a1d2e" stroke-width="1" opacity=".7"/>
 <path d="M8 -26 C30 -30 46 -16 66 -24 C54 -12 34 -18 12 -18 Z" fill="#c2413f"/>
 <g transform="translate(0,-5)">
 <use xlink:href="#c011" transform="translate(-2,-22) scale(.62)"/>
 <path d="M-15 -26 Q-15 -39 -2 -39 Q11 -39 11 -26 L11 -19 Q8 -18 7 -22 L7 -26 L-11 -26 L-11 -22 Q-12 -18 -15 -19 Z" fill="url(#helm)" stroke="#2a1a14" stroke-width="1"/>
 <path d="M-13 -33 Q-2 -37 9 -33" stroke="#c89a6a" stroke-width="1.2" fill="none" opacity=".7"/>
 <rect x="-14" y="-33.5" width="24" height="2.6" rx="1.3" fill="#3a2a22"/>
 <circle cx="-6.6" cy="-32.5" r="3.4" fill="#9fd2e8" stroke="#c9b48a" stroke-width="1.3"/><circle cx="2.6" cy="-32.5" r="3.4" fill="#9fd2e8" stroke="#c9b48a" stroke-width="1.3"/>
 <circle cx="-7.6" cy="-33.5" r="1" fill="#fff" opacity=".8"/><circle cx="1.6" cy="-33.5" r="1" fill="#fff" opacity=".8"/>
 </g>
 <path d="M-26 -14 Q-24 -24 -12 -22 L-12 -14 Z" fill="#9fd2e8" opacity=".5" stroke="#3a2d40" stroke-width="1"/>
 <path d="M-30 -13 Q0 -19 22 -13" stroke="#3a2a22" stroke-width="2.5" fill="none" stroke-linecap="round"/>
 <rect x="-86" y="-54" width="136" height="14" rx="7" fill="url(#wng)"/><line x1="-78" y1="-53" x2="-79" y2="-41" stroke="#7a1f28" stroke-width=".8" opacity=".45"/><line x1="-65" y1="-53" x2="-66" y2="-41" stroke="#7a1f28" stroke-width=".8" opacity=".45"/><line x1="-52" y1="-53" x2="-53" y2="-41" stroke="#7a1f28" stroke-width=".8" opacity=".45"/><line x1="-39" y1="-53" x2="-40" y2="-41" stroke="#7a1f28" stroke-width=".8" opacity=".45"/><line x1="-26" y1="-53" x2="-27" y2="-41" stroke="#7a1f28" stroke-width=".8" opacity=".45"/><line x1="-13" y1="-53" x2="-14" y2="-41" stroke="#7a1f28" stroke-width=".8" opacity=".45"/><line x1="0" y1="-53" x2="-1" y2="-41" stroke="#7a1f28" stroke-width=".8" opacity=".45"/><line x1="13" y1="-53" x2="12" y2="-41" stroke="#7a1f28" stroke-width=".8" opacity=".45"/><line x1="26" y1="-53" x2="25" y2="-41" stroke="#7a1f28" stroke-width=".8" opacity=".45"/><line x1="39" y1="-53" x2="38" y2="-41" stroke="#7a1f28" stroke-width=".8" opacity=".45"/><rect x="-84" y="-54" width="132" height="3" rx="1.5" fill="#fff" opacity=".22"/><rect x="-84" y="-43" width="132" height="3" rx="1.5" fill="#ffcf8a" opacity=".55"/>
 <line x1="20" y1="-41" x2="46" y2="-41" stroke="#6e1c24" stroke-width="1" opacity=".7"/>
 <use xlink:href="#c011" transform="translate(-62,-68) rotate(-6) scale(.52)"/>
 <use xlink:href="#c011" transform="translate(-20,-68) rotate(4) scale(.52)"/>
 <use xlink:href="#c011" transform="translate(22,-68) rotate(-3) scale(.52)"/>

</g>''')
# tower
tx,tw,tt=230,96,220
a(f'<rect x="{tx}" y="{tt}" width="{tw}" height="{GY-tt+4}" fill="url(#twr)"/><rect x="{tx}" y="{tt}" width="{tw}" height="{GY-tt+4}" fill="url(#brick)"/>')
for y in range(tt+50,GY-40,85):
    a(f'<rect x="{tx+40}" y="{y}" width="16" height="26" rx="8" fill="#ffcf7a" filter="url(#glow)" opacity=".8"/><rect x="{tx+42}" y="{y+2}" width="12" height="22" rx="6" fill="#ffe2a0"/>')
a(f'<rect x="{tx-16}" y="{tt-14}" width="{tw+32}" height="16" fill="#5d4866"/>')
for i in range(6): a(f'<rect x="{tx-16+i*23}" y="{tt-34}" width="14" height="22" fill="#5d4866"/>')
# person
px_,py=tx+44,tt-14
a(f'<circle cx="{px_+6}" cy="{py-50}" r="130" fill="url(#halo)"/>')
a(f'''<g transform="translate({px_},{py})">
 <path d="M-6 -62 C-30 -50 -44 -20 -52 6 L-4 0 Z" fill="url(#cape)"/>
 <rect x="-5" y="-22" width="7" height="24" fill="#3e3550"/><rect x="5" y="-22" width="7" height="24" fill="#4a4060"/>
 <rect x="-7" y="-2" width="10" height="4" rx="1" fill="#1d1724"/><rect x="4" y="-2" width="11" height="4" rx="1" fill="#1d1724"/>
 <path d="M-9 -64 L15 -64 L17 -20 L-11 -20 Z" fill="url(#coat)"/>
 <path d="M13 -60 L30 -86 L36 -82 L19 -56 Z" fill="url(#coat)"/><circle cx="34" cy="-88" r="4.5" fill="#efc39e"/>
 <path d="M-9 -60 L-16 -34 L-11 -33 L-4 -56 Z" fill="#d9d2e4"/>
 <rect x="-1" y="-70" width="8" height="7" fill="#e2b48f"/>
 <rect x="-6" y="-88" width="18" height="19" rx="6" fill="#efc39e"/>
 <path d="M-7 -82 C-8 -94 12 -96 13 -84 L13 -86 C8 -90 0 -88 -3 -80 Z" fill="#2a1c18"/>
 <rect x="8" y="-81" width="2" height="3" fill="#2a1c18"/>
</g>''')
bx,by=px_+70,py-190
a(f'''<g filter="url(#glow)" opacity=".35"><rect x="{bx-4}" y="{by-4}" width="388" height="84" rx="40" fill="#ffe2b4"/></g>
<rect x="{bx}" y="{by}" width="380" height="76" rx="38" fill="#fff8ee"/>
<path d="M{bx+40} {by+70} L{bx-18} {by+112} L{bx+78} {by+74} Z" fill="#fff8ee"/>
<text x="{bx+190}" y="{by+49}" text-anchor="middle" font-family="Helvetica Neue, Helvetica, Arial, sans-serif" font-size="26" font-weight="700" fill="#2a1a2e">I only asked one question!</text>''')
# creatures: placement
items=[]
peak=(tx+tw-6,tt+4); base_r=tx+tw+640
def inside_pile(x,y):
    if y<peak[1] or y>GY+10: return False
    t=(y-peak[1])/(GY+10-peak[1])
    if tx+tw-12 < x < tx+tw+(base_r-tx-tw)*(t**1.25)+20: return True
    return tx-(tx+40)*(t**1.9) < x < tx+14 and t>0.25
step=27
for gy in range(int(peak[1]),GY+14,int(step*0.62)):
    for gx in range(-30,base_r+40,int(step*0.92)):
        x=gx+random.uniform(-7,7); y=gy+random.uniform(-5,5)
        if inside_pile(x,y):
            t=(y-peak[1])/(GY-peak[1])
            shade = x<tx+10
            items.append((y,x,0.62+0.12*random.random(),random.uniform(-28,28),random.choice([0,1,1]), (1 if random.random()<0.6 else 2) if shade else (0 if random.random()<0.5 else 1), 0 if shade else 1))
# climbers on the tower wall
for y in range(tt+30,GY-20,34):
    items.append((y,tx+tw-10+random.uniform(-4,4),0.6,random.uniform(-80,-60),1,0,1))
# the sea to the horizon and the foreground
y=GY-8.0; row=0
while y<H+30:
    sc=0.32+(max(0,y-GY)/(H-GY))**1.3*1.0
    for x in range(int(base_r-160 if row<5 else -20),W+40,int(44*sc*1.05)):
        xx=x+random.uniform(-10,10)
        if not inside_pile(xx,y):
            tone=2 if row<4 else (1 if row<10 else 0)
            items.append((y+random.uniform(-2,2),xx,sc,random.uniform(-10,10),random.choice([0,0,1]),tone,1 if row<14 else 0))
    y+=max(6.5,sc*20); row+=1
for y,x,s,rot,pose,tone,rim in sorted(items,key=lambda i:i[0]):
    a(f'<use xlink:href="#c{tone}{pose}{rim}" transform="translate({x:.1f},{y:.1f}) rotate({rot:.0f}) scale({s:.2f})"/>')
a(f'<rect width="{W}" height="{H}" fill="url(#haze)"/>')
for y in range(tt+50,GY-40,85):
    a(f'<circle cx="{tx+48}" cy="{y+13}" r="70" fill="url(#warm)"/>')
a(f'<rect y="{H-120}" width="{W}" height="120" fill="#0b0710" opacity=".25"/>')
a(f'<rect width="{W}" height="{H}" fill="url(#vig)"/>')
a('</svg>')
open('assets/hero.svg','w').write(''.join(out))
print(len(items))
