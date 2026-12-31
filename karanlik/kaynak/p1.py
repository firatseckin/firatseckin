from lib import *
from ikon import IC
# ================= 2 HAKKIMDA =================
W,H=1200,420;css="";defs='<clipPath id="ar"><path d="M0 290V96C0 44 44 8 112 -14C180 8 224 44 224 96V290Z"/></clipPath><linearGradient id="gk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#190506"/><stop offset=".55" stop-color="#4a0c0a"/><stop offset="1" stop-color="#0a0405"/></linearGradient>'
b=image(ironframe(1140,336,20,1.25,21,glow=(200,170,120,300,(2.2,.20,.10))),30,52,1140,336,82)
px,py=84,88;b+=f'<g transform="translate({px} {py})"><g clip-path="url(#ar)"><rect y="-20" width="224" height="312" fill="url(#gk)"/><circle cx="60" cy="70" r="120" fill="url(#gr)" style="animation:pulse 4s ease-in-out infinite"/>'
b+=image(Image.open("img/portre.png"),-2,4,228,290,88)
R=random.Random(3);css+='@keyframes yg{to{transform:translate(-40px,320px)}}';pd="".join(f"M{f1(R.uniform(0,290))} {f1(R.uniform(-20,300))}l-3 24" for _ in range(46));b+=f'<g style="animation:yg .9s linear infinite" stroke="#d8c8c4" stroke-width="1" opacity=".28"><path d="{pd}"/><path d="{pd}" transform="translate(40 -320)"/></g></g>'
b+='<g style="animation:pulse 3.6s ease-in-out infinite"><ellipse cx="93" cy="104" rx="30" ry="12" fill="url(#gr)"/><ellipse cx="127" cy="105" rx="26" ry="11" fill="url(#gr)"/></g>'
b+='<path d="M0 290V96C0 44 44 8 112 -14C180 8 224 44 224 96V290Z" fill="none" stroke="#050506" stroke-width="13"/><path d="M0 290V96C0 44 44 8 112 -14C180 8 224 44 224 96V290Z" fill="none" stroke="#5c5753" stroke-width="7"/><path d="M-2 290V95C-2 42 42 5 112 -17" fill="none" stroke="#a89f95" stroke-width="1.6"/></g>'
S=1.5;m,Hm,w,h,base=title_metal("Fırat",84,S=S,b=8,seed=5);c=lit(Hm,iron(m.shape,5,.44)*1.15,[((-.5,-.8,.55),(2.3,2.2,2.1),False),((.7,.7,.3),(1.1,.09,.05),False)],gloss=24,spec=1.5);al=np.clip(np.maximum(m,gaussian_filter(m,5)*1.7),0,1)
b+=image(toimg(np.where(m[...,None]>.02,tone(c*.46-.004),np.array([.01,.01,.012])),al),330,14,w,h,82)
L=[("Fırat Üniversitesi'nde yazılım mühendisliği okuyorum.",BONE),("Oyun geliştirme ve yapay zekâ üzerine yoğunlaşıyorum.",BONE),("C# ile altı proje bitirdim. En büyüğü Lobi.",BONE),("Sırada kendi oyunlarım var.","#ff6b52")]
t=.6
for i,(l,cc) in enumerate(L):
    z=35
    while TX.w(l,z)>770: z-=.5
    y=176+i*54;wd=TX.w(l,z);n=len(l);d=n*.032;vals=";".join(f1((wd+12)*k/n) for k in range(n+1))
    defs+=f'<clipPath id="y{i}"><rect x="350" y="{y-40}" height="56" width="{wd+12:.0f}"><animate attributeName="width" values="0;0" dur="{t:.2f}s" begin="0s"/><animate attributeName="width" calcMode="discrete" values="{vals}" dur="{d:.2f}s" begin="{t:.2f}s"/></rect></clipPath>'
    b+=f'<g clip-path="url(#y{i})">{otext(l,356,y,z,cc,sw=5)}</g>';t+=d+.3
b+=ash(14,320,200,1140,380,4,dy=(-150,-60))
svg("2-hakkimda",W,H,b,css,defs,"Hakkımda")
# ================= 3 YETENEKLER: kuru ağaç =================
W,H=1200,1000;S=1.4;ox=random.Random(17);hh,ww=int(H*S),int(W*S)
N=[("C#",120,470,"cs"),("Java",285,570,"java"),("Windows Forms",212,290,"win"),("DevExpress",400,380,"grid"),("Git",112,690,"git"),("Visual Studio",300,768,"kod"),("IntelliJ",450,610,"ampul"),
   ("Gemini API",800,380,"kure"),("Claude",988,290,"tuy"),("EF Core",915,570,"kat"),("SQLite",1080,470,"db"),("ASP.NET Core",750,610,"ag"),("Vosk",900,768,"ses"),("OpenCvSharp",1085,690,"goz")]
