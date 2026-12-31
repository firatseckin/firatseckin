from lib import *
from PIL import ImageDraw
from sov import sov
FR=[Image.open(f"img/f{i}.png") for i in range(24)]
fill=lambda q,w,h,s:raster(f'<g fill="#fff">{q}</g>',w,h,s)
# ================= 12 BAŞARILARIM: zincirli kalkanlar =================
W,H=1200,620;css="";defs="";b=heading("Başarılarım",600,92)
SHD="M22 30C60 40 100 34 130 14C160 34 200 40 238 30V150C238 226 190 276 130 306C70 276 22 226 22 150Z"
SHI="M42 54C74 60 106 54 130 40C154 54 186 60 218 54V150C218 212 180 254 130 280C80 254 42 212 42 150Z"
IK={"kum":[('<path d="M82 84H178V98H82ZM82 214H178V228H82Z"/>',6),('<path d="M92 100H168C168 132 146 146 140 156C146 166 168 180 168 212H92C92 180 114 166 120 156C114 146 92 132 92 100Z"/>',15),('-<path d="M104 110H156C152 130 138 140 130 150C122 140 108 130 104 110Z"/>',7)],
"kilic":[('<g id="k"><path transform="rotate(38 130 156)" d="M121 222V92L130 70L139 92V222Z"/><path transform="rotate(38 130 156)" d="M98 214H162V226H98ZM125 226H135V252H125Z"/></g>',8),('<path transform="rotate(-38 130 156)" d="M121 222V92L130 70L139 92V222ZM98 214H162V226H98ZM125 226H135V252H125Z"/>',8)],
"alev":[('<path d="M132 74C142 104 178 124 176 172C174 206 154 226 130 228C104 226 86 204 86 176C86 156 98 146 102 128C110 138 116 142 118 150C126 130 122 100 132 74Z"/>',17),('-<path d="M131 158C138 174 152 182 150 200C148 214 140 220 130 220C120 220 111 212 111 199C112 184 124 176 131 158Z"/>',9)],
"yuzgec":[('<path d="M88 196C92 150 122 98 176 84C158 116 158 152 184 196Z"/>',17),('<path d="M62 204Q76 190 91 204T120 204T149 204T178 204T204 204M74 226Q88 212 103 226T132 226T161 226T188 226" fill="none" stroke="#fff" stroke-width="8" stroke-linecap="round"/>',5),('-<path d="M118 160C126 138 138 122 152 112M132 176C138 160 146 148 156 140" fill="none" stroke="#fff" stroke-width="3"/>',3)]}
T=[("kum","17 gün","52 commit ile Lobi"),("kilic","6 proje","C#, hepsi GitHub'da"),("alev","100+ katkı","2026 yılı boyunca"),("yuzgec","Pull Shark","GitHub rozeti")]
s=1.1
for i,(k,t,d) in enumerate(T):
    w,h=260,320;m=fill(f'<path d="{SHD}"/>',w,h,s);inn=fill(f'<path d="{SHI}"/>',w,h,s);rv=fill("".join(f'<circle cx="{x}" cy="{y}" r="5"/>' for x,y in((33,48),(227,48),(130,27),(33,150),(227,150),(56,218),(204,218),(130,292),(34,98),(226,98))),w,h,s)
    Hh=bevel(m,8*s,True)-bevel(inn,6*s)*.95+bevel(rv,4*s,True)*1.4;em=np.zeros(m.shape,bool)
    for q,z in IK[k]:
        n=q[0]=="-";q=q[1:] if n else q;a=fill(q,w,h,s);B=bevel(a,z*s,True);Hh=Hh-B*1.3 if n else Hh+B*1.15
        if not n: em|=a>.5
    Hh-=.6*scratches(m.shape,110,60+i);Hh+=.3*fb(m.shape,3,60+i)*(m>.5)
    col=iron(m.shape,60+i,.56)*1.1;col=np.where(em[...,None],np.array([.44,.38,.32])*(1+.2*fb(m.shape,6,70+i))[...,None],col);al=np.clip(np.maximum(m,gaussian_filter(np.roll(m,9,0),12)*.95),0,1);fr=[];n=10
    for j in range(n):
        q=6.2832*j/n;c=lit(Hh,col,[((math.cos(q-1.9)*.8,-.35+math.sin(q-1.9)*.6,.5),(2.3,2.25,2.2),False),((math.cos(q+1.2),math.sin(q+1.2),.32),(1.6,.14,.07),False)],amb=.10,gloss=20,spec=1.4,ao=5);fr.append(toimg(np.where(m[...,None]>.02,tone(c*.16-.0015),0),al))
    cx=160+i*293;fc,fb_=frames(fr,cx-130,158,w,h,5.6,68,i*1.1);css+=fc
    ch="".join(f'<path d="M{cx+sx*70} 122V{190}" stroke="{c_}" stroke-width="{sw}" {ex}/>' for sx in(-1,1) for c_,sw,ex in(("#060607",10,""),("#6f6963",6.5,'stroke-dasharray="10 4" stroke-linecap="round"'),("#b9b0a4",1.4,'stroke-dasharray="8 6"')))
    b+=f'<circle cx="{cx}" cy="320" r="190" fill="url(#gr)" opacity=".42" style="animation:pulse {4+i*.5}s ease-in-out {-i}s infinite"/><g style="transform-origin:{cx}px 122px;animation:sway {6+i*.6}s ease-in-out {-i*1.4}s infinite">{ch}{fb_}</g>'
    b+=text(t,cx+2,535,56,"#000",MC,"middle",extra='opacity=".8"')+text(t,cx,532,56,"url(#ct)",MC,"middle")+text(d,cx,576,30,"#cfc6b8",TX,"middle")
