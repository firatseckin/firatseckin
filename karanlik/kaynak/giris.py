from lib import *
from sov import sov
import subprocess
W,H=1200,800
if not os.path.exists("img/g0.png"):
    for t,o in((0,"g0"),(1,"g1")): subprocess.run(["python3","r.py","giris.glsl","1500","1000","2",str(t),f"img/{o}.png"],capture_output=True)
LM="Ls[0]=vec3(.30,.42,-1.);Lc[0]=vec3(3.0,.28,.13);Ls[1]=vec3(-.75,.25,-.6);Lc[1]=vec3(1.9,.15,.07);Ls[2]=vec3(-.6,.8,.5);Lc[2]=vec3(.16,.18,.22);Ls[3]=vec3(1.,.15,-.35);Lc[3]=vec3(1.6,.15,.08);"
if not os.path.exists("img/k0.png"):
    n=18
    for i,a in enumerate(sov(560,640,[k/n for k in range(n)],3.36,3.35,1.52,-.0,0,LM,"vec3(.035,.036,.042)")): a.save(f"img/k{i}.png")
K=[Image.open(f"img/k{i}.png") for i in range(18)]
def grade(p,red):
    a=np.asarray(Image.open(p).convert("RGB")).astype(float)/255;h,w=a.shape[:2];bl=np.dstack([gaussian_filter(a[...,i],w/60) for i in range(3)]);a=1-(1-a)*(1-bl*.25)
    a=np.clip((a-.03)*1.08,0,1)**1.10;a+=np.random.default_rng(1).normal(0,.010,(h,w,1))
    # gravür tarama: koyulara ince çizgi
    yy,xx=np.mgrid[0:h,0:w];l=a.mean(2);t1=.5+.5*np.sin((xx*.55+yy)*2*np.pi/5.2+nz((h,w),30,30,3)*.6);a*=(1-.20*(t1>.62)*np.clip(1-l*3.2,0,1))[...,None]
    e=edgefade(w,h,w*.07,h*.10);return toimg(np.clip(a,0,1)*e+BGc*(1-e))
b=image(grade("img/g0.png",1),0,0,W,H,84);css="";defs=""
# bulut kayması
rn=np.random.default_rng(8);cl=np.clip(fb((130,400),26,8)*.35+fb((130,400),9,18)*.12,0,1);cl*=edgefade(400,130,90,40)[...,0];ci=toimg(np.ones((130,400,3))*np.array([.10,.045,.045]),cl*1.5)
css+='@keyframes bl{0%,to{transform:translateX(-90px);opacity:.35}50%{transform:translateX(110px);opacity:.95}}'
b+=image(ci,-60,60,1000,330,60,'style="animation:bl 26s ease-in-out infinite"')+image(ci.transpose(Image.FLIP_LEFT_RIGHT),380,180,950,300,60,'style="animation:bl 34s ease-in-out -14s infinite"')
# gül pencere ve kapıda ateş
b+='<circle cx="600" cy="381" r="60" fill="url(#ge)" opacity=".55" style="animation:pulse 2.7s ease-in-out infinite"/><ellipse cx="600" cy="532" rx="42" ry="60" fill="url(#gr)" style="animation:pulse 3.3s ease-in-out infinite"/>'
# kargalar
def crow(s,col="#050406"): 
    up="M-20 -9C-13 -13 -6 -8 0 0C6 -8 13 -13 20 -9C14 -7 8 -1 3 5L0 9L-3 5C-8 -1 -14 -7 -20 -9Z";dn="M-19 7C-13 0 -6 -1 0 0C6 -1 13 0 19 7C13 4 7 4 3 6L0 10L-3 6C-7 4 -13 4 -19 7Z"
    return f'<path transform="scale({s})" fill="{col}"><animate attributeName="d" dur="{random.uniform(.55,.85):.2f}s" repeatCount="indefinite" values="{up};{dn};{up}"/></path>'
random.seed(5)
for i in range(11):
    x,y=random.uniform(250,900),random.uniform(90,330);d=random.uniform(16,30);r1,r2=random.uniform(60,260),random.uniform(20,80)
    b+=f'<g><animateMotion dur="{d:.1f}s" begin="{-random.uniform(0,d):.1f}s" repeatCount="indefinite" path="M{f1(x-r1)} {f1(y)}C{f1(x-r1)} {f1(y-r2)} {f1(x+r1)} {f1(y-r2*1.6)} {f1(x+r1)} {f1(y)}C{f1(x+r1)} {f1(y+r2)} {f1(x-r1)} {f1(y+r2*1.4)} {f1(x-r1)} {f1(y)}"/>{crow(random.uniform(.45,1.05))}</g>'
