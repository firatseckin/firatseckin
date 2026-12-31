from lib import *
from PIL import ImageDraw, ImageFilter
from scipy.ndimage import gaussian_filter
# ================= 2 HAKKIMDA (konuşma kutusu) =================
W,H=1200,372;b=frame(30,40,1140,300);css="";defs=""
defs+='<radialGradient id="pb" cx=".5" cy=".85"><stop offset="0" stop-color="#5a3a24"/><stop offset=".5" stop-color="#1b2a35"/><stop offset="1" stop-color="#0a1016"/></radialGradient><linearGradient id="hd" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2b5c58"/><stop offset="1" stop-color="#0c1c20"/></linearGradient><clipPath id="pc"><circle r="104"/></clipPath>'
# portre: kukuletalı gezgin, elindeki kitabın ışığı
p='<g clip-path="url(#pc)"><rect x="-110" y="-110" width="220" height="220" fill="url(#pb)"/>'
R=random.Random(2)
for _ in range(26): p+=f'<circle cx="{R.randint(-100,100)}" cy="{R.randint(-104,10)}" r="{R.uniform(.6,1.8):.1f}" fill="#cfe9ef" opacity="{R.uniform(.2,.8):.2f}"/>'
p+=f'''<path d="M-112 120C-100 52 -58 34 -34 26L34 26C58 34 100 52 112 120Z" fill="url(#hd)" stroke="{GOLD}" stroke-opacity=".5" stroke-width="1.6"/>
<path d="M-4 -92C-52 -88 -66 -38 -58 2C-54 26 -40 40 -26 48L0 56L26 48C40 40 54 26 58 2C64 -40 44 -88 -4 -92Z" fill="url(#hd)" stroke="{GOLD}" stroke-opacity=".7" stroke-width="1.8"/>
<path d="M-2 -66C-34 -62 -44 -26 -38 4C-34 24 -18 38 0 42C18 38 34 24 38 4C42 -28 30 -62 -2 -66Z" fill="#05090d"/>
<path d="M-26 26C-14 38 14 38 26 26C14 33 -14 33 -26 26Z" fill="#e0a368" opacity=".5"/><g class="c" style="animation:goz 5.5s infinite"><path d="M-25 -3Q-15 -12 -6 -2Q-15 5 -25 -3ZM25 -3Q15 -12 6 -2Q15 5 25 -3Z" fill="#aef7e6"/><circle cx="-15" cy="-3" r="13" fill="url(#gt)"/><circle cx="15" cy="-3" r="13" fill="url(#gt)"/></g>
<path d="M-40 -58C-54 -30 -52 8 -36 34M40 -58C52 -30 52 8 36 34M-70 52L-88 118M70 52L88 118" stroke="#7fd6c4" stroke-opacity=".28" stroke-width="2" fill="none"/>
<circle cx="0" cy="96" r="90" fill="url(#gg)" style="animation:pulse 3s ease-in-out infinite"/><path d="M-52 84Q-26 72 0 86Q26 72 52 84V112H-52Z" fill="#f2deb0"/><path d="M0 86V112M-44 92Q-24 84 -8 94M44 92Q24 84 8 94" stroke="#a97b45" stroke-width="1.6" fill="none"/></g>'''
p+=glowring(104)+ring(118,1.3,GOLD,.6)+spin(runering(125,34,11,4,GOLD,.65),70)
b+=f'<g transform="translate(192 190)">{p}</g>'
css+='@keyframes goz{0%,92%,to{transform:scaleY(1)}95%{transform:scaleY(.05)}}@keyframes yaz{from{transform:scaleX(1)}to{transform:scaleX(0)}}@keyframes ok{0%,to{transform:translateY(-3px);opacity:.5}50%{transform:translateY(5px);opacity:1}}'
# isim levhası
nw=GO.w("Fırat",50)+76;b+=f'<path d="M356 14H{356+nw}L{356+nw+22} 42L{356+nw} 70H356L334 42Z" fill="#16202a" stroke="{GOLD}" stroke-width="2.4"/>'+text("Fırat",356+nw/2,57,50,"url(#gold)",GO,"middle")
L=[("Fırat Üniversitesi'nde yazılım mühendisliği okuyorum.",INK),("En çok oyun geliştirme ve yapay zekâ ilgimi çekiyor.",INK),("Şu ana kadar C# ile masaüstü uygulamaları yaptım.",INK),("Sıradaki yolculuk kendi oyunlarım.",GOLD)]
t=.8
for i,(l,c) in enumerate(L):
    y=130+i*52;w=GR.w(l,38);n=len(l);d=n*.034
    b+=text(l,356,y,38,c)+f'<rect x="352" y="{y-38}" width="{w+10:.0f}" height="50" fill="#0c131a" style="transform-box:fill-box;transform-origin:100% 50%;animation:yaz {d:.2f}s steps({n}) {t:.2f}s both"/>';t+=d+.25
