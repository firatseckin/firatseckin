from lib import *
import datetime as dt
from PIL import ImageDraw
SW=dict(gloss=22,spec=1.4)
def cutout(body,w,h,S,hfun,colf,seed,exp=.19,lights=None,amb=.10):
    m=raster(body,w,h,S);H=hfun(m);c=lit(H,colf(m),lights or [((-.55,-.7,.5),(2.2,2.15,2.1),False),((.8,.4,.3),(1.2,.10,.055),False)],amb=amb,**SW)
    return m,H,c
# ================= 9 SEFER: 17 gün, 52 commit =================
W,H=1200,690;S=1.35;css="";defs="";b=heading("17 günlük sefer",600,92)+text("Lobi'nin ilk satırından 2.0 sürümüne: 52 commit",600,150,33,"#cfc6b8",TX,"middle")
DAY={13:2,14:2,16:2,17:1,18:1,20:2,22:1,24:1,25:1,27:18,28:17,29:4};gy=578;x0=92;dx=63.5
hgt=lambda n:84+12.6*n
sp="";tip="";shaft="";bnd=""
for d in range(13,30):
    x=x0+(d-13)*dx
    if d in DAY:
        h=hgt(DAY[d]);y=gy-h;w=5 if DAY[d]<10 else 7;k=1 if DAY[d]<10 else 1.5
        shaft+=f'<path d="M{f1(x-w/2)} {gy+30}V{f1(y)}H{f1(x+w/2)}V{gy+30}Z"/>';tip+=f'<path d="M{f1(x)} {f1(y-46*k)}L{f1(x+11*k)} {f1(y-14*k)}L{f1(x+4*k)} {f1(y+2)}H{f1(x-4*k)}L{f1(x-11*k)} {f1(y-14*k)}Z"/><path d="M{f1(x-9*k)} {f1(y+3)}H{f1(x+9*k)}V{f1(y+9)}H{f1(x-9*k)}Z"/>'
    else: tip+=f'<path d="M{f1(x-4)} {gy+20}L{f1(x-2)} {gy-14}L{f1(x+1)} {gy-22}L{f1(x+3)} {gy-10}L{f1(x+5)} {gy+20}Z"/>'
hh,ww=int(H*S),int(W*S);yy,xx=np.mgrid[0:hh,0:ww]/S
ms=raster(f'<g fill="#fff">{shaft}</g>',W,H,S);mt=raster(f'<g fill="#fff">{tip}</g>',W,H,S);g=fb((hh,ww),18,3)*2.2+fb((hh,ww),4,4)*.8
gm=np.clip((yy-(gy+4*np.sin(xx*.021)+3*np.sin(xx*.067)))/3,0,1);HH=np.where(gm>.5,g,0);HH=np.where(ms>.5,6+bevel(ms,3*S,True),HH);HH=np.where(mt>.5,8+bevel(mt,7*S)*1.3,HH)
col=np.where((mt>.5)[...,None],iron((hh,ww),7,.52)*1.3,np.where((ms>.5)[...,None],np.array([.13,.075,.05])*(1+.3*nz((hh,ww),.8,7,9))[...,None],np.array([.085,.07,.068])*(1+.3*fb((hh,ww),6,8))[...,None]))
hot=[((x0+14*dx)*S,(gy-190)*S,120,250),((x0+15*dx)*S,(gy-170)*S,120,250)]
c=lit(HH,col,[((-.6,-.6,.5),(2.0,1.95,1.95),False),((.85,.2,.32),(1.4,.12,.06),False)]+[(q,(1.4,.20,.08),True) for q in hot],amb=.10,gloss=22,spec=1.2)
sky=np.array([.055,.006,.005])*np.exp(-((xx-(x0+14.5*dx))/420)**2-((yy-360)/250)**2)[...,None]*(1+.25*fb((hh,ww),50,12))[...,None]
M=np.clip(ms+mt+gm,0,1)[...,None];im=tone(np.where(M>.02,c*.20-.002,0)*M+sky*(1-M));im=im+BGc*(1-M)*.85;e=edgefade(ww,hh,110*S,70*S);b=image(toimg(im*e+BGc*(1-e)),0,0,W,H,82)+b
def flag(x,y,l,h,col,i):
    f=lambda t:f"M{x} {y}"+"C"+f"{f1(x+l*.33)} {f1(y+9*math.sin(t))} {f1(x+l*.66)} {f1(y-10*math.sin(t+.8))} {f1(x+l)} {f1(y+7*math.sin(t+1.8))}"+f"L{f1(x+l*.80)} {f1(y+h*.34+6*math.sin(t+1.5))}L{f1(x+l*.95)} {f1(y+h*.58+6*math.sin(t+1.9))}L{f1(x+l*.70)} {f1(y+h*.80+6*math.sin(t+1.2))}"+f"C{f1(x+l*.5)} {f1(y+h-8*math.sin(t+.6))} {f1(x+l*.3)} {f1(y+h+7*math.sin(t+.2))} {x} {f1(y+h)}Z"
    v=";".join(f(6.2832*k/8) for k in range(9));return f'<path d="{f(0)}" fill="{col}" stroke="#1a0302" stroke-width="1.4"><animate attributeName="d" dur="{2.6+i*.3}s" repeatCount="indefinite" values="{v}"/></path>'
