from lib import *
import datetime as dt
from PIL import ImageDraw
from scipy.ndimage import gaussian_filter
D={"2026-01-20":5,"2026-02-08":7,"2026-03-11":2,"2026-06-03":2,"2026-06-21":1,"2026-11-29":42,"2026-12-13":3,"2026-12-14":2,"2026-12-16":2,"2026-12-17":1,"2026-12-18":1,"2026-12-20":2,"2026-12-22":1,"2026-12-24":1,"2026-12-25":1,"2026-12-27":18,"2026-12-28":17,"2026-12-29":4,"2026-12-31":3}
W,H=1200,690;S=1.4;R=random.Random(6);g=np.random.default_rng(6);BGc=np.array([13,17,23])/255
def pos(d):
    n=(d-dt.date(2025,12,28)).days;w,r=divmod(n,7);k=.86+.30*r/6
    return 600+(w-26.6)*20.0*(.94+.09*r/6)+math.sin(n*1.7)*3,336+r*41+math.sin(n*2.3)*5,k
hh,ww=int(H*S),int(W*S);yy,xx=np.mgrid[0:hh,0:ww]/S
im=np.zeros((hh,ww,3))+BGc
def nz(sx,sy): a=gaussian_filter(g.random((hh,ww)),(sy,sx));return (a-a.mean())/a.std()
hz=262+10*np.sin(xx/170)+7*np.sin(xx/61+1)
sk=np.clip((hz-yy)/190,0,1);im+=np.array([.03,.12,.13])*((1-sk)**2)[...,None]*(yy<hz)[...,None]
im+=(gaussian_filter((g.random((hh,ww))>.9993)*g.random((hh,ww)),.8)*2.4*(yy<hz-10))[...,None]*np.array([.8,.95,1])
gr=np.clip((yy-hz)/60,0,1);im=np.where((yy>=hz)[...,None],BGc*(1-.0)+np.array([.004,.045,.045])*(1+.35*nz(30,8))[...,None],im)
pic=Image.fromarray((im.clip(0,1)*255).astype("uint8"));dr=ImageDraw.Draw(pic)
FL=[(pos(dt.date.fromisoformat(k)),v,k) for k,v in D.items()]
def lit(x,y): return sum(min(1.4,(v**.5)*.34)*math.exp(-((x-p[0])**2+((y-p[1])*1.5)**2)/(46+13*v**.5)**2) for p,v,_ in FL)
bl=sorted((R.uniform(262,676),R.uniform(-10,1210)) for _ in range(15000))
for y,x in bl:
    h0=262+10*math.sin(x/170)+7*math.sin(x/61+1)
    if y<h0-2: continue
    k=.35+1.0*(y-262)/400;h=R.uniform(10,26)*k;l=R.uniform(-.45,.45)*h;q=R.uniform(.55,1.25)*(.55+.5*k);L=min(1.6,lit(x,y));c=[int(255*min(1,v)) for v in(q*.045+L*.42*q,q*.125+L*.40*q,q*.125+L*.20*q)]
    dr.polygon([((x-1.1*k)*S,y*S),((x+l*.35)*S,(y-h*.6)*S),((x+l)*S,(y-h)*S),((x+l*.35+1.1*k)*S,(y-h*.5)*S),((x+1.1*k)*S,y*S)],fill=tuple(c))
a=np.asarray(pic).astype(float)/255;sm=lambda v:np.clip(v,0,1)**2*(3-2*np.clip(v,0,1));m=(sm(xx/150)*sm((W-xx)/150)*sm((H-yy)/70)*sm(yy/60))[...,None];a=a*m+BGc*(1-m)
b=image(Image.fromarray((a*255).clip(0,255).astype("uint8")),0,0,W,H,80);css="";defs=""
b+=heading("2026 günlüğü",600,88)+text("Her çiçek, katkı yaptığım bir gün.",600,150,36,"#dfeae8",GR,"middle")
# katkısız günler: küçük tomurcuklar
d=dt.date(2026,1,1);bud=""
while d.year==2026:
    if d.isoformat() not in D: x,y,k=pos(d);bud+=f"M{f1(x-1.8*k)} {f1(y-13*k)}h{f1(3.6*k)}v{f1(3.6*k)}h-{f1(3.6*k)}z"
    d+=dt.timedelta(1)