b+=f'<path d="M1060 272L1088 272L1074 292Z" fill="{GOLD}" style="animation:ok 1.3s ease-in-out infinite"/>'
svg("2-hakkimda",W,H,b,css,defs,"Hakkımda")

# ================= 3 YETENEK AĞACI =================
W,H=1200,900;S=1.5;ox=random.Random(41)
N=[("C#",128,470,"cs"),("Java",292,560,"java"),("Windows Forms",212,300,"win"),("DevExpress",402,392,"grid"),("Git",108,672,"git"),("Visual Studio",300,740,"kod"),("IntelliJ",452,600,"ampul"),
   ("Gemini API",798,392,"kure"),("Claude",988,300,"tuy"),("EF Core",908,560,"kat"),("SQLite",1072,470,"db"),("ASP.NET Core",748,600,"ag"),("Vosk",900,740,"ses"),("OpenCvSharp",1088,672,"goz")]
GOAL=(600,222)
base=(600,868)
# ana dallar: gövdeden düğüme eğri
def bez(p0,p1,p2,p3,n=60):
    t=np.linspace(0,1,n)[:,None];p0,p1,p2,p3=map(np.array,(p0,p1,p2,p3));return (1-t)**3*p0+3*(1-t)**2*t*p1+3*(1-t)*t**2*p2+t**3*p3
def br(x,y):
    s=1 if x>600 else -1;jy=min(780,max(470,y+ (110 if y<500 else 40) + abs(x-600)*.10));return (600+s*8,jy+70),(600+s*20,jy-20),(x-s*abs(x-600)*.42,y+70 if y<500 else y+34),(x,y)
im=np.zeros((int(H*S),int(W*S),3));A=Image.new("L",(int(W*S),int(H*S)));dA=ImageDraw.Draw(A)
bark=Image.new("RGB",A.size,(0,0,0));dB=ImageDraw.Draw(bark);leaf=[]
def limb(P,w0,w1,c0=(58,52,56),depth=0):
    n=len(P);rs=np.linspace(w0,w1,n)
    for off,k in((0,.42),(-.18,.75),(-.36,1.15)):
        for (x,y),r in zip(P,rs):
            rr=r*(1+off*.9);col=tuple(int(v*k) for v in c0);dB.ellipse([(x+off*r*.6-rr)*S,(y-rr)*S,(x+off*r*.6+rr)*S,(y+rr)*S],fill=col)
def twig(x,y,a,l,w,dep):
    n=8;P=[];r=ox
    for i in range(n):
        P.append((x,y));a+=r.uniform(-.16,.16)-.02*math.copysign(1,math.cos(a));x+=math.cos(a)*l/n;y+=math.sin(a)*l/n
    limb(np.array(P),w,w*.45)
    if dep<=1:
        for _ in range(16 if dep==0 else 7):
            q=P[r.randrange(2,n)];leaf.append((q[0]+r.gauss(0,15),q[1]+r.gauss(0,13)))
    if dep>0:
        for k in range(r.choice((2,3))): 
            i=r.randrange(3,n);twig(*P[i],a+r.choice((-1,1))*r.uniform(.35,.95),l*r.uniform(.55,.78),w*.55,dep-1)
T=np.array([(600+10*math.sin(i*.09),868-i*6.4) for i in range(96)])
paths={}
for nm,x,y,k in N:
    P=bez(*br(x,y));paths[nm]=br(x,y);
    limb(P,13,4.5)
    for i in (16,26,34,42,50):
        s=ox.choice((-1,1));d=P[min(59,i+1)]-P[i];a=math.atan2(d[1],d[0]);twig(*P[i],a+s*ox.uniform(.5,1.1),ox.uniform(60,105),4.2,2)
# gövde ve kökler
rw=34
for i,(x,y) in enumerate(T):
    r=rw*(1-i/130)+30*math.exp(-i/6);
    for off,k in((0,.40),(-.2,.7),(-.42,1.1)):
        rr=r*(1+off*.95);dB.ellipse([(x+off*r*.55-rr)*S,(y-5)*S,(x+off*r*.55+rr)*S,(y+8)*S],fill=tuple(int(v*k) for v in (62,54,56)))
for s in(-1,1):
    for q in(1,.62,.3): limb(bez((600+s*20,835),(600+s*70*q,842),(600+s*130*q,880),(600+s*230*q,884+6*q)),17,3)
for s in(-1,1): 
    P=bez((600,330),(600,300),(600+s*30,270),(600+s*64,238));limb(P,8,3);twig(*P[-1],-1.57+s*.9,80,4,2);twig(*P[30],-1.57+s*1.3,90,4,2)
