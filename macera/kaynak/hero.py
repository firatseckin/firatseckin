import sys
from lib import *
from PIL import ImageFilter, ImageEnhance, ImageDraw
W,H=1200,720
im=Image.open("img/hero.png").convert("RGB")
a=np.asarray(im).astype(float)/255;h,w=a.shape[:2];yy,xx=np.mgrid[0:h,0:w];u=xx/w;v=yy/h
bg=np.array([13,17,23])/255
# ışıltı (bloom) + renk derecelendirme
bl=np.asarray(im.filter(ImageFilter.GaussianBlur(w/70))).astype(float)/255;a=1-(1-a)*(1-bl*.22)
a=np.clip((a-.035)*1.10,0,1);a=a**1.06
rng=np.random.default_rng(3);a+=rng.normal(0,.007,(h,w,1))
sm=lambda e0,e1,x:np.clip((x-e0)/(e1-e0),0,1)**2*(3-2*np.clip((x-e0)/(e1-e0),0,1))
k=sm(0,.055,u)*sm(0,.055,1-u)*sm(0,.09,v)*sm(0,.16,1-v);a=a*k[...,None]+bg*(1-k[...,None])
base=Image.fromarray((np.clip(a,0,1)*255).astype("uint8"))
R=random.Random(11);b=image(base,0,0,W,H,86)
# hareketli kutup ışığı katmanı
from scipy.ndimage import gaussian_filter,gaussian_filter1d
def aur(seed):
    g=np.random.default_rng(seed);aw,ah=300,110;ray=gaussian_filter1d(g.random(aw),2.2);ray=(ray-ray.min())/np.ptp(ray);lo=gaussian_filter1d(g.random(aw),24);lo=(lo-lo.min())/np.ptp(lo)
    y=np.arange(ah)[:,None];base=78+18*(lo-.5)*2;up=base-y;al=np.where(up>0,np.exp(-up/(14+34*ray)),np.exp(up/3.))*(.25+.75*ray)*lo
    al*=sm(0,.15,np.arange(aw)/aw)*sm(0,.15,1-np.arange(aw)/aw);al=gaussian_filter(al,.8);t=np.clip(up/60,0,1)[...,None]
    c=np.array([70,235,190])*(1-t)+np.array([130,90,235])*t;return Image.fromarray(np.dstack([c,al*255*.75]).clip(0,255).astype("uint8"),"RGBA")
b+='<g style="mix-blend-mode:screen">'+image(aur(4),-60,-20,900,400,70,'class="a1"')+image(aur(9),420,-30,860,400,70,'class="a2"')+'</g>'
css='@keyframes a1{0%,to{transform:translateX(-40px);opacity:.25}50%{transform:translateX(70px);opacity:.95}}.a1{animation:a1 13s ease-in-out infinite}.a2{animation:a1 17s ease-in-out -7s infinite}'
# kayan yıldızlar
css+='@keyframes ks{0%{transform:translate(0,0);opacity:0}1%{opacity:1}6%{transform:translate(-330px,150px);opacity:0}to{transform:translate(-330px,150px);opacity:0}}'
for x,y,d,z in((1010,60,11,0),(420,40,17,5),(1120,150,23,12)):
    b+=f'<g style="animation:ks {d}s linear {-z}s infinite"><path d="M{x} {y}l120 -54" stroke="url(#ksg)" stroke-width="3" stroke-linecap="round"/><circle cx="{x}" cy="{y}" r="3" fill="#fff"/></g>'