CH=46;GOAL=(600,215)
def bez(p0,p1,p2,p3,n=70):
    t=np.linspace(0,1,n)[:,None];p0,p1,p2,p3=map(np.array,(p0,p1,p2,p3));return (1-t)**3*p0+3*(1-t)**2*t*p1+3*(1-t)*t**2*p2+t**3*p3
def br(x,y):
    s=1 if x>600 else -1;jy=min(845,max(500,y+(120 if y<520 else 60)+abs(x-600)*.10));return (600+s*8,jy+60),(600+s*30,jy-40),(x-s*abs(x-600)*.40,y-20),(x,y-CH+2)
Hm=np.zeros((hh,ww))
def stamp(x,y,r):
    r*=S;x*=S;y*=S;R=int(r+1.5);x0,x1,y0,y1=max(0,int(x)-R),min(ww,int(x)+R+2),max(0,int(y)-R),min(hh,int(y)+R+2)
    if x1<=x0 or y1<=y0: return
    yy,xx=np.mgrid[y0:y1,x0:x1];d=r*r-(xx-x)**2-(yy-y)**2;Hm[y0:y1,x0:x1]=np.maximum(Hm[y0:y1,x0:x1],np.sqrt(np.clip(d,0,None)))
def limb(P,w0,w1,jit=.12):
    seg=np.concatenate([[0],np.cumsum(np.hypot(*np.diff(P,axis=0).T))]);L=seg[-1];n=max(4,int(L/1.3));u=np.linspace(0,L,n);X=np.interp(u,seg,P[:,0]);Yy=np.interp(u,seg,P[:,1]);ph=ox.uniform(0,9)
    for i,(x,y) in enumerate(zip(X,Yy)):
        r=w0+(w1-w0)*(i/n);k=1+jit*math.sin(i*.17+ph)+jit*.7*math.sin(i*.43+ph*2);stamp(x+r*.25*math.sin(i*.09+ph),y+r*.2*math.cos(i*.11+ph),max(.55,r*k))
def twig(x,y,a,l,w,dep):
    P=[];n=9
    for i in range(n):
        P.append((x,y));a+=ox.uniform(-.34,.34);x+=math.cos(a)*l/n;y+=math.sin(a)*l/n-.6
    P=np.array(P);limb(P,w,max(.5,w*.32))
    if dep:
        for _ in range(ox.choice((2,3,3))): i=ox.randrange(2,n);twig(*P[i],a+ox.choice((-1,1))*ox.uniform(.4,1.15),l*ox.uniform(.45,.75),w*.55,dep-1)
paths={}
for nm,x,y,k in N:
    q=br(x,y);paths[nm]=q;P=bez(*q);P[1:-1]+=np.array([[2.5*math.sin(i*.5+x),2.5*math.cos(i*.37+y)] for i in range(68)]);limb(P,13,4)
    for i in(14,22,30,38,46,54,62): d=P[min(69,i+1)]-P[i];twig(*P[i],math.atan2(d[1],d[0])+ox.choice((-1,1,-1 if x>600 else 1))*ox.uniform(.5,1.25),ox.uniform(46,100),3.6,3)
T=np.array([(600+13*math.sin(i*.075)+5*math.sin(i*.21),966-i*6.6) for i in range(108)]);limb(T,40,9,.10)
for off,w in((-17,17),(15,19),(-4,15)): limb(T[:70]+np.array([[off*math.cos(i*.10),0] for i in range(70)]),w,5)
for s in(-1,1):
    for q,w in((1.15,16),(.8,19),(.45,20),(.2,18)): limb(bez((600+s*16,890),(600+s*62*q,920),(600+s*150*q,962),(600+s*300*q,975+8*q)),w,1.5)
for s in(-1,1):
    P=bez((600,330),(600+s*10,290),(600+s*60,240),(600+s*120,190));limb(P,9,3)
    for i in(20,34,48,60,69): twig(*P[i],-1.57+s*ox.uniform(-.3,1.2),ox.uniform(60,110),3.6,3)
