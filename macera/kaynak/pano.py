from lib import *
from glsl import render
from PIL import ImageDraw
from scipy.ndimage import gaussian_filter
FIRE='''#version 300 es
precision highp float; uniform vec2 R; uniform float T; out vec4 O;
float h(vec3 p){p=fract(p*vec3(.1031,.11369,.13787));p+=dot(p,p.yzx+19.19);return fract((p.x+p.y)*p.z);}
float n(vec3 p){vec3 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(mix(h(i),h(i+vec3(1,0,0)),f.x),mix(h(i+vec3(0,1,0)),h(i+vec3(1,1,0)),f.x),f.y),mix(mix(h(i+vec3(0,0,1)),h(i+vec3(1,0,1)),f.x),mix(h(i+vec3(0,1,1)),h(i+vec3(1,1,1)),f.x),f.y),f.z);}
float fb(vec3 p){float a=.5,s=0.;for(int i=0;i<5;i++){s+=a*n(p);p=p*2.05+3.;a*=.5;}return s;}
float fl(vec2 u,float t){float w=fb(vec3(u.x*2.4,u.y*1.7-t*4.,t*.8))-.47;float x=u.x+w*.62*smoothstep(0.,.9,u.y);float tip=1.-u.y;float wd=.60*pow(max(tip,0.),.85)*(1.-exp(-u.y*9.))+.05;float d=smoothstep(wd,wd*.15,abs(x));d*=smoothstep(1.02,.55,u.y+ (fb(vec3(u.x*3.,u.y*2.6-t*5.,t))-.45)*.75);return d*smoothstep(0.,.05,u.y);}
void main(){vec2 u=vec2((gl_FragCoord.x/R.x-.5)*1.12,gl_FragCoord.y/R.y);float P=1.6;float a=fl(u,T),b=fl(u,T-P);float d=mix(a,b,T/P);d=clamp(d*1.25,0.,1.);
vec3 c=mix(vec3(.75,.10,.02),vec3(1.,.42,.06),smoothstep(.1,.5,d));c=mix(c,vec3(1.,.80,.32),smoothstep(.4,.8,d));c=mix(c,vec3(1.,.97,.80),smoothstep(.78,1.,d*(1.15-u.y*.5)));O=vec4(c,smoothstep(.02,.45,d));}'''
import os
if not os.path.exists("img/f0.png"):
    n=24
    for i,a in enumerate(render(FIRE,170,230,[1.6*k/n for k in range(n)],230)): Image.fromarray(a,"RGBA").save(f"img/f{i}.png")