for i,(d,l) in enumerate(((27,82),(28,74),(20,40),(13,40))):
    x=x0+(d-13)*dx+3;y=gy-hgt(DAY[d])+14;b+=flag(x,y,l*(-1 if d==27 else 1),46 if d>26 else 28,"#7d0f0c" if i%2==0 else "#5f0b09",i)
for d in range(13,30):
    x=x0+(d-13)*dx;b+=otext(str(d),x,gy+58,30,BONE if d in DAY else DIM,TB,"middle",5)
    if d in DAY: n=DAY[d];big=n>9;b+=otext(str(n),x,gy-hgt(n)-(82 if big else 58),48 if big else 29,"#ff6b4e" if big else "#d8cdbd",TB,"middle",6)
b+=text("Aralık 2026",600,gy+98,28,ASH,TX,"middle")
def note(x,y,l,tx,ty,anc="middle"): return f'<path d="M{x} {y}L{tx} {ty+10}" stroke="#a89f95" stroke-width="1.6" stroke-dasharray="4 5"/>'+otext(l,tx,ty,29,"#e8ddcb",TX,anc,6)
b+=note(x0,gy-hgt(2)-90,"ilk satır",x0+6,340,"middle")+note(x0+7*dx,gy-hgt(2)-90,"adı Lobi oldu",x0+7*dx,316)
for d in(27,28): x=x0+(d-13)*dx;y=gy-hgt(DAY[d])-34;b+=f'<circle cx="{f1(x)}" cy="{f1(y)}" r="70" fill="url(#gr)" style="animation:pulse {2+d%2*.6}s ease-in-out infinite"/>'
b+=ash(40,560,300,1150,600,33,dy=(-300,-100));svg("9-sefer",W,H,b,css,defs,"17 günlük sefer")
# ================= 10 KILIÇ: dil dağılımı =================
W,H=1200,470;S=1.5;b=heading("Kılıcın çeliği",600,92)+text("Altı projede yazılan kodun dil dağılımı",600,148,33,"#cfc6b8",TX,"middle")
bx0,bx1,cy,hw=330,1150,272,33;LN=bx1-bx0;hh,ww=int(H*S),int(W*S);yy,xx=np.mgrid[0:hh,0:ww]/S
blade=f"M{bx0} {cy-hw}L{bx1-90} {cy-hw+6}L{bx1} {cy}L{bx1-90} {cy+hw-6}L{bx0} {cy+hw}Z";ful=f"M{bx0} {cy-8}L{bx0+470} {cy-4}L{bx0+500} {cy}L{bx0+470} {cy+4}L{bx0} {cy+8}Z"
gd=f"M{bx0-30} {cy-104}C{bx0-20} {cy-80} {bx0-16} {cy-40} {bx0-4} {cy-34}H{bx0+16}V{cy+34}H{bx0-4}C{bx0-16} {cy+40} {bx0-20} {cy+80} {bx0-30} {cy+104}L{bx0-44} {cy+96}C{bx0-34} {cy+60} {bx0-38} {cy+30} {bx0-36} {cy}C{bx0-38} {cy-30} {bx0-34} {cy-60} {bx0-44} {cy-96}Z"
mb=raster(f'<path fill="#fff" d="{blade}"/>',W,H,S);mf=raster(f'<path fill="#fff" d="{ful}"/>',W,H,S);mg=raster(f'<path fill="#fff" d="{gd}"/>',W,H,S);mr=raster(f'<rect x="126" y="{cy-15}" width="{bx0-36-126}" height="30" rx="8" fill="#fff"/>',W,H,S);mp_=raster(f'<path fill="#fff" d="M126 {cy}L112 {cy-30}L84 {cy-34}L62 {cy}L84 {cy+34}L112 {cy+30}Z"/>',W,H,S)
en=raster(f'<path fill="#fff" d="{MC.path("C#",bx0+560,cy+17,52)}"/>',W,H,S)
Hh=np.zeros((hh,ww));Hh=np.where(mb>.5,bevel(mb,27*S)*.42-bevel(mf,4*S,True)*.9-bevel(en,2.5*S)*1.2,Hh);Hh=np.where(mr>.5,10+bevel(mr,13*S,True)*.8+3*np.abs(np.sin((xx+yy*.6)*.42)),Hh);Hh=np.where(mg>.5,16+bevel(mg,8*S,True),Hh);Hh=np.where(mp_>.5,14+bevel(mp_,16*S)*.9,Hh)
Hh-=.7*scratches((hh,ww),420,4)*(mb>.5);nick=np.clip(fb((hh,ww),4,14)-1.7,0,1)*(np.abs(yy-cy)>hw-11);Hh-=nick*9*(mb>.5)
col=np.where((mb>.5)[...,None],np.array([.30,.305,.325])*(1+.10*nz((hh,ww),40,.8,3)+.12*fb((hh,ww),14,5))[...,None],np.where((mr>.5)[...,None],np.array([.085,.035,.030])[None,None],iron((hh,ww),6,.5)*1.15))
js=bx0+LN*.928;heat=np.clip((xx-js+26)/60,0,1)*(mb>.5)
rx=xx-bx0;bl=np.clip(fb((hh,ww),26,23)*.8+fb((hh,ww),6,24)*.35-.75,0,1)*(mb>.5)*(xx>js-330);col=col*(1-bl[...,None]*.85)+np.array([.20,.012,.010])*bl[...,None]*.85
c=lit(Hh,col,[((-.35,-.85,.42),(2.4,2.35,2.35),False),((.5,.85,.3),(1.6,.14,.07),False)],amb=.09,gloss=30,spec=1.7);M=np.clip(mb+mg+mr+mp_,0,1)
c=c*.21+heat[...,None]*np.array([1.6,.26,.06])*(.55+.45*np.clip((xx-js)/70,0,1))[...,None]*.55;a=np.clip(np.maximum(M,gaussian_filter(np.roll(M,int(9*S),0),9*S)*.9),0,1)
b+=f'<ellipse cx="1080" cy="{cy}" rx="230" ry="130" fill="url(#gr)" style="animation:pulse 2.8s ease-in-out infinite"/>'+image(toimg(np.where(M[...,None]>.02,tone(c-.002),0),a),0,0,W,H,86)
css='@keyframes par{0%{transform:translateX(-260px)}55%,to{transform:translateX(1150px)}}';defs=f'<clipPath id="bc"><path d="{blade}"/></clipPath><linearGradient id="shn"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".55"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>'
b+=f'<g clip-path="url(#bc)"><rect x="0" y="{cy-60}" width="150" height="120" fill="url(#shn)" transform="skewX(-20)" style="animation:par 6.5s ease-in-out infinite"/></g>'
acc=0
for i,(n,p) in enumerate((("C#",92.8),("JavaScript",4.1),("PlantUML",1.5),("CSS",1.0),("Diğer",.6))):
    m0=bx0+LN*acc/100;acc+=p;m1=bx0+LN*acc/100
    if i: b+=f'<path d="M{f1(m0)} {cy-36}V{cy+36}" stroke="#120202" stroke-width="2.4"/>'