B=np.asarray(bark).astype(float)/255;mask=(B.sum(2)>0).astype(float)
g=np.random.default_rng(1);st=gaussian_filter(g.random(mask.shape),(9,1.1));st=(st-st.mean())/st.std();B*=np.clip(1+.30*st,.3,2)[...,None]
# damar ışığı + yaprak parıltısı
V=Image.new("L",A.size);dV=ImageDraw.Draw(V)
for nm,x,y,k in N:
    P=bez(*br(x,y),n=120);dV.line([tuple(q*S) for q in P],fill=255,width=3)
dV.line([(600*S,866*S),(600*S,250*S)],fill=255,width=4)
V=np.asarray(V)/255.;Vg=V*.9+gaussian_filter(V,4)*2.2+gaussian_filter(V,16)*2.4
hh,ww=mask.shape;yy,xx=np.mgrid[0:hh,0:ww]/S
G=np.exp(-(((xx-600)/470)**2+((yy-480)/330)**2)*1.2)
im+=np.array([.016,.052,.060])*G[...,None]*1.5
stars=(g.random(mask.shape)>.9994)*g.random(mask.shape);im+=gaussian_filter(stars,.8)[...,None]*2.2*np.array([.8,.95,1])
im=im*(1-mask[...,None])+B*mask[...,None]
im+=Vg[...,None]*np.array([.98,.70,.32])*.62
LL=np.zeros(mask.shape);LG=np.zeros(mask.shape);li=Image.new("RGB",A.size);dl=ImageDraw.Draw(li)
for x,y in leaf:
    z=ox.uniform(2.2,5.2)*S;a=ox.uniform(0,3.14);c=ox.choice(((96,226,196),(60,178,160),(150,245,214),(36,120,116),(246,208,120),(48,150,140)))
    k=ox.uniform(.30,.78)*(.62+.38*math.exp(-((x-600)/260)**2))*(1.12-.45*math.sin(x*.021+1)*math.sin(y*.027));pts=[(x*S+z*1.5*math.cos(a+t)*(1 if abs(math.sin(t))<.5 else .55),y*S+z*1.5*math.sin(a+t)*(1 if abs(math.sin(t))<.5 else .55)) for t in(0,.9,2.2,3.14,4.04,5.34)];dl.polygon(pts,fill=tuple(int(v*k) for v in c))
li=np.asarray(li).astype(float)/255;lm=(li.sum(2)>0)[...,None];im=np.where(lm,li*.8,im);im+=np.dstack([gaussian_filter(li[...,i],10) for i in range(3)])*.55
# düğüm arkasını karart (etiket okunsun)
D=np.ones(mask.shape)
for nm,x,y,k in N:
    hw=GR.w(nm,31)/2+14;D*=1-.93*np.exp(-(((xx-x)/hw)**2)**2-(((yy-y-62)/20)**2)**2);D*=1-.8*np.exp(-(((xx-x)**2+(yy-y)**2)/46**2)**2)
gx,gy=GOAL;D*=1-.9*np.exp(-(((xx-gx)/150)**2)**2-(((yy-gy-66)/22)**2)**2);D*=1-.8*np.exp(-(((xx-gx)**2+(yy-gy)**2)/50**2)**2)
bgc=np.array([13,17,23])/255
im=im*D[...,None]
e=np.clip(np.minimum.reduce([xx/110,(W-xx)/110,yy/90,(H-yy)/60]),0,1);e=e*e*(3-2*e)
im=1-np.exp(-im*1.25);im=bgc+im*e[...,None]*(1-bgc*.4)
pic=Image.fromarray((im.clip(0,1)*255).astype("uint8"))
b=image(pic,0,0,W,H,84);css="";defs=""
b+=heading("Yetenek ağacı",600,92)
# akan ışıklar
mp=lambda p:f"M600 866C600 820 600 800 {f1(p[0][0])} {f1(p[0][1])}C{f1(p[1][0])} {f1(p[1][1])} {f1(p[2][0])} {f1(p[2][1])} {f1(p[3][0])} {f1(p[3][1])}"
for i,(nm,x,y,k) in enumerate(N):
    d=3.6+(i%5)*.45;b+=f'<circle r="15" fill="url(#gg)"><animateMotion dur="{d:.2f}s" begin="{-i*.83:.2f}s" repeatCount="indefinite" path="{mp(paths[nm])}"/></circle><circle r="2.6" fill="#fffbe8"><animateMotion dur="{d:.2f}s" begin="{-i*.83:.2f}s" repeatCount="indefinite" path="{mp(paths[nm])}"/></circle>'