b+=f'<path d="{bud}" fill="#8fd9cb" opacity=".33"/>'
css+='@keyframes ac{0%,to{transform:rotate(-3deg)}50%{transform:rotate(3deg)}}.f{transform-box:fill-box;transform-origin:50% 100%}'
pal=[("#ffe3a3","#f2a24a"),("#d9fff3","#4fd0b6"),("#ffd3dc","#e36f8b"),("#efe0ff","#a978e6")]
for i,(a_,b_) in enumerate(pal): defs+=f'<radialGradient id="p{i}" gradientUnits="userSpaceOnUse" cx="0" cy="0" r="30"><stop offset="0" stop-color="{a_}"/><stop offset="1" stop-color="{b_}"/></radialGradient><radialGradient id="q{i}"><stop offset="0" stop-color="{b_}" stop-opacity=".75"/><stop offset=".4" stop-color="{b_}" stop-opacity=".22"/><stop offset="1" stop-color="{b_}" stop-opacity="0"/></radialGradient>'
for i,((x,y,k),v,key) in enumerate(sorted(FL,key=lambda t:t[0][1])):
    z=(.40+.155*v**.5)*k;st=(34+7.5*v**.5)*k;c=i%4 if v<40 else 0;l=R.uniform(-8,8);n=6 if v<10 else 9
    pt="".join(f'<path transform="rotate({360*j/n:.0f})" d="M0 0C-11 -8 -10 -24 0 -32C10 -24 11 -8 0 0Z"/>' for j in range(n))
    p2="".join(f'<path transform="rotate({360*(j+.5)/n:.0f})scale(.62)" d="M0 0C-11 -8 -10 -24 0 -32C10 -24 11 -8 0 0Z"/>' for j in range(n))
    b+=f'<g class="f" style="animation:ac {4+i%5*.6:.1f}s ease-in-out {-i*.7:.1f}s infinite"><path d="M{f1(x)} {f1(y)}Q{f1(x+l)} {f1(y-st*.5)} {f1(x)} {f1(y-st)}" stroke="#5fae8c" stroke-width="{2.2*k:.1f}" fill="none"/><path d="M{f1(x+l*.4)} {f1(y-st*.35)}q{f1(12*z+6)} {f1(-10*z-4)} {f1(18*z+6)} {f1(-2)}q{f1(-9*z)} {f1(9*z)} {f1(-18*z-6)} 2Z" fill="#3f8a70"/><g transform="translate({f1(x)} {f1(y-st)})"><circle r="{f1(92*z)}" fill="url(#q{c})" style="animation:pulse {3+i%4*.5:.1f}s ease-in-out {-i*.5:.1f}s infinite"/><g transform="scale({z:.2f} {z*.9:.2f})"><g fill="url(#p{c})" stroke="#fff" stroke-opacity=".35" stroke-width=".8">{pt}</g><g fill="{pal[c][0]}" opacity=".92">{p2}</g><circle r="6" fill="#fff8e0"/></g></g></g>'