FR=[Image.open(f"img/f{i}.png") for i in range(24)]
# ================= GÖREV PANOSU =================
W,H=1200,800;S=1.25;hh,ww=int(H*S),int(W*S);g=np.random.default_rng(12);yy,xx=np.mgrid[0:hh,0:ww]/S;R=random.Random(12);BGc=np.array([13,17,23])/255
X0,X1,Y0,Y1=60,1140,140,770
def nz(sx,sy,sd): a=gaussian_filter(np.random.default_rng(sd).random((hh,ww)),(sy,sx));return (a-a.mean())/a.std()
pl=105;ix=((yy-Y0)//pl).astype(int);tone=np.array([R.uniform(.78,1.15) for _ in range(20)])[ix.clip(0,19)]
warp=nz(90,14,1)*9;ringp=np.sin((yy+warp+ix*37)*.62+nz(140,5,2)*1.6)*.5+.5
wood=(.55+.28*ringp+.10*nz(40,.7,3)+.08*nz(6,.6,4))*tone
for kx,ky in((210,215),(905,330),(520,560),(1040,690),(130,610)):
    d=np.hypot((xx-kx)/2.1,yy-ky);wood*=1-.6*np.exp(-(d/7)**2);wood*=1+.12*np.sin(d*1.1)*np.exp(-(d/26)**2)
f=((yy-Y0)%pl);wood*=1-.85*np.exp(-(np.minimum(f,pl-f)/2.6)**2);wood*=1+.25*np.exp(-((f-6)/3)**2)
im=wood[...,None]*np.array([.36,.215,.125])
lamp=lambda x,y,r:np.exp(-(((xx-x)**2+(yy-y)**2)/r**2)*.9)
light=.20+1.0*lamp(150,250,330)+1.0*lamp(1050,250,330)+.42*lamp(600,300,420);im*=light[...,None]*np.array([1.15,.98,.80])
ins=(xx>X0)&(xx<X1)&(yy>Y0)&(yy<Y1);im=np.where(ins[...,None],im,BGc)
pic=Image.fromarray((im.clip(0,1)*255).astype("uint8"));b="";css="";defs=""
# kağıt dokusu
def paper(w,h,sd):
    q=random.Random(sd);k=2;m=Image.new("L",(w*k,h*k));P=[]
    def edge(a,bb,n): 
        for i in range(n): t=i/n;P.append(((a[0]+(bb[0]-a[0])*t+q.uniform(-3.4,3.4)+4*math.sin(t*9+sd))*k,(a[1]+(bb[1]-a[1])*t+q.uniform(-3.4,3.4)+4*math.sin(t*7+sd))*k))
    edge((10,10),(w-10,10),42);edge((w-10,10),(w-10,h-10),52);edge((w-10,h-10),(10,h-10),42);edge((10,h-10),(10,10),52);ImageDraw.Draw(m).polygon(P,fill=255)
    M=np.asarray(m.resize((w,h),Image.LANCZOS)).astype(float)/255;r=np.random.default_rng(sd);n1=gaussian_filter(r.random((h,w)),16);n1=(n1-n1.mean())/n1.std();n2_=gaussian_filter(r.random((h,w)),1.2);n2_=(n2_-n2_.mean())/n2_.std()
    ed=np.clip(gaussian_filter(M,20)*2-1,0,1);v=(.86+.06*n1+.022*n2_)*(.50+.50*ed**.7);y=np.linspace(1.08,.88,h)[:,None];c=np.array([.93,.80,.56])*(v*y)[...,None];c[...,2]*=.80+.20*ed
    return Image.fromarray((np.dstack([c,M]).clip(0,1)*255).astype("uint8"),"RGBA")
b+=image(pic,0,0,W,H,82)
# demir çerçeve
b+=f'<rect x="{X0}" y="{Y0}" width="{X1-X0}" height="{Y1-Y0}" fill="none" stroke="#1a1410" stroke-width="26"/><rect x="{X0}" y="{Y0}" width="{X1-X0}" height="{Y1-Y0}" fill="none" stroke="#5b3d25" stroke-width="18"/><rect x="{X0+9}" y="{Y0+9}" width="{X1-X0-18}" height="{Y1-Y0-18}" fill="none" stroke="#0a0705" stroke-width="3" opacity=".7"/><rect x="{X0-9}" y="{Y0-9}" width="{X1-X0+18}" height="{Y1-Y0+18}" fill="none" stroke="#9a6d42" stroke-width="1.6" opacity=".8"/>'
for x,y,sx,sy in((X0,Y0,1,1),(X1,Y0,-1,1),(X0,Y1,1,-1),(X1,Y1,-1,-1)): b+=f'<g transform="translate({x} {y})scale({sx} {sy})"><path d="M-17 -17H84L70 2L84 17H17V84L2 70L-17 84Z" fill="#2a3138" stroke="#7d8d98" stroke-width="1.6"/><circle r="6" fill="#aebcc5"/><circle cx="54" r="4.500" fill="#8b9aa4"/><circle cy="54" r="4.500" fill="#8b9aa4"/></g>'
b+=heading("Görev panosu",600,88)
IL=["""<path d="M-52 40L36 -44L46 -48L42 -38L-46 46Z" fill="#c9b48a"/><path d="M-50 40L38 -46L48 -50L44 -40L-44 46M-34 18L-22 30M-40 12L-16 36M-54 46L-46 54" /><path d="M52 44L-26 -34M46 50L-32 -28"/><path d="M-30 -32C-46 -34 -52 -52 -38 -58C-22 -62 -18 -44 -30 -32M-36 -46A5 5 0 1 0 -26 -46A5 5 0 1 0 -36 -46" fill="#c9b48a"/><path d="M0 -74V-60M-14 -70L-9 -58M14 -70L9 -58M0 74V60M-66 0H-54M66 0H54M-74 -22L-64 -18M74 -22L64 -18"/>""",
"""<path d="M-46 62H46V46H-46ZM-34 46H34V28H-34ZM-24 28H24V10H-24ZM-15 10H15V-8H-15ZM-8 -8H8V-24H-8Z" fill="#c9b48a"/><path d="M-46 62H46V46H-46ZM-34 46H34V28H-34ZM-24 28H24V10H-24ZM-15 10H15V-8H-15ZM-8 -8H8V-24H-8ZM-30 46V62M0 46V62M30 46V62M-12 28V46M14 28V46M0 10V28M0 -24V-58L20 -50L0 -42M-60 -20Q-52 -30 -42 -22Q-36 -34 -26 -26M40 -8Q46 -18 56 -12Q64 -22 72 -14"/><path d="M44 18a5 5 0 1 0 10 0a5 5 0 1 0 -10 0M49 23V37M49 28L40 22M49 28L58 20M49 37L43 46M49 37L56 45"/>""",
"""<path d="M-74 56L-30 -22L-12 8L14 -50L72 56Z" fill="#c9b48a"/><path d="M-74 56L-30 -22L-12 8L14 -50L72 56ZM-42 -2L-32 6L-26 -4L-18 -2M0 -20L10 -10L18 -22L28 -24M14 -50V-80L38 -71L14 -62"/><path d="M-18 56C-6 44 24 46 18 34C12 24 -8 26 -2 14C4 6 14 6 12 -6" stroke-dasharray="5 6"/><path d="M-56 -58L-52 -48L-42 -46L-50 -39L-48 -28L-56 -34L-64 -28L-62 -39L-70 -46L-60 -48Z" fill="#8a2f2a" stroke="#5b1c18"/>"""]
Q=[("Idle RPG","Telefon ve PC için kendi oyunum.","#9c2f2f",-2.2),("Roblox parkuru","ASMR sesli, tırmandıkça açılan bir kule.","#2d6a78",1.2),("Ustalık","Oyun geliştirme ve yapay zekâda ustalaşmak.","#7a5a1f",-.9)]
css+='@keyframes sal{0%,to{transform:rotate(-.9deg)}50%{transform:rotate(1.1deg)}}'
defs+='<filter id="sh" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="7"/></filter>'
for i,(t,d,sc,ro) in enumerate(Q):
    w,h=318,480;cx=257+i*343;y=214+(i%2)*22;pa=paper(w,h,30+i)
    sh=Image.new("RGBA",(w+60,h+60));sa=np.zeros((h+60,w+60));sa[30:h+30,30:w+30]=np.asarray(pa)[...,3]/255.;sa=gaussian_filter(sa,10);sh=Image.fromarray((np.dstack([np.zeros((h+60,w+60,3)),sa*.72])*255).astype("uint8"),"RGBA")
    o=image(sh,-w/2-24,-4,w+60,h+60,60)+image(pa,-w/2,0,w,h,84)
    o+=f'<g transform="translate(0 132)scale(1.12)" fill="none" stroke="#3b2413" stroke-width="2.7" stroke-linecap="round" stroke-linejoin="round" opacity=".92">{IL[i]}</g>'
    z=47
    while GO.w(t,z)>264: z-=1
    o+=text(t,0,268,z,"#4a1d14",GO,"middle")+f'<path d="M-86 288H-12M12 288H86M0 281L7 288L0 295L-7 288Z" stroke="#7a5230" stroke-width="1.8" fill="#7a5230"/>'
    for j,l in enumerate(balance(d,32,262)): o+=text(l,0,328+j*38,32,"#3b2413",GRB,"middle")
    bl="M"+"L".join(f"{f1((31+4*math.sin(a*5+i)+3*math.sin(a*3))*math.cos(a))} {f1((31+4*math.sin(a*5+i)+3*math.sin(a*3))*math.sin(a))}" for a in np.linspace(0,6.283,40))+"Z"
    o+=f'<g transform="translate({[92,-92,92][i]} 446)"><path d="{bl}" transform="translate(2 5)" fill="#000" opacity=".4"/><path d="{bl}" fill="{sc}"/><circle r="23" fill="none" stroke="#000" stroke-opacity=".35" stroke-width="3"/><circle r="22" fill="none" stroke="#fff" stroke-opacity=".28" stroke-width="1.4"/><path transform="translate(-7 -15)scale(1.9)" d="{rune(random.Random(50+i))}" fill="none" stroke="#1a0b08" stroke-opacity=".65" stroke-width="1.7"/><path d="M-20 -16Q-8 -28 8 -26" stroke="#fff" stroke-opacity=".45" stroke-width="3" fill="none" stroke-linecap="round"/></g>'
    o+=f'<ellipse cx="3" cy="24" rx="11" ry="10" fill="#000" opacity=".4"/><circle cy="18" r="11" fill="#b07c3a"/><circle cx="-3" cy="14" r="4" fill="#ffe9b8"/>'
    b+=f'<g transform="translate({cx} {y})rotate({ro})"><g style="transform-origin:0 18px;animation:sal {6+i}s ease-in-out {-i*2}s infinite">{o}</g></g>'
# fenerler
for x in(92,1108):
    b+=f'<g transform="translate({x} 236)"><path d="M0 -92V-52" stroke="#3a444c" stroke-width="5"/><circle r="230" fill="url(#gg)" opacity=".6" style="animation:pulse {2.3 if x<600 else 2.9}s ease-in-out infinite"/><path d="M-24 -34L0 -58L24 -34ZM-20 38H20L26 48H-26Z" fill="#2a3138" stroke="#90a0aa" stroke-width="1.6"/><rect x="-18" y="-34" width="36" height="72" fill="#ffca6a" opacity=".28"/>@F@<path d="M-18 -34V38M18 -34V38M0 -34V-24M-18 2H-14M18 2H14" stroke="#4a565f" stroke-width="4" fill="none"/><circle cy="-62" r="6" fill="none" stroke="#90a0aa" stroke-width="3"/></g>'
fcss,fb=frames([q.resize((40,54)) for q in FR],-15,-14,30,50,1.6,60);css+=fcss;b=b.replace("@F@",fb)
b+=motes(20,100,300,1100,760,44,cols=("gg",),r=(3,8))
svg("11-gorevler",W,H,b,css,defs,"Görev panosu")
# ================= KAMP =================
W,H=1200,600;b="";css="";R=random.Random(31);FX,FY=640,452
src=open("hero.py").read();seg=src[src.index("# ---- üçlü ----"):src.index("b+=at(478")];ns={**globals(),"defs":"","cl":lambda x:0};exec(seg,ns);defs=ns["defs"]
defs+=f'<radialGradient id="kf" gradientUnits="userSpaceOnUse" cx="{FX}" cy="{FY-30}" r="620"><stop offset="0" stop-color="#c8743a"/><stop offset=".16" stop-color="#6d4430"/><stop offset=".42" stop-color="#1d2a2e"/><stop offset="1" stop-color="#0c1319"/></radialGradient><radialGradient id="kf2" gradientUnits="userSpaceOnUse" cx="{FX}" cy="{FY-20}" r="520"><stop offset="0" stop-color="#8a5230"/><stop offset=".22" stop-color="#3d2f28"/><stop offset=".6" stop-color="#121d22"/><stop offset="1" stop-color="{BG}"/></radialGradient><linearGradient id="gk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{BG}"/><stop offset=".35" stop-color="#0f2530"/><stop offset=".75" stop-color="#173239"/><stop offset="1" stop-color="{BG}"/></linearGradient><linearGradient id="ld"><stop offset="0" stop-color="{BG}"/><stop offset=".14" stop-color="{BG}" stop-opacity="0"/><stop offset=".86" stop-color="{BG}" stop-opacity="0"/><stop offset="1" stop-color="{BG}"/></linearGradient>'
b+=f'<rect width="{W}" height="480" fill="url(#gk)"/>'
for _ in range(120): b+=f'<circle cx="{R.randint(0,1200)}" cy="{R.randint(40,300)}" r="{R.uniform(.6,1.9):.1f}" fill="#dff4f4" opacity="{R.uniform(.2,.9):.2f}"'+(f' style="animation:pulse {R.uniform(2,5):.1f}s infinite"' if R.random()<.3 else "")+"/>"
b+=f'<circle cx="250" cy="150" r="150" fill="url(#gt)" opacity=".35"/><circle cx="250" cy="150" r="44" fill="#eef6ec"/><g fill="#c9d8d2" opacity=".7"><circle cx="236" cy="138" r="9"/><circle cx="264" cy="160" r="12"/><circle cx="256" cy="130" r="5"/></g>'
i0=src.index("def pine(");i1=src.index('d1="";d2=""');exec(src[i0:i1])
def row(n,y,h0,h1,gap,sd):
    q=random.Random(sd);return "".join(pine(x,y+q.uniform(-6,8),q.uniform(h0,h1)*(.72+.5*min(1,abs(x-FX)/520)),q) for x in [(-20+i*1240/n)+q.uniform(-14,14) for i in range(n+1)] if abs(x-FX)>gap)
b+=f'<path d="{row(34,400,150,230,0,1)}" fill="#12262d"/><path d="{row(24,430,210,310,110,2)}" fill="url(#kf2)"/>'
gy=lambda x:436+18*((x-600)/600)**2+3*math.sin(x*.02)
b+="<path d=\"M0 610V"+f1(gy(0))+"".join(f"L{x} {f1(gy(x))}" for x in range(0,1201,20))+'V610Z" fill="url(#kf)"/>'
q=random.Random(3);bl=lambda n,y0,y1,h:"".join((lambda x,y,z,l:f"M{f1(x-1.3)} {f1(y)}Q{f1(x+l*.2)} {f1(y-z*.6)} {f1(x+l)} {f1(y-z)}Q{f1(x+l*.3+1)} {f1(y-z*.5)} {f1(x+1.5)} {f1(y)}Z")(q.uniform(0,1200),q.uniform(y0,y1),q.uniform(.5,1)*h,q.uniform(-6,6)) for _ in range(n))
b+=f'<path d="{bl(260,446,500,13)}" fill="url(#kf2)"/>'
# çadır
b+=f'<g transform="translate(985 462)"><path d="M-120 0L-14 -146L96 0Z" fill="#33251f"/><path d="M-120 0L-14 -146L-46 0Z" fill="#8a5a3a"/><path d="M-46 0L-14 -146L6 0Z" fill="#140d0c"/><path d="M6 0L-14 -146L96 0Z" fill="#4a3428"/><path d="M-120 0L-14 -146L96 0M-14 -146L-22 -164M-14 -146L-4 -166M-120 0L-146 10M96 0L124 10" stroke="#c98a55" stroke-width="2.4" fill="none" opacity=".75"/><path d="M-90 -40L-37 -40M-66 -74L-30 -74M22 -40L66 -40M6 -74L40 -74" stroke="#000" opacity=".25" stroke-width="3"/></g>'
# ateş
b+=f'<g transform="translate({FX} {FY})"><circle cy="-30" r="330" fill="url(#gg)" opacity=".75" style="animation:pulse 1.9s ease-in-out infinite"/>'+"".join(f'<ellipse cx="{f1(66*math.cos(a))}" cy="{f1(12+17*math.sin(a))}" rx="{12+i%3*2}" ry="9" fill="{("#6d5a50","#57463f","#806a5c")[i%3]}" stroke="#ffb870" stroke-opacity=".5" stroke-width="1.2"/>' for i,a in enumerate(np.linspace(0,6.28,13)[:-1]))+'<path d="M-44 12L34 -8L38 2L-38 22ZM44 12L-34 -8L-38 2L38 22Z" fill="#3a2016" stroke="#ff9a4a" stroke-opacity=".6" stroke-width="1.4"/></g>'
fcss,fb=frames(FR,FX-80,FY-152,160,172,1.6,72);css+=fcss;b+=fb
q=random.Random(8)
css+='@keyframes kv{0%{transform:translate(0,0);opacity:0}8%{opacity:1}to{transform:translate(var(--dx),var(--dy));opacity:0}}'
for _ in range(34): d=q.uniform(2.2,5);b+=f'<circle cx="{f1(FX+q.uniform(-28,28))}" cy="{FY-50}" r="{q.uniform(1.3,3):.1f}" fill="{q.choice(("#ffd27a","#ff9a4a","#fff0c0"))}" style="--dx:{f1(q.uniform(-110,130))}px;--dy:{f1(q.uniform(-380,-140))}px;animation:kv {d:.1f}s ease-out {-q.uniform(0,d):.1f}s infinite"/>'
# oturanlar (sırtları bize dönük) ve kütükler
rimf='<linearGradient id="rimg" x1="1" y1="0" x2="0" y2=".7">';defs=re.sub(r'<linearGradient id="rimg"[^>]*>',rimf,defs) if (re:=__import__("re")) else defs
def sit(x,y,s,body,log=True): return f'<g transform="translate({x} {y})scale({s})"><ellipse cx="0" cy="6" rx="64" ry="9" fill="#000" opacity=".45"/>'+f'<g clip-path="url(#ot)"><g transform="translate(0 40)">{body}</g></g><path d="M-74 12C-82 -2 -78 -14 -66 -16H66C78 -14 82 0 72 14Z" fill="#2a1a14"/><ellipse cx="-71" cy="-2" rx="8" ry="14" fill="#a8754a" stroke="#4a2c1a" stroke-width="2"/><ellipse cx="-71" cy="-2" rx="4" ry="8" fill="none" stroke="#4a2c1a" stroke-width="1.4"/><path d="M-66 -16H66C74 -15 77 -8 76 -4C40 -9 -40 -9 -77 -3C-78 -10 -74 -15 -66 -16Z" fill="#7a4c30"/><path d="M-60 -2H20M-30 4H50" stroke="#160d0a" stroke-width="2" opacity=".7"/></g>'
defs+='<clipPath id="ot"><rect x="-120" y="-260" width="260" height="262"/></clipPath>'
b+=sit(318,520,1.02,ns["mage"])+sit(478,534,1.0,ns["elf"])+sit(836,528,1.04,ns["war"])
b+=f'<path d="{bl(420,520,592,20)}" fill="#0c151a"/><rect width="{W}" height="{H}" fill="url(#ld)"/>'
defs+=f'<linearGradient id="alt" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{BG}" stop-opacity="0"/><stop offset="1" stop-color="{BG}"/></linearGradient>';b+=f'<rect y="500" width="{W}" height="101" fill="url(#alt)"/>'
b+=motes(18,60,300,1140,560,91)
s="Yolculuk sürüyor. Yazmak istersen:";b+=text(s,600,92,60,"url(#gold)",GO,"middle")
svg("12-kamp",W,H,b,css,defs,"Kamp ateşi")
# ================= MEKTUPLAR =================
for i,(fn,t,c) in enumerate((("13-linkedin","LinkedIn","#2d6a78"),("14-eposta","E-posta","#9c2f2f"))):
    W,H=600,270;pa=paper(460,200,70+i);bl_="M"+"L".join(f"{f1((36+4*math.sin(a*5+i)+3*math.sin(a*3))*math.cos(a))} {f1((36+4*math.sin(a*5+i)+3*math.sin(a*3))*math.sin(a))}" for a in np.linspace(0,6.283,40))+"Z"
    b=f'<ellipse cx="300" cy="130" rx="290" ry="125" fill="url(#gg)" opacity=".35" style="animation:pulse 4s ease-in-out {-i*2}s infinite"/><ellipse cx="300" cy="244" rx="190" ry="11" fill="#000" opacity=".5"/><g style="animation:bob 4.6s ease-in-out {-i*1.7}s infinite">'+image(pa,70,24,460,200,86)
    b+=f'<path d="M84 38L300 128L516 38M84 210L232 104M516 210L368 104" fill="none" stroke="#7a5230" stroke-width="2.6" opacity=".7"/><path d="M84 38L300 128L516 38Z" fill="#6b4316" opacity=".13"/>'
    b+=text(t,300,192,56,"#4a1d14",GO,"middle")
    b+=f'<g transform="translate(300 104)"><path d="{bl_}" transform="translate(2 5)" fill="#000" opacity=".4"/><path d="{bl_}" fill="{c}"/><circle r="27" fill="none" stroke="#000" stroke-opacity=".35" stroke-width="3"/><path d="{"M-14 -9H14V11H-14ZM-14 -9L0 3L14 -9" if i else "M-15 12L-2 -1M-10 7C-12 -5 -1 -15 15 -15C15 -3 6 8 -8 6M-2 -1L9 -9"}" fill="none" stroke="#fff3d8" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/><path d="M-22 -19Q-8 -32 10 -29" stroke="#fff" stroke-opacity=".5" stroke-width="3" fill="none" stroke-linecap="round"/></g></g>'
    b+=motes(9,90,120,510,240,100+i,dy=(-120,-40),r=(4,9));svg(fn,W,H,b,"","",t)