lab=[("C# %92,8",bx0+LN*.46,bx0+LN*.46,34,BONE,"middle"),("JavaScript %4,1",bx0+LN*.948,1160,34,"#ffb08a","end")]
b+=f'<path d="M{bx0+6} {cy+58}H{f1(bx0+LN*.92)}M{bx0+6} {cy+50}V{cy+66}M{f1(bx0+LN*.92)} {cy+50}V{cy+66}" stroke="#a89f95" stroke-width="2"/>'+otext("C# %92,8",bx0+LN*.46,cy+108,44,BONE,TB,"middle",6)
b+=f'<path d="M{f1(bx0+LN*.948)} {cy-34}V{cy-58}" stroke="#ff8a5a" stroke-width="2"/>'+otext("JavaScript %4,1",1160,cy-68,31,"#ffb08a",TB,"end",6)
b+=f'<path d="M{f1(bx0+LN*.985)} {cy+22}V{cy+56}" stroke="#ff8a5a" stroke-width="2"/>'+otext("PlantUML %1,5",1160,cy+88,29,"#ffb08a",TB,"end",6)+otext("CSS %1,0",1160,cy+124,29,"#ffb08a",TB,"end",6)+otext("Diğer %0,6",1160,cy+160,29,"#ffb08a",TB,"end",6)
b+=ash(22,960,230,1170,300,8,dy=(-190,-70));svg("10-kilic",W,H,b,css,defs,"Dil dağılımı")
# ================= 11 MUMLAR: 2026 =================
D={"2026-01-20":5,"2026-02-08":7,"2026-03-11":2,"2026-06-03":2,"2026-06-21":1,"2026-11-29":42,"2026-12-13":3,"2026-12-14":2,"2026-12-16":2,"2026-12-17":1,"2026-12-18":1,"2026-12-20":2,"2026-12-22":1,"2026-12-24":1,"2026-12-25":1,"2026-12-27":18,"2026-12-28":17,"2026-12-29":4,"2026-12-31":4}
W,H=1200,760;S=1.35;hh,ww=int(H*S),int(W*S);yy,xx=np.mgrid[0:hh,0:ww]/S
def pos(d): n=(d-dt.date(2025,12,28)).days;w,r=divmod(n,7);return 600+(w-26.3)*(18.2+.42*r),262+r*62+6,.80+.035*r
Hh=np.zeros((hh,ww));top=np.zeros((hh,ww));st=np.zeros((hh,ww),int)
for r in range(7):
    y=250+r*62;hw=512+r*13;t=(yy>=y)&(yy<y+62)&(abs(xx-600)<hw+(yy-y)*.0);Hh=np.where(t&(yy-y<24),10-(yy-y)*.02,np.where(t,6-(yy-y-24)*.62*S,Hh));top=np.where(t&(yy-y<24),1,top);st=np.where(t,r+1,st)