b=f'<path d="M30 122H1170" stroke="#050506" stroke-width="16"/><path d="M30 121H1170" stroke="#57504b" stroke-width="10"/><path d="M30 117.500H1170" stroke="#9c938a" stroke-width="1.6"/>'.replace("122H","134H").replace("121H","133H").replace("117.500H","129H")+b
b+=ash(20,60,300,1140,560,14,dy=(-200,-70));svg("12-basarilar",W,H,b,css,defs,"Başarılarım")
# ================= 13 SIRADAKİ SAVAŞLAR: demir kapı =================
W,H=1200,850;S=1.3;hh,ww=int(H*S),int(W*S);yy,xx=np.mgrid[0:hh,0:ww]/S;R=random.Random(4);X0,X1,Y0,Y1=50,1150,140,822
pl=91.7;ix=((xx-X0)//pl).astype(int).clip(0,20);f=(xx-X0)%pl;tone_=np.array([R.uniform(.75,1.2) for _ in range(21)])[ix]
sh=(hh,ww);w1=nz(sh,14,90,1)*9;ringp=np.sin(((xx+w1+ix*37)*.72)+nz(sh,5,140,2)*1.8);Hh=ringp*1.3+nz(sh,.7,30,3)*.8;Hh-=np.exp(-(np.minimum(f,pl-f)/2.4)**2)*9
col=(np.array([.105,.066,.050])*(1+.35*nz(sh,.7,40,5))[...,None]*tone_[...,None])
band="".join(f'<path d="M{X0} {y}H{X1}V{y+44}H{X0}Z"/>' for y in(172,746))+f'<path fill-rule="evenodd" d="M{X0} {Y0}H{X1}V{Y1}H{X0}ZM{X0+24} {Y0+24}V{Y1-24}H{X1-24}V{Y0+24}Z"/>'
mb=fill(band,W,H,S);rv=fill("".join(f'<circle cx="{f1(X0+46+i*91.6)}" cy="{y}" r="9"/>' for i in range(12) for y in(194,768)),W,H,S)
Hh=np.where(mb>.5,9+bevel(mb,5*S,True)+bevel(rv,9*S,True)*1.2+.4*fb(sh,3,6),Hh);col=np.where((mb>.5)[...,None],iron(sh,9,.6)*1.05,col);Hh-=.8*scratches(sh,260,8)
ins=(xx>X0)&(xx<X1)&(yy>Y0)&(yy<Y1);bl=np.clip(fb(sh,34,40)*.7+nz(sh,3,60,41)*.6-1.1,0,1)[...,None];col=col*(1-bl*.7)+np.array([.10,.008,.007])*bl*.7
sd=gaussian_filter(np.roll(mb,int(6*S),0),6*S)*(1-mb)
c=lit(Hh,col,[((-.4,-.8,.5),(1.3,1.25,1.25),False),((90*S,420*S,110,330),(3.6,1.05,.32),True),((1110*S,420*S,110,330),(3.6,1.05,.32),True)],amb=.09,gloss=18,spec=.6)*(1-.7*sd[...,None])
im=np.where(ins[...,None],tone(c*.30-.002),BGc);b=image(toimg(im),0,0,W,H,82);css="";defs=""
b+=heading("Sıradaki savaşlar",600,92)
def paper(w,h,sd):
    q=random.Random(sd);k=2;m=Image.new("L",(w*k,h*k));P=[]
    def edge(a,bb,n):
        for i in range(n): t=i/n;j=6 if q.random()<.12 else 0;P.append(((a[0]+(bb[0]-a[0])*t+q.uniform(-3.6,3.6)+4*math.sin(t*9+sd))*k,(a[1]+(bb[1]-a[1])*t+q.uniform(-3.6,3.6)+4*math.sin(t*7+sd))*k))
    edge((12,12),(w-12,12),46);edge((w-12,12),(w-12,h-14),60);edge((w-12,h-14),(12,h-14),46);edge((12,h-14),(12,12),60);ImageDraw.Draw(m).polygon(P,fill=255)
    M=np.asarray(m.resize((w,h),Image.LANCZOS)).astype(float)/255;n1=fb((h,w),22,sd);n2=nz((h,w),1.1,1.1,sd+3);ed=np.clip(gaussian_filter(M,17)*2-1,0,1)
    burn=np.clip((1-ed)*1.25+.16*n1-.05,0,1);v=.66+.05*n1+.025*n2;cc=np.array([.86,.76,.60])*v[...,None];cc=cc*(1-burn[...,None]**1.3*.93);rim=np.clip(1-np.abs(ed-.10)/.09,0,1)*.0;return toimg(cc,M)
IL=["""<path d="M-62 58L46 -54L58 -58L54 -46L-54 66M-40 32L-24 48M-48 22L-14 56M-66 66L-56 76M62 58L-46 -54L-58 -58L-54 -46L54 66M40 32L24 48M48 22L14 56M66 66L56 76"/><path d="M-54 56L48 -50M54 56L-48 -50" stroke-width="1.3"/><path d="M0 -84L6 -66L0 -56L-6 -66ZM0 34V74M-8 40H8M-5 48H5" /><path d="M-78 0H-58M58 0H78" stroke-width="1.6"/>""",
"""<path d="M-30 72L-24 -30H24L30 72ZM-32 -30V-46H-20V-38H-8V-46H8V-38H20V-46H32V-30ZM0 -46V-84L24 -76L0 -68M-8 -8V8H8V-8C8 -16 -8 -16 -8 -8ZM-9 72V52C-9 40 9 40 9 52V72"/><path d="M-29 58C-46 52 -44 40 -28 36M28 42C46 34 44 22 26 18M-26 18C-44 12 -42 0 -25 -4M-72 72H72" /><path d="M-20 -20V60M-14 -24V-14M-15 18V48M14 -22V-6M15 14V40M20 -20V52" stroke-width="1.2"/><path d="M-64 -40L-56 -46L-50 -40L-44 -46L-36 -40M42 -58L50 -64L56 -58L62 -64L70 -58" stroke-width="2"/>""",
"""<path d="M-80 72L-44 -4L-26 22L6 -62L34 4L46 -14L80 72Z"/><path d="M6 -62L0 -34L10 -20L2 4L16 28M-44 -4L-40 20L-50 34M46 -14L44 14L54 30"/><path d="M12 -44L20 -14M18 -28L28 6M-38 12L-30 32M50 0L60 30M56 14L68 48M24 10L38 44M34 24L50 62" stroke-width="1.3"/><path d="M6 -62V-88M-2 -80H14"/><path d="M-12 72C-14 58 6 54 2 42C-2 32 -14 32 -10 20" stroke-dasharray="5 6"/>"""]
Q=[("Idle RPG","Telefon ve PC için kendi oyunum.",-1.8),("Roblox parkuru","ASMR sesli, tırmandıkça açılan bir kule.",1.1),("Ustalık","Oyun geliştirme ve yapay zekâda derinleşmek.",-.8)]
# hançer
DG='<path d="M-6 -46H6V0L0 34L-6 0Z"/><path d="M-26 -52C-20 -58 20 -58 26 -52C26 -44 20 -44 14 -46H-14C-20 -44 -26 -44 -26 -52Z"/><path d="M-5 -88H5V-52H-5Z"/><circle cy="-94" r="9"/>'
dm=fill(f'<g transform="translate(45 112)">{DG}</g>',90,150,2);dh=bevel(dm,8*2)*1.2;dc=lit(dh,iron(dm.shape,33,.45)*1.4,[((-.5,-.7,.5),(2.2,2.1,2.1),False),((.8,.3,.3),(1.8,.5,.18),False)],amb=.10,gloss=24,spec=1.6);da=np.clip(np.maximum(dm,gaussian_filter(np.roll(np.roll(dm,8,0),7,1),6)*.8),0,1);DI=toimg(np.where(dm[...,None]>.02,tone(dc*.30),0),da)
css+='@keyframes sal{0%,to{transform:rotate(-.7deg)}50%{transform:rotate(.9deg)}}'
for i,(t,d,ro) in enumerate(Q):
    w,h=316,500;cx=250+i*350;y=226+(i%2)*16;pa=paper(w,h,30+i);sa=np.zeros((h+60,w+60));sa[30:h+30,30:w+30]=np.asarray(pa)[...,3]/255.;sh_=toimg(np.zeros((h+60,w+60,3)),gaussian_filter(sa,10)*.85)
    o=image(sh_,-w/2-22,2,w+60,h+60,60)+image(pa,-w/2,0,w,h,84)+f'<g transform="translate(0 146)scale(1.0)" fill="none" stroke="#1d0f0a" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round">{IL[i]}</g>'
    z=52
    while MC.w(t,z)>250: z-=1
    o+=text(t,0,276,z,"#4a0a08",MC,"middle")+'<path d="M-104 292L0 289L104 292L0 295Z" fill="#4a0a08"/>'
    for j,l in enumerate(balance(d,30,248,TB)): o+=text(l,0,330+j*37,30,"#1d0f0a",TB,"middle")
    ang=np.linspace(0,6.283,44);bl_="M"+"L".join(f"{f1((29+4*math.sin(a*5+i)+3*math.sin(a*3))*math.cos(a))} {f1((29+4*math.sin(a*5+i)+3*math.sin(a*3))*math.sin(a))}" for a in ang)+"Z"
    o+=f'<g transform="translate({(82,-84,84)[i]} 466)"><path d="M-5 24C-4 42 -8 52 -4 66C0 74 5 66 3 54C2 42 6 34 6 24Z" fill="#5c0806"/><path d="{bl_}" transform="translate(2 5)" opacity=".5"/><path d="{bl_}" fill="#6e0b09"/><circle r="20" fill="none" stroke="#2a0302" stroke-width="3"/><path d="M0 -13L4 -3H13L6 3L8 13L0 7L-8 13L-6 3L-13 -3H-4Z" fill="#3c0504"/><path d="M-19 -15Q-8 -26 8 -24" stroke="#e8836c" stroke-opacity=".6" stroke-width="2.6" fill="none" stroke-linecap="round"/></g>'
    b+=f'<g transform="translate({cx} {y})rotate({ro})"><g style="transform-origin:0 34px;animation:sal {7+i}s ease-in-out {-i*2}s infinite">{o}</g></g>'+image(DI,cx-45,y-78,90,150,86)
# meşaleler
fc,fb_=frames([q.resize((60,82)) for q in FR],-28,-78,56,82,1.6,62);css+=fc
for x in(78,1122): b+=f'<g transform="translate({x} 452)"><circle cy="-34" r="190" fill="url(#gr)" opacity=".8" style="animation:pulse {1.7 if x<600 else 2.1}s ease-in-out infinite"/><path d="M-6 8L-4 116H4L6 8Z" fill="#1a100c" stroke="#5b3a28" stroke-width="1.2"/><path d="M-20 -8H20L13 16H-13Z" fill="#16161a" stroke="#8a827a" stroke-width="1.6"/><path d="M-20 -8L-24 -22M20 -8L24 -22M-7 -8V-20M7 -8V-20" stroke="#8a827a" stroke-width="3"/>{fb_}</g>'
b+=ash(30,60,260,1140,800,45,dy=(-260,-90));svg("13-savaslar",W,H,b,css,defs,"Sıradaki savaşlar")
# ================= 14 NÖBET =================
W,H=1200,672;css="";a=np.asarray(Image.open("img/nobet.png").convert("RGB")).astype(float)/255;h,w=a.shape[:2];bl=np.dstack([gaussian_filter(a[...,i],w/60) for i in range(3)]);a=1-(1-a)*(1-bl*.3);a+=np.random.default_rng(2).normal(0,.009,(h,w,1));e=edgefade(w,h,w*.07,h*.10);b=image(toimg(np.clip(a,0,1)*e+BGc*(1-e)),0,0,W,H,84)
import subprocess;subprocess.run(["python3","nkare.py"],check=True)
fx,fy=734,610;b+=f'<circle cx="{fx}" cy="{fy-60}" r="330" fill="url(#gr)" opacity=".55" style="animation:pulse 1.7s ease-in-out infinite"/><circle cx="{fx}" cy="{fy-50}" r="150" fill="url(#ge)" opacity=".35" style="animation:pulse .9s ease-in-out infinite"/>'
fc,fb_=frames(FR,fx-86,fy-196,172,210,1.6,72);css+=fc;b+=fb_
fc,fb_=frames([Image.open(f"img/n{i}.png") for i in range(14)],250,130,420,560,3.0,78);css+=fc;b+=f'<ellipse cx="455" cy="652" rx="130" ry="16" fill="#000" opacity=".6"/>{fb_}'
rr=random.Random(2);gl=lambda x:628+9*math.sin(x*.013)+5*math.sin(x*.05)
defs='<linearGradient id="on" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0a0606"/><stop offset=".7" stop-color="'+BG+'"/></linearGradient>'
b+='<path fill="url(#on)" d="M0 680V'+f1(gl(0))+"".join(f"L{x} {f1(gl(x)+rr.uniform(-4,4))}" for x in range(0,1201,9))+'V680Z"/>'
q=random.Random(8)
css+='@keyframes kv{0%{transform:translate(0,0);opacity:0}8%{opacity:1}to{transform:translate(var(--dx),var(--dy));opacity:0}}@keyframes kr{0%{transform:translate(0,0);opacity:0}10%,85%{opacity:.75}to{transform:translate(var(--dx),720px);opacity:0}}'
for _ in range(36): d=q.uniform(2.2,5);b+=f'<circle cx="{f1(fx+q.uniform(-34,34))}" cy="{fy-70}" r="{q.uniform(1.2,2.8):.1f}" fill="{q.choice(("#ffd27a","#ff9a4a","#fff0c0"))}" style="--dx:{f1(q.uniform(-60,190))}px;--dy:{f1(q.uniform(-420,-160))}px;animation:kv {d:.1f}s ease-out {-q.uniform(0,d):.1f}s infinite"/>'
for _ in range(70): d=q.uniform(8,17);b+=f'<circle cx="{f1(q.uniform(-60,1200))}" cy="-10" r="{q.uniform(1,2.8):.1f}" fill="#b3aaa3" style="--dx:{f1(q.uniform(20,170))}px;animation:kr {d:.1f}s linear {-q.uniform(0,d):.1f}s infinite"/>'
S=1.35;tm,Hm,w,h,base=title_metal("Nöbet sürüyor",92,S=S,b=8,seed=25);c=lit(Hm,iron(tm.shape,25,.44)*1.15,[((-.5,-.8,.55),(2.3,2.2,2.1),False),((.7,.7,.3),(1.6,.35,.12),False)],amb=.08,gloss=24,spec=1.5);al=np.clip(np.maximum(tm,gaussian_filter(tm,5)*1.6),0,1);b+=image(toimg(np.where(tm[...,None]>.02,tone(c*.46-.004),np.array([.01,.01,.012])),al),600-w/2,112-base,w,h,82)
svg("14-nobet",W,H,b,css,defs,"Nöbet sürüyor")
# ================= 15-16 MEKTUPLAR =================
for i,(fn,t,ic) in enumerate((("15-linkedin","LinkedIn","M-12 13L-2 0M-8 8C-10 -4 0 -14 14 -14C14 -2 6 8 -6 7M-2 0L8 -8"),("16-eposta","E-posta","M-14 -10H14V11H-14ZM-14 -10L0 3L14 -10"))):
    W,H=600,290;S=1.6;w,h=480,212;m=fill(f'<path d="M8 8H{w-8}V{h-8}H8Z"/>',w,h,S);fl=fill(f'<path d="M8 8H{w-8}L{w/2+16} {h*.56}Q{w/2} {h*.62} {w/2-16} {h*.56}Z"/>',w,h,S);sg=raster(f'<path d="M8 {h-8}L{w*.36} {h*.44}M{w-8} {h-8}L{w*.64} {h*.44}" stroke="#fff" stroke-width="3" fill="none"/>',w,h,S)
    ang=np.linspace(0,6.283,60);bp="M"+"L".join(f"{f1(w/2+(37+4*math.sin(a*5+i)+3*math.sin(a*3))*math.cos(a))} {f1(h*.50+(37+4*math.sin(a*5+i)+3*math.sin(a*3))*math.sin(a))}" for a in ang)+"Z";wx=fill(f'<path d="{bp}"/>',w,h,S);wi=fill(f'<circle cx="{w/2}" cy="{h*.5}" r="26"/>',w,h,S);wg=raster(f'<path transform="translate({w/2} {h*.5})" d="{ic}" fill="none" stroke="#fff" stroke-width="3.6" stroke-linejoin="round" stroke-linecap="round"/>',w,h,S)
    Hh=bevel(m,3*S)+bevel(fl,4*S)*.9-bevel(sg,2*S)*.8+.07*fb(m.shape,2.2,i+3)+.45*fb(m.shape,26,i+5);Hh=np.where(wx>.5,9+bevel(wx,9*S,True)-bevel(wi,4*S)*.8+bevel(wg,2.4*S,True)*1.4,Hh)
    col=np.array([.082,.070,.068])*(1+.18*fb(m.shape,8,i+9))[...,None];col=np.where((wx>.5)[...,None],np.array([.34,.018,.014]),col);sdw=gaussian_filter(np.roll(fl,int(5*S),0),5*S)*(1-fl)*(m>.5)+gaussian_filter(np.roll(wx,int(5*S),0),5*S)*(1-wx)*(m>.5)
    c=lit(Hh,col,[((-.5,-.8,.55),(2.0,1.95,1.9),False),((.8,.4,.35),(1.6,.35,.14),False)],amb=.12,gloss=20,spec=.75)*(1-.6*np.clip(sdw,0,1))[...,None];a=np.clip(np.maximum(m,gaussian_filter(np.roll(m,int(7*S),0),8*S)*.9),0,1)
    b=f'<ellipse cx="300" cy="130" rx="290" ry="135" fill="url(#gr)" opacity=".45" style="animation:pulse 4s ease-in-out {-i*2}s infinite"/>'+image(toimg(np.where(m[...,None]>.02,tone(c*.36-.002),0),a),60,14,w,h,86)+f'<circle cx="300" cy="120" r="80" fill="url(#gr)" style="animation:pulse 2.4s ease-in-out {-i}s infinite"/>'
    b+=text(t,302,276,54,"#000",MC,"middle",extra='opacity=".8"')+text(t,300,273,54,"url(#ct)",MC,"middle")+ash(8,90,120,510,240,100+i,dy=(-120,-40));svg(fn,W,H,b,"","",t)