M=np.clip(Hm*2,0,1);g=fb(M.shape,3,5);st=nz(M.shape,1.2,8,6)+.6*nz(M.shape,2.2,15,7);hv=Hm+np.where(M>0,(.55*st+.30*g)*np.clip(Hm/6,0,1.6),0)
col=np.array([.115,.10,.10])*(1+.28*g)[...,None]
yy,xx=np.mgrid[0:hh,0:ww]/S;mr=np.hypot(xx-600,yy-470)
c=lit(hv,col,[((-.55,-.6,.45),(1.05,1.05,1.12),False),((.75,-.15,.40),(1.7,.15,.07),False),((600*S,960*S,130,330),(5.5,.75,.18),True)],amb=.12,gloss=14,spec=.10,ao=5)
moon=np.clip((330-mr)/6,0,1);cr=fb((hh,ww),60,31);cr2=fb((hh,ww),14,33);sky=np.array([.055,.006,.005])*np.exp(-(mr/430)**2)[...,None]*2.0+np.array([.20,.017,.012])*(moon*(.62+.28*cr+.12*cr2)*(1-.35*(mr/330)**2))[...,None]
sky*=(1-.55*np.clip(fb((hh,ww),44,51)*.8+nz((hh,ww),120,14,52)*.6,0,1))[...,None]
gd=np.clip((yy-945-6*np.sin(xx*.03))/14,0,1)[...,None];sky=sky*(1-gd)+np.array([.012,.008,.009])*gd
c=np.clip(c*.33-.003,0,None);sky=sky*.62;im=np.where(M[...,None]>0,c*M[...,None]+sky*(1-M[...,None]),sky);im=tone(im)
D=np.ones((hh,ww))
for nm,x,y,k in N: hw=TB.w(nm,31)/2+16;D*=1-.80*np.exp(-(((xx-x)/hw)**2)**2-(((yy-y-78)/20)**2)**2)
D*=1-.85*np.exp(-(((xx-600)/250)**2)**2-(((yy-GOAL[1]-86)/20)**2)**2);im*=D[...,None];e=edgefade(ww,hh,130*S,90*S);im=im*e+BGc*(1-e)
b=image(toimg(im),0,0,W,H,82);css="";defs=""
b+=heading("Yeteneklerim",600,92)
mp=lambda p:f"M600 950C598 900 602 880 {f1(p[0][0])} {f1(p[0][1])}C{f1(p[1][0])} {f1(p[1][1])} {f1(p[2][0])} {f1(p[2][1])} {f1(p[3][0])} {f1(p[3][1])}"
for i,(nm,x,y,k) in enumerate(N):
    d=4.2+(i%5)*.5;css+=f'@keyframes dm{i}{{0%{{stroke-dashoffset:90}}to{{stroke-dashoffset:-1000}}}}' if i==0 else ""
    b+=f'<path d="{mp(paths[nm])}" fill="none" stroke="#ff3b1e" stroke-width="3" stroke-linecap="round" stroke-dasharray="70 1020" opacity=".8" style="animation:dm0 {d:.1f}s linear {-i*.9:.1f}s infinite"/><circle r="13" fill="url(#ge)"><animateMotion dur="{d:.1f}s" begin="{-i*.9:.1f}s" repeatCount="indefinite" path="{mp(paths[nm])}"/></circle>'
def medal(ic,seed,R=47,lock=False):
    s=2.0;w=int(R*2+18);cx=w/2;pts=lambda r,n,p=0:"M"+"L".join(f"{f1(cx+r*math.sin(6.28318*i/n+p))} {f1(cx-r*math.cos(6.28318*i/n+p))}" for i in range(n))+"Z"
    base=raster(f'<path fill="#fff" d="{pts(R,12)}"/>',w,w,s);dish=raster(f'<circle cx="{cx}" cy="{cx}" r="{R-10}" fill="#fff"/>',w,w,s);riv=raster("".join(f'<circle cx="{f1(cx+(R-5)*math.sin(.5236*i))}" cy="{f1(cx-(R-5)*math.cos(.5236*i))}" r="2.5" fill="#fff"/>' for i in range(12)),w,w,s)
    if ic in("cs","java"): g=f'<path fill="#fff" d="{MC.path("C#" if ic=="cs" else "J",cx,cx+14,44,"middle")}"/>'
    elif lock: g=f'<g transform="translate({cx} {cx-2})scale(1.5)"><path d="M-12 -2H12V15H-12Z" fill="#fff"/><path d="M-8 -2V-9A8 8 0 0 1 8 -9V-2" fill="none" stroke="#fff" stroke-width="3.6"/></g><path d="M{cx} {cx+5}V{cx+13}" stroke="#000" stroke-width="5" stroke-linecap="round"/>'
    else: g=f'<path transform="translate({cx} {cx})scale(1.42)" d="{IC[ic]}" fill="none" stroke="#fff" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/>'
    gm=raster(g,w,w,s);Hh=bevel(base,5*s)-bevel(dish,4*s)*1.1+bevel(riv,2.5*s,True)+bevel(gm,3.2*s,True)*1.5;Hh-=.45*scratches(base.shape,34,seed);Hh+=.28*fb(base.shape,2.5,seed)*(base>.5)
    col=iron(base.shape,seed,.52)*1.15;col=np.where(gm[...,None]>.5,np.array([.95,.82,.66]) if not lock else np.array([1.5,.13,.08]),col)
    c=lit(Hh,col,[((-.5,-.8,.55),(2.1,2.05,2.0),False),((.8,.5,.35),(1.3,.12,.06),False)],amb=.10,gloss=20,spec=1.7,ao=4);a=np.clip(np.maximum(base,gaussian_filter(np.roll(base,5,0),7)*.9),0,1);return toimg(np.where(base[...,None]>.02,tone(c*.19-.002),0),a),w