b+=f'<circle r="18" fill="url(#gt)"><animateMotion dur="5s" repeatCount="indefinite" path="M600 866V{GOAL[1]}"/></circle>'
IC={"win":"M-14 -11H14V12H-14ZM-14 -4H14M-10 -7.500H-9M-5 -7.500H-4","grid":"M-14 -12H14V12H-14ZM-14 -4H14M-14 4H14M-5 -12V12M5 -12V12","git":"M-7 -9V9M-7 4C-7 -2 8 2 8 -5M-10 -12A3 3 0 1 0 -4 -12A3 3 0 1 0 -10 -12M-10 12A3 3 0 1 0 -4 12A3 3 0 1 0 -10 12M5 -8A3 3 0 1 0 11 -8A3 3 0 1 0 5 -8",
"kod":"M-6 -9L-15 0L-6 9M6 -9L15 0L6 9M3 -12L-3 12","ampul":"M-5 7C-5 2 -10 0 -10 -6A10 10 0 0 1 10 -6C10 0 5 2 5 7ZM-4 11H4M-2 14.500H2","kure":"M-11 -3A11 11 0 1 0 11 -3A11 11 0 1 0 -11 -3M-10 13H10M-7 8L-10 13M7 8L10 13M-5 -7Q0 -12 4 -8",
"tuy":"M-13 13L-3 1M-9 8C-11 -4 0 -14 14 -14C14 -2 5 9 -7 7M-3 1L8 -8","kat":"M0 -13L15 -6L0 1L-15 -6ZM-15 0L0 7L15 0M-15 6L0 13L15 6","db":"M-11 -9A11 4.500 0 1 0 11 -9A11 4.500 0 1 0 -11 -9V9C-11 15 11 15 11 9V-9M-11 0C-11 6 11 6 11 0",
"ag":"M-13 0A13 13 0 1 0 13 0A13 13 0 1 0 -13 0H13M0 -13C-8 -5 -8 5 0 13C8 5 8 -5 0 -13","ses":"M-14 -3V3M-8 -8V8M-2 -13V13M4 -6V6M10 -10V10M15 -2V2","goz":"M-16 0Q0 -16 16 0Q0 16 -16 0ZM-5 0A5 5 0 1 0 5 0A5 5 0 1 0 -5 0"}
defs+='<radialGradient id="ng"><stop offset="0" stop-color="#25424a"/><stop offset="1" stop-color="#0a1218"/></radialGradient>'
def node(x,y,ic,i):
    o=f'<g transform="translate({x} {y})"><circle r="66" fill="url(#gg)" style="animation:pulse {3+i%4*.6:.1f}s ease-in-out {-i*.4:.1f}s infinite"/><path d="{poly(41,8,1,math.pi/8)}" fill="#0a1015" stroke="{GOLDD}" stroke-width="3"/><path d="{poly(34,8,1,math.pi/8)}" fill="url(#ng)" stroke="{GOLD}" stroke-width="1.8"/>'
    o+="".join(f'<path transform="rotate({a})translate(0 -41)" d="M0 -8L5 0L0 6L-5 0Z" fill="{GOLD}"/>' for a in(0,90,180,270))
    if ic in("cs","java"): o+=text("C#" if ic=="cs" else "J",0,12,36,GOLD2,GO,"middle")
    else: o+=f'<path d="{IC[ic]}" fill="none" stroke="{GOLD2}" stroke-width="2.5" stroke-linejoin="round" stroke-linecap="round"/>'
    return o+"</g>"
for i,(nm,x,y,k) in enumerate(N): b+=node(x,y,k,i)+text(nm,x,y+74,31,"#05080c",GRB,"middle",extra='stroke="#05080c" stroke-width="7" stroke-linejoin="round" opacity=".75"')+text(nm,x,y+74,31,"#fff6df",GRB,"middle")
b+=f'<g transform="translate({gx} {gy})"><circle r="92" fill="url(#gt)" style="animation:pulse 2.6s ease-in-out infinite"/>'+spin(ring(50,2.4,TEAL,1,"10 7")+f'<path d="{poly(50,4)}" fill="none" stroke="{TEAL}" stroke-width="1" opacity=".5"/>',24)+f'<circle r="38" fill="#0a1418" stroke="{TEAL}" stroke-width="1.8"/><path d="M-12 -2H12V15H-12ZM-8 -2V-9A8 8 0 0 1 8 -9V-2M0 5V9" fill="none" stroke="#d6fff5" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></g>'
l="Sıradaki dal: oyun ve yapay zekâ";b+=text(l,gx,gy+76,31,"#05080c",GRB,"middle",extra='stroke="#05080c" stroke-width="7" stroke-linejoin="round" opacity=".8"')+text(l,gx,gy+76,31,"#c9fff2",GRB,"middle")
b+=motes(30,150,350,1050,860,5,dy=(60,190))+motes(12,380,700,820,880,6)
svg("3-yetenekler",W,H,b,css,defs,"Yetenek ağacı")