Hh+=(fb((hh,ww),16,3)*.9+fb((hh,ww),4,4)*.45)*(st>0);cr=np.abs(fb((hh,ww),44,9)+.3*fb((hh,ww),10,10));Hh-=np.clip(1-cr/.035,0,1)*3*(st>0)
col=np.where((st>0)[...,None],np.array([.11,.10,.102])*(1+.22*fb((hh,ww),10,7))[...,None]*(1+.7*top)[...,None],0)
def candle(x,y,h,w,seed):
    X0,X1,Y0,Y1=int((x-w*2)*S),int((x+w*2)*S),int((y-h-4)*S),int((y+5)*S);u=(xx[Y0:Y1,X0:X1]-x);v=(y-yy[Y0:Y1,X0:X1]);r=random.Random(seed);ph=r.uniform(0,6)
    ww_=w*(1+.10*np.sin(v*.35+ph)+.35*np.clip(1-v/5,0,1));to=h-1.5*np.cos(u/w*2)*1.;m=(np.abs(u)<ww_)&(v>-1)&(v<to);Hh[Y0:Y1,X0:X1]=np.where(m,22+S*np.sqrt(np.clip(ww_**2-u**2,0,None))+.5*np.sin(u*2.1+ph)*np.clip(v/h,0,1),Hh[Y0:Y1,X0:X1]);col[Y0:Y1,X0:X1]=np.where(m[...,None],np.array([.42,.34,.26]),col[Y0:Y1,X0:X1]);wax[Y0:Y1,X0:X1]=np.where(m,np.clip(v/h,0,1)**2.2,wax[Y0:Y1,X0:X1])