defs='<linearGradient id="ksg" gradientUnits="objectBoundingBox" x1="0" y1="1" x2="1" y2="0"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#bff" stop-opacity="0"/></linearGradient>'
# büyü çemberi
CX,CY=600,196
mc=spin(glowring(176)+ring(150,1.4,GOLD,.8)+runering(163,44,15,5),90)
mc+=spin(f'<path d="{poly(149,12,5)}" fill="none" stroke="{GOLD}" stroke-width="1.3" opacity=".55"/>'+"".join(f'<g transform="rotate({i*60})translate(0 -149)"><circle r="17" fill="#141a20" fill-opacity=".7" stroke="{GOLD}" stroke-width="1.8"/><path d="{poly(11,3 if i%2 else 4)}" fill="none" stroke="{GOLD2}" stroke-width="1.5"/></g>' for i in range(6)),60,True)
mc+=spin(ring(112,1.6,GOLD,.9)+ring(106,5,GOLD,.5,"2 9")+f'<path d="{poly(112,6,2)}" fill="none" stroke="{GOLD2}" stroke-width="1.8" opacity=".85"/>'+runering(92,18,13,8,GOLD2,.7),40)
b+=f'<g transform="translate({CX} {CY})"><circle r="330" fill="url(#gg)" opacity=".55"/><g opacity=".85">{mc}</g><circle r="110" fill="url(#gg)" style="animation:pulse 5s ease-in-out infinite"/></g>'
# çemberin göle düşen ışığı
for i in range(34):
    y=478+i*4.4;wd=R.uniform(40,170)*(1+i*.03);x=600+R.uniform(-60,60);b+=f'<rect x="{f1(x-wd/2)}" y="{f1(y)}" width="{f1(wd)}" height="{f1(1.4+i*.05)}" fill="url(#gl)" style="animation:pulse {R.uniform(1.8,4.5):.1f}s ease-in-out {-R.uniform(0,4):.1f}s infinite" />'
# ---- ön plan: çamlar, uçurum, otlar ----
def pine(x,y,h,q):
    d=f"M{f1(x-h*.012)} {f1(y)}L{f1(x)} {f1(y-h)}L{f1(x+h*.012)} {f1(y)}Z";n=int(h/7)
    for i in range(n):
        t=(i+.6)/n;yy=y-h+h*.94*t;w=h*.23*t**.85*q.uniform(.72,1.12);dr=w*q.uniform(.28,.5)
        for s in(-1,1):
            w2=w*q.uniform(.8,1.1);d+=f"M{f1(x)} {f1(yy-h*.035)}Q{f1(x+s*w2*.55)} {f1(yy+dr*.15)} {f1(x+s*w2)} {f1(yy+dr)}L{f1(x+s*w2*.72)} {f1(yy+dr*.62)}L{f1(x+s*w2*.6)} {f1(yy+dr*1.12)}L{f1(x+s*w2*.42)} {f1(yy+dr*.6)}L{f1(x+s*w2*.28)} {f1(yy+dr*.95)}L{f1(x)} {f1(yy+h*.03)}Z"
    return d
d1="";d2=""
for x,h in((-10,420),(58,330),(120,250),(170,180),(1205,440),(1140,340),(1082,250),(1030,170)): d2+=pine(x,690,h,R)
for x,h in((22,290),(92,220),(150,150),(205,120),(1172,300),(1108,210),(1052,150),(1000,110)): d1+=pine(x+R.uniform(-8,8),672,h,R)
b+=f'<path d="{d1}" fill="#0c1f27"/><path d="{d2}" fill="#081016"/>'
def cl(x): return 628-44*math.exp(-((x-600)/250)**2)-10*math.exp(-((x-455)/60)**2)+46*(abs(x-600)/600)**2+3*math.sin(x*.05)+2*math.sin(x*.13)
P="M-5 730"+"".join(f"L{x} {f1(cl(x)+R.uniform(-1.5,1.5))}" for x in range(-5,1210,9))+"V730Z"
defs+=f'<linearGradient id="clf" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0c171b"/><stop offset=".55" stop-color="{BG}"/></linearGradient>'
b+=f'<path d="{P}" fill="url(#clf)"/><path d="M300 {f1(cl(300))}'+"".join(f"L{x} {f1(cl(x))}" for x in range(309,905,9))+f'" fill="none" stroke="{GOLD}" stroke-width="1.6" opacity=".35"/>'
def blades(n,x0,x1,hm,q):
    d=""
    for _ in range(n):
        x=q.uniform(x0,x1);y=cl(x)+q.uniform(0,16);h=q.uniform(.4,1)*hm;l=q.uniform(-.5,.5)*h;d+=f"M{f1(x-1.4)} {f1(y)}Q{f1(x+l*.2)} {f1(y-h*.6)} {f1(x+l)} {f1(y-h)}Q{f1(x+l*.3+1)} {f1(y-h*.5)} {f1(x+1.6)} {f1(y)}Z"
    return d