# şimşek: sahnenin yıldırımla aydınlanmış ikinci hâli
css+='@keyframes sim{0%,60%{opacity:0}60.6%{opacity:.72}62%{opacity:.18}63%{opacity:.55}67%,to{opacity:0}}.sm{opacity:0;animation:sim 13s linear infinite}'
bolt="M252 -10L236 62L262 96L228 170L250 204L214 292L232 318L206 392M228 170L176 226L186 262L142 312M250 204L300 262"
b+=image(grade("img/g1.png",0),0,0,W,H,70,'class="sm"')+f'<g class="sm" fill="none" stroke-linejoin="bevel"><path d="{bolt}" stroke="#aebfe8" stroke-width="13" opacity=".22"/><path d="{bolt}" stroke="#dfe8ff" stroke-width="5" opacity=".6"/><path d="{bolt}" stroke="#fff" stroke-width="2.2"/></g>'
# ön tepe + nöbetçi
R=random.Random(4);hl=lambda x:742-150*math.exp(-((x-985)/170)**2)-26*math.exp(-((x-90)/160)**2)+5*math.sin(x*.045)+3*math.sin(x*.13)
P="M-5 810"+"".join(f"L{x} {f1(hl(x)+R.uniform(-3,3))}" for x in range(-5,1210,8))+"V810Z"
defs+=f'<radialGradient id="dkk"><stop offset="0" stop-color="#040405" stop-opacity=".85"/><stop offset=".6" stop-color="#040405" stop-opacity=".45"/><stop offset="1" stop-color="#040405" stop-opacity="0"/></radialGradient><linearGradient id="hl" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0b0607"/><stop offset=".6" stop-color="{BG}"/></linearGradient><linearGradient id="hr"><stop offset="0" stop-color="#c2251b" stop-opacity="0"/><stop offset=".5" stop-color="#e2392a" stop-opacity=".75"/><stop offset="1" stop-color="#c2251b" stop-opacity="0"/></linearGradient><linearGradient id="alt" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{BG}" stop-opacity="0"/><stop offset=".75" stop-color="{BG}" stop-opacity=".92"/><stop offset="1" stop-color="{BG}"/></linearGradient>'
b+=f'<rect y="520" width="{W}" height="280" fill="url(#alt)"/>'
fc,fr=frames(K,985-262,632-566,525,600,2.7,78);css+=fc
b+=f'<ellipse cx="985" cy="420" rx="230" ry="270" fill="url(#gr)" opacity=".20"/>{fr}<path d="{P}" fill="url(#hl)"/><path d="M800 {f1(hl(800))}'+"".join(f"L{x} {f1(hl(x))}" for x in range(808,1180,8))+'" fill="none" stroke="url(#hr)" stroke-width="2"/>'
# yağmur
css+='@keyframes yag{to{transform:translate(-150px,800px)}}'
for i,(n,sw,op,d,l) in enumerate(((150,1,.20,1.15,34),(80,1.6,.26,.8,58))):
    q=random.Random(40+i);pts=[(q.uniform(-40,1400),q.uniform(0,800)) for _ in range(n)];pd="".join(f"M{f1(x)} {f1(y)}l{f1(-l*.1875)} {l}" for x,y in pts);b+=f'<g style="animation:yag {d}s linear infinite" stroke="#cdbfbd" stroke-width="{sw}" opacity="{op}"><path d="{pd}"/><path d="{pd}" transform="translate(150 -800)"/></g>'
b+=ash(34,40,520,1160,780,9,dy=(-320,-120))
# isim: üzerinden ışık geçen dövme çelik
S=1.35;m,Hm,w,h,base=title_metal("Fırat Seçkin",178,S=S,b=13,seed=11);col=iron(m.shape,11,.44)*1.05;al=np.clip(np.maximum(m,gaussian_filter(m,5)*1.5),0,1);fr=[];n=16
for k in range(n):
    lx=(-.35+1.7*k/(n-1))*m.shape[1];c=lit(Hm,col,[((-.45,-.8,.5),(1.65,1.6,1.55),False),((.65,.8,.30),(1.15,.08,.04),False),((lx,m.shape[0]*.1,95,120),(9,8.4,7.6),True)],amb=.09,gloss=26,spec=1.4)
    fr.append(toimg(np.where(m[...,None]>.02,tone(c*.50-.004),np.array([.012,.008,.010])),al))
seq=fr+[fr[0]]*1
fc,fb_=frames(fr,60,558,w,h,4.8,74);css+=fc
b+=f'<ellipse cx="480" cy="690" rx="620" ry="150" fill="url(#dkk)"/>{fb_}'
svg("1-giris",W,H,b,css,defs,"Fırat Seçkin")