MO="Oca Şub Mar Nis May Haz Tem Ağu Eyl Eki Kas Ara".split()
for i,mn in enumerate(MO): x,_,_=pos(dt.date(2026,i+1,15));b+=text(mn,x,660,30,"#bcd0cf",GR,"middle")
x,y,k=pos(dt.date(2026,11,29));b+=f'<path d="M{f1(x-34)} 262L{f1(x-86)} 226H{f1(x-104)}" fill="none" stroke="{GOLD}" stroke-width="1.8"/><circle cx="{f1(x-34)}" cy="262" r="3.6" fill="{GOLD}"/>'+text("29 Kasım: 42 katkı",x-114,236,34,GOLD,GRB,"end")
b+=motes(34,80,320,1120,640,15,dy=(-200,-60),r=(4,11))
svg("9-gunluk",W,H,b,css,defs,"2026 günlüğü")
# ================= BAŞARIMLAR =================
W,H=1200,480;b=heading("Başarımlar",600,88);css="";defs='<radialGradient id="md"><stop offset="0" stop-color="#26394a"/><stop offset="1" stop-color="#0a1118"/></radialGradient>'
ic=[f'<path d="M-24 -36H24M-24 36H24M-18 -36C-18 -12 -4 -8 -4 0C-4 8 -18 12 -18 36M18 -36C18 -12 4 -8 4 0C4 8 18 12 18 36" fill="none" stroke="{GOLD2}" stroke-width="4.5" stroke-linecap="round"/><path d="M-13 -22H13C10 -12 3 -9 0 -4C-3 -9 -10 -12 -13 -22ZM-15 33C-12 20 -4 20 0 14C4 20 12 20 15 33Z" fill="{GOLD}"/><path d="M0 -4V20" stroke="{GOLD}" stroke-width="2.4" stroke-dasharray="4 4"><animate attributeName="stroke-dashoffset" values="8;0" dur=".7s" repeatCount="indefinite"/></path>',
f'<g fill="none" stroke="{GOLD2}" stroke-width="4" stroke-linejoin="round"><path d="M-34 14L0 28L34 14V24L0 38L-34 24Z" fill="#7a3440"/><path d="M-34 -6L0 8L34 -6V6L0 20L-34 6Z" fill="#2f6f6a"/><path d="M-34 -24L0 -38L34 -24V-14L0 0L-34 -14Z" fill="#3a4a9a"/><path d="M-34 -24L0 -10L34 -24"/></g>',
f'<path d="M0 -40C6 -24 26 -14 26 10C26 28 14 38 0 38C-14 38 -26 28 -26 10C-26 -2 -18 -8 -14 -18C-10 -8 -6 -8 -4 -14C-2 -24 -4 -32 0 -40Z" fill="#e8863a" stroke="{GOLD2}" stroke-width="3.4"/><path d="M0 -4C4 6 13 10 13 21C13 30 7 34 0 34C-7 34 -13 30 -13 21C-13 12 -4 8 0 -4Z" fill="#ffe7a8" class="c" style="animation:pulse 1.1s infinite"/>',
f'<path d="M-24 22C-20 -8 -4 -34 22 -38C12 -20 14 2 26 22Z" fill="#5f8296" stroke="{GOLD2}" stroke-width="3.6" stroke-linejoin="round"/><path d="M-2 -8C2 -16 6 -22 12 -28" stroke="#cfe3ea" stroke-width="3" fill="none" stroke-linecap="round"/><path d="M-42 24Q-32 14 -21 24T0 24T21 24T42 24M-32 36Q-22 27 -11 36T11 36T32 36" fill="none" stroke="{TEAL}" stroke-width="4" stroke-linecap="round"><animateTransform attributeName="transform" type="translate" values="-4 0;4 0;-4 0" dur="2.6s" repeatCount="indefinite"/></path>']
T=[("17 günde Lobi","52 commit ile bitti"),("6 C# projesi","hepsi GitHub'da açık"),("100+ katkı","2026 yılı boyunca"),("Pull Shark","GitHub rozeti")]
leaf="".join(f'<path transform="rotate({s*(a)})translate(0 -96)rotate({s*62})" d="M0 -15C8 -6 7 6 0 14C-7 6 -8 -6 0 -15Z"/>' for s in(-1,1) for a in range(28,172,16))
for i,(a,c) in enumerate(T):
    x=158+i*295;b+=f'<g transform="translate({x} 256)"><g opacity=".55">'+spin("".join(f'<path transform="rotate({q})" d="M-9 -60L0 -132L9 -60Z" fill="#f3cd86" opacity=".32"/>' for q in range(0,360,24)),40+i*6,i%2==1)+f'</g><circle r="135" fill="url(#gg)" opacity=".7" style="animation:pulse {4+i*.4}s ease-in-out {-i}s infinite"/><g fill="url(#gold)" stroke="#6b4316" stroke-width="1">{leaf}</g><circle r="80" fill="#4a2f12"/><circle r="77" fill="url(#gold)"/><circle r="66" fill="url(#md)" stroke="#6b4316" stroke-width="3"/>'+spin(runering(71.500,26,7,60+i,"#5d3a12",1,1.5),50)+f'<g>{ic[i]}</g><path d="M0 -100L9 -88L0 -76L-9 -88Z" fill="#d6fff5" stroke="{GOLDD}" stroke-width="2"/></g>'
    b+=text(a,x,418,44,"url(#gold)",GO,"middle")+text(c,x,456,30,"#cddadb",GR,"middle")
svg("10-basarimlar",W,H,b,css,defs,"Başarımlar")