css+='@keyframes sw{0%,to{transform:skewX(-3deg)}50%{transform:skewX(4deg)}}.g{transform-box:fill-box;transform-origin:50% 100%}'
for i in range(7): b+=f'<path class="g" d="{blades(95,-5,1205,22,R)}" fill="{R.choice(("#0b151a","#0d1a1f","#0a1217","#12242a"))}" style="animation:sw {4+i*.7:.1f}s ease-in-out {-i}s infinite"/>'
# ---- üçlü ----
def morph(fn,dur,fill,extra="",n=6):
    v=";".join(fn(2*math.pi*k/n) for k in range(n+1));return f'<path d="{fn(0)}" fill="{fill}" {extra}><animate attributeName="d" dur="{dur}s" repeatCount="indefinite" values="{v}"/></path>'
rim='stroke="url(#rimg)" stroke-width="1.7" stroke-linejoin="round"'
def cloak(sh,top,hem,wd,by,amp,ph=0,lean=8):
    """omuz yarı genişliği, omuz y, etek y, etek yarı genişliği"""
    def fn(t):
        pts=[];n=8
        for i in range(n+1):
            u=i/n;pts.append((-wd+2*wd*u+lean*math.sin(t+ph)*(.4+.6*u)+amp*.35*math.sin(t+u*5),hem+by*math.sin(u*math.pi*2.5+t+ph)*.6+amp*.3*math.sin(t*1+u*6)))
        s=f"M{-sh*.55} {top-5}C{-sh} {top-2} {-sh-1} {top+9} {-sh-2} {top+18}C{-sh-5} {top+45} {f1(pts[0][0]+2)} {f1(hem-34)} {f1(pts[0][0])} {f1(pts[0][1])}"
        for (x0,y0),(x1,y1) in zip(pts,pts[1:]): s+=f"Q{f1((x0+x1)/2)} {f1((y0+y1)/2+3)} {f1(x1)} {f1(y1)}"
        return s+f"C{f1(pts[-1][0]-1)} {f1(hem-34)} {sh+5} {top+45} {sh+2} {top+18}C{sh+1} {top+9} {sh} {top-2} {sh*.55} {top-5}Z"
    return fn
def folds(sh,top,hem,wd,ph,col):
    def fn(t): return "".join(f"M{f1(sh*u*.8)} {top+16}Q{f1(sh*u+2*math.sin(t+ph))} {f1((top+hem)/2)} {f1(wd*u*.86+7*math.sin(t+ph)*(.5+u*.3))} {hem-5}" for u in(-.72,-.3,.12,.55,.85))
    v=";".join(fn(2*math.pi*k/6) for k in range(7));return f'<path d="{fn(0)}" fill="none" stroke="{col}" stroke-width="1.6" stroke-linecap="round"><animate attributeName="d" dur="5s" repeatCount="indefinite" values="{v}"/></path>'