def chain(x,y0,y1): return f'<path d="M{x} {y0}V{y1}" stroke="#060607" stroke-width="7"/><path d="M{x} {y0}V{y1}" stroke="#8d867e" stroke-width="4.6" stroke-dasharray="7 3" stroke-linecap="round"/><path d="M{x-1} {y0}V{y1}" stroke="#d5cbbd" stroke-width="1" stroke-dasharray="6 4"/>'
for i,(nm,x,y,k) in enumerate(N):
    im_,w=medal(k,100+i);b+=f'<circle cx="{x}" cy="{y}" r="80" fill="url(#gr)" opacity=".5" style="animation:pulse {3+i%4*.6:.1f}s ease-in-out {-i*.5:.1f}s infinite"/><g style="transform-origin:{x}px {y-CH-8}px;animation:sway {5+i%5*.7:.1f}s ease-in-out {-i*.8:.1f}s infinite">{chain(x,y-CH-10,y-40)}{image(im_,x-w/2,y-w/2,w,w,84)}</g>'+otext(nm,x,y+88,31,BONE,TB,"middle",7)
gx,gy=GOAL;im_,w=medal(None,77,56,True)
for a,bb in(((430,170),(560,205)),((770,170),(640,205)),((470,262),(556,232)),((730,262),(644,232))): b+=f'<path d="M{a[0]} {a[1]}Q{(a[0]+bb[0])/2} {(a[1]+bb[1])/2+16} {bb[0]} {bb[1]}" fill="none" stroke="#060607" stroke-width="8"/><path d="M{a[0]} {a[1]}Q{(a[0]+bb[0])/2} {(a[1]+bb[1])/2+16} {bb[0]} {bb[1]}" fill="none" stroke="#8d867e" stroke-width="5" stroke-dasharray="8 3" stroke-linecap="round"/>'
b+=f'<circle cx="{gx}" cy="{gy}" r="130" fill="url(#gr)" style="animation:pulse 2.6s ease-in-out infinite"/>'+image(im_,gx-w/2,gy-w/2,w,w,86)+otext("Mühürlü: oyun ve yapay zekâ ustalığı",gx,gy+96,31,"#ff7a5e",TB,"middle",7)
# tüneyen kargalar
KA="M-22 6C-16 -4 -8 -9 2 -10C4 -17 12 -20 18 -16L28 -12L18 -10C18 -2 12 6 2 9L-4 10L-26 20L-20 11L-30 12Z"
for i,(x,y,s) in enumerate(((505,470,.9),(700,520,-.95),(366,505,.7),(845,520,-.75),(655,330,-.8))):
    b+=f'<g transform="translate({x} {y})scale({s} {abs(s)})"><g style="animation:kg {4+i}s ease-in-out {-i*1.3}s infinite;transform-origin:0 10px"><path d="{KA}" fill="#040405" stroke="#7a1512" stroke-width=".9"/><circle cx="15" cy="-13" r="1.7" fill="#ff4a26"/></g></g>'
css+='@keyframes kg{0%,40%,60%,to{transform:rotate(0)}48%{transform:rotate(-7deg)}54%{transform:rotate(5deg)}}'
b+=ash(38,120,300,1080,960,6,dy=(-260,-90));svg("3-yetenekler",W,H,b,css,defs,"Yeteneklerim")