wax=np.zeros((hh,ww));FL=[];d=dt.date(2026,1,1);R=random.Random(5);items=[]
while d.year==2026: items.append(d);d+=dt.timedelta(1)
for d in sorted(items,key=lambda q:pos(q)[1]):
    x,y,k=pos(d);v=D.get(d.isoformat(),0);x+=R.uniform(-1.5,1.5);y+=R.uniform(4,13)
    if v==0: candle(x,y,R.uniform(3,7),2.6*k,d.toordinal())
    else:
        extra=0 if v<4 else 2 if v<10 else 4 if v<30 else 8
        for q in range(extra): ex=x+(q-(extra-1)/2)*7.4+R.uniform(-1,1);eh=(15+R.uniform(0,16)+min(v,42)*.45)*k;ey=y-5;candle(ex,ey,eh,3.4*k,q);FL.append((ex,ey-eh,.62*k,1.5))
        h=(26+min(v,42)*1.65)*k;w=(4.6+min(v,20)*.12)*k;candle(x,y,h,w,v);FL.append((x,y-h,(.85+min(v,30)*.016)*k,v))
cl=lit(Hh,col,[((-.4,-.7,.5),(.75,.72,.78),False),((.6,.5,.4),(.5,.05,.03),False)],amb=.10,gloss=14,spec=.12)*.20
L=np.zeros((hh,ww));gyy,gxx=np.gradient(gaussian_filter(Hh,.7));
for x,y,k,v in FL:
    rr=(xx-x)**2+((yy-y)*1.15)**2;pw=(.5+.10*min(v,30)**.8);L+=pw*np.exp(-rr/(2*(30+3.6*min(v,30)**.8)**2))
rel=np.clip(1-.45*gyy-.0*gxx,.15,1.8);cl+=col*(L*rel)[...,None]*np.array([1.25,.42,.13])*1.25+ (wax[...,None]*np.array([.9,.33,.10]))*np.clip(L,0,1.3)[...,None]*.62
sky=np.array([.020,.004,.004])*np.exp(-((yy-200)/170)**2)[...,None];im=np.where((st>0)[...,None]|(wax>0)[...,None],cl,sky+np.array([.05,.011,.004])*np.clip(L,0,1.2)[...,None]);im=tone(im-.001);im=np.where(((st>0)|(wax>0))[...,None],im,im+BGc*.85);e=edgefade(ww,hh,70*S,46*S);b=image(toimg(im*e+BGc*(1-e)),0,0,W,H,82);css="";defs=""
b+=heading("2026 nöbeti",600,90)+text("Yanan her mum, katkı yaptığım bir gün. 19 gün, 100'den fazla katkı.",600,140,32,"#cfc6b8",TX,"middle")
css+='.a{transform-box:fill-box;transform-origin:50% 100%}@keyframes al{0%,to{transform:scale(1,1) skewX(0)}22%{transform:scale(.88,1.13) skewX(4deg)}48%{transform:scale(1.06,.92) skewX(-5deg)}74%{transform:scale(.94,1.08) skewX(3deg)}}'
for i,(x,y,k,v) in enumerate(FL): b+=f'<g transform="translate({f1(x)} {f1(y+1)})scale({k:.2f})"><circle cy="-9" r="{30+min(v,20)*.8:.0f}" fill="url(#ge)" opacity=".5" style="animation:pulse {R.uniform(1.2,2.6):.1f}s ease-in-out {-R.uniform(0,2):.1f}s infinite"/><path class="a" d="M0 2C-6 0 -7 -8 -3 -14C-1 -18 0 -21 1 -26C3 -19 7 -14 6 -7C6 -2 3 2 0 2Z" fill="#ff9a3a" style="animation:al {R.uniform(.5,1.0):.2f}s ease-in-out {-R.uniform(0,1):.2f}s infinite"/><path class="a" d="M0 1C-3 0 -3 -5 -1 -9C0 -11 0 -13 1 -15C2 -11 4 -8 3 -4C3 -1 2 1 0 1Z" fill="#fff3cf" style="animation:al .7s ease-in-out {-R.uniform(0,1):.2f}s infinite"/></g>'
for i,mn in enumerate("Oca Şub Mar Nis May Haz Tem Ağu Eyl Eki Kas Ara".split()): b+=text(mn,130+i*85.5,726,30,"#b8aea2",TX,"middle")
x,y,k=pos(dt.date(2026,11,29));b+=f'<path d="M{f1(x-16)} {f1(y-74)}L{f1(x-60)} {f1(y-84)}H{f1(x-78)}" fill="none" stroke="#e0b48a" stroke-width="1.8"/>'+otext("29 Kasım: 42 katkı",x-88,y-74,31,"#ffc79a",TB,"end",7)
b+=ash(22,120,300,1120,700,12,dy=(-200,-70));svg("11-nobet-2026",W,H,b,css,defs,"2026 nöbeti")