defs+='''<linearGradient id="rimg" x1=".2" y1="0" x2=".6" y2="1"><stop offset="0" stop-color="#ffe3a6" stop-opacity=".95"/><stop offset=".45" stop-color="#e0a75a" stop-opacity=".45"/><stop offset="1" stop-color="#e0a75a" stop-opacity=".06"/></linearGradient><linearGradient id="gl"><stop offset="0" stop-color="#f6c878" stop-opacity="0"/><stop offset=".5" stop-color="#ffe9b8" stop-opacity=".55"/><stop offset="1" stop-color="#f6c878" stop-opacity="0"/></linearGradient><linearGradient id="cm" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#27345c"/><stop offset="1" stop-color="#0d1322"/></linearGradient><linearGradient id="ce" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1f4a44"/><stop offset="1" stop-color="#0a1719"/></linearGradient><linearGradient id="cw" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5a2730"/><stop offset="1" stop-color="#170d13"/></linearGradient><linearGradient id="st" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#c9d6dc"/><stop offset=".5" stop-color="#6d7f8a"/><stop offset="1" stop-color="#2c3942"/></linearGradient>'''
def at(x,s,body): return f'<g transform="translate({x} {f1(cl(x)+5)})scale({s})">{body}</g>'
# büyücü (yer: y=0, boy ~150)
mage=f'<g><path d="M40 4L33 -150" stroke="#3a2a22" stroke-width="5" stroke-linecap="round"/><path d="M33 -150C18 -158 16 -184 34 -190C24 -178 26 -166 34 -162C42 -166 45 -178 36 -190C54 -183 50 -157 33 -150Z" fill="#8a6a3a" {rim}/><g class="c" style="animation:bob 4s ease-in-out infinite"><path d="M34 -190L41 -178L34 -165L27 -178Z" fill="#d6fff5"/><path d="M34 -190L41 -178H27Z" fill="#8ff0dd"/></g><circle cx="34" cy="-177" r="58" fill="url(#gt)" style="animation:pulse 3.4s ease-in-out infinite"/></g>'
mage+=morph(cloak(19,-104,-3,37,5,5),5,"url(#cm)",rim)+folds(19,-104,-3,37,0,"#4a5f96")
mage+=f'<path d="M18 -86C28 -82 34 -84 38 -92L35 -98C28 -96 22 -100 16 -98Z" fill="#1c2747" {rim}/><path d="M-9 -108Q0 -98 9 -108L11 -92Q0 -84 -11 -92Z" fill="#6b4a34"/><path d="M-9 -106C-13 -96 -12 -84 -8 -76L-3 -80L0 -73L4 -80L9 -76C12 -86 13 -96 9 -106Z" fill="#8a5a36" stroke="#c98c50" stroke-width=".8"/>'
mage+=f'<path d="M-44 -113C-26 -127 26 -128 45 -112C28 -100 -28 -101 -44 -113Z" fill="#18213e" {rim}/><path d="M-20 -119C-14 -140 -8 -152 4 -163C10 -168 22 -170 30 -162C21 -163 16 -159 15 -152C16 -140 19 -130 21 -119C8 -113 -8 -113 -20 -119Z" fill="#222e54" {rim}/><path d="M-19 -121C-8 -115 9 -115 20.500 -121L21 -115C8 -109 -9 -109 -20 -115Z" fill="{GOLDD}"/>'
# elf
elf=f'<path d="M-10 -20L-9 2H-2L-1 -20ZM3 -20L4 2H11L11 -20Z" fill="#0b1214"/>'
elf+=f'<g transform="rotate(14)"><path d="M-22 -122C-46 -92 -46 -58 -26 -26" fill="none" stroke="#5d4029" stroke-width="5" stroke-linecap="round"/><path d="M-22 -122C-46 -92 -46 -58 -26 -26" fill="none" stroke="{GOLD}" stroke-width="1.2" opacity=".8"/><path d="M-22 -122L-26 -26" stroke="#cfe" stroke-width=".7" opacity=".6"/></g>'
elf+=morph(cloak(16,-100,-16,27,5,5,1.4),4.6,"url(#ce)",rim)+folds(16,-100,-16,27,1.4,"#3f8275")
elf+=f'<g transform="rotate(-18 6 -70)"><rect x="4" y="-108" width="13" height="50" rx="4" fill="#4a3220" {rim}/><path d="M6 -108V-122M10.500 -108V-126M15 -108V-121" stroke="#a98" stroke-width="1.5"/><path d="M4 -127L6 -118L8 -127ZM8.500 -131L10.500 -121L12.500 -131ZM13 -126L15 -117L17 -126Z" fill="#8fe8d2"/></g>'
elf+=f'<path d="M-9 -122L-31 -131L-10 -113ZM9 -122L31 -131L10 -113Z" fill="#c99a78" {rim}/><path d="M-12 -120C-14 -139 14 -139 12 -120C13 -108 9 -101 7 -97C3 -100 -3 -100 -7 -97C-10 -102 -13 -109 -12 -120Z" fill="#2c1c1a" {rim}/><path d="M-3 -101C-8 -88 5 -80 0 -66C-2 -60 2 -56 4 -52C8 -62 8 -70 5 -78C3 -86 7 -94 4 -101Z" fill="#3a2522" stroke="#8a5a46" stroke-width=".9"/><path d="M-3 -99H5" stroke="{TEAL}" stroke-width="3"/><path d="M-13 -99C-6 -91 6 -91 13 -99L14 -91C6 -84 -6 -84 -14 -91Z" fill="#173833" {rim}/>'
# savaşçı
war=f'<path d="M-19 -40L-19 2H-4L-2 -40ZM4 -40L5 2H20L20 -40Z" fill="#10161c" {rim}/><path d="M-22 -4H-3V4H-24ZM4 -4H22L24 4H4Z" fill="#1c252d"/>'
war+=f'<path d="M-27 -96C-40 -86 -42 -60 -36 -46L-28 -46L-24 -80ZM27 -96C40 -86 42 -60 36 -46L28 -46L24 -80Z" fill="#26313a" {rim}/>'
war+=morph(cloak(25,-107,-22,34,6,6,2.6),5.4,"url(#cw)",rim)+folds(25,-107,-22,34,2.6,"#9a4a52")
war+=f'<path d="M-38 -84C-46 -104 -30 -118 -14 -110L-16 -90ZM38 -84C46 -104 30 -118 14 -110L16 -90Z" fill="url(#st)" {rim}/><path d="M-36 -90C-34 -100 -26 -106 -17 -104M36 -90C34 -100 26 -106 17 -104" fill="none" stroke="#dfe8ec" stroke-width="1.2" opacity=".7"/>'
war+=f'<path d="M-11 -120C-13 -138 13 -138 11 -120L9 -106H-9Z" fill="#6d3d22" {rim}/><path d="M-11 -124L-15 -132L-8 -132L-7 -140L0 -134L7 -141L8 -132L15 -131L11 -123Z" fill="#8a4c28" stroke="#d98c4e" stroke-width=".8"/>'
war+=f'<g transform="rotate(33 0 -70)"><path d="M-7 -118V6L0 20L7 6V-118Z" fill="url(#st)" {rim}/><path d="M0 -112V8" stroke="#1c262d" stroke-width="2"/><rect x="-23" y="-126" width="46" height="8" rx="3" fill="{GOLDD}" {rim}/><rect x="-3.500" y="-156" width="7" height="31" fill="#4a2c22"/><circle cy="-160" r="6" fill="{GOLDD}" {rim}/><path d="M-13 -64L13 -52M-13 -20L13 -8" stroke="#5a3a28" stroke-width="5"/></g>'
b+=at(478,.92,mage)+at(603,.94,elf)+at(730,.98,war)
for i in range(3): b+=f'<path class="g" d="{blades(60,380,840,20,R)}" fill="{("#0b151a","#101f25","#0a1217")[i]}" style="animation:sw {4.3+i:.1f}s ease-in-out {-i*1.3}s infinite"/>'
b+=motes(34,60,380,1140,700,21)
# rüzgârla geçen yapraklar
css+='@keyframes yp{0%{transform:translate(-60px,0) rotate(0);opacity:0}8%{opacity:.95}92%{opacity:.9}to{transform:translate(1330px,var(--dy)) rotate(900deg);opacity:0}}'
for i in range(15):
    d=R.uniform(9,19);b+=f'<g style="--dy:{f1(R.uniform(-70,210))}px;animation:yp {d:.1f}s linear {-R.uniform(0,d):.1f}s infinite"><path transform="translate(0 {f1(R.uniform(250,600))})scale({R.uniform(.6,1.2):.2f})" d="M-9 0Q0 -8 9 0Q0 6 -9 0Z" fill="{R.choice(("#bff3e6","#f7d79a","#ffffff"))}" opacity=".85"/></g>'
# isim
T="Fırat Seçkin";z=172;yb=246
tp=GO.path(T,600,yb,z,"middle");tw=GO.w(T,z)
defs+=f'<clipPath id="tc"><path d="{tp}"/></clipPath><linearGradient id="shn"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".95"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient><radialGradient id="dk"><stop offset="0" stop-color="#050a10" stop-opacity=".78"/><stop offset=".6" stop-color="#050a10" stop-opacity=".42"/><stop offset="1" stop-color="#050a10" stop-opacity="0"/></radialGradient>'
css+='@keyframes shn{0%{transform:translateX(-300px)}35%,to{transform:translateX(1300px)}}'
b+=f'<ellipse cx="600" cy="215" rx="560" ry="150" fill="url(#dk)"/><path d="{tp}" fill="none" stroke="#050a10" stroke-width="16" stroke-linejoin="round" opacity=".55"/><path d="{tp}" fill="none" stroke="#e9a94f" stroke-width="7" stroke-linejoin="round" opacity=".28"/><path d="{tp}" fill="url(#gold)" stroke="#3a240e" stroke-width="2"/><g clip-path="url(#tc)"><rect y="50" width="150" height="300" fill="url(#shn)" transform="skewX(-18)" style="animation:shn 7s ease-in-out infinite"/></g>'
sub="Yazılım mühendisliği yolunda bir gezgin";b+=text(sub,600,312,38,"#050a10",GR,"middle",1.5,'stroke="#050a10" stroke-width="7" stroke-linejoin="round" opacity=".7"')+text(sub,600,312,38,"#fdf3da",GR,"middle",1.5)
svg("1-giris",W,H,b,css,defs,"Fırat Seçkin")
