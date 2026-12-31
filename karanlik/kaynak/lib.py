import math, base64, io, os, random, re
import numpy as np, uharfbuzz as hb, pathops
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from PIL import Image
from scipy.ndimage import gaussian_filter, distance_transform_edt, zoom as nzoom
HERE=os.path.dirname(os.path.abspath(__file__)); BG="#0d1117"; BGc=np.array([13,17,23])/255
BONE,ASH,BLOOD,EMB,DIM="#e2d8c6","#a59d92","#c4201c","#ff6a3a","#6f6a66"
f1=lambda v:("%.1f"%v).rstrip("0").rstrip(".")
class Face:
    def __init__(s,n,w):
        s.t=[];s.h=[];s.g=[];s.c=[]
        for k in("latin","latin-ext"):
            p=f"{HERE}/fonts/{n}-{k}-{w}.ttf";t=TTFont(p);s.t.append(t);s.g.append(t.getGlyphSet());s.c.append(t.getBestCmap());s.h.append(hb.Font(hb.Face(hb.Blob.from_file_path(p))))
        s.u=s.t[0]["head"].unitsPerEm
    def runs(s,txt):
        r=[]
        for ch in txt:
            i=0 if ord(ch) in s.c[0] else 1
            if ord(ch) not in s.c[i]: raise ValueError(ch)
            if r and r[-1][0]==i: r[-1][1]+=ch
            else: r.append([i,ch])
        return r
    def layout(s,txt,size,ls=0):
        x=0;out=[];k=size/s.u
        for i,t in s.runs(txt):
            b=hb.Buffer();b.add_str(t);b.guess_segment_properties();hb.shape(s.h[i],b,{"kern":True,"liga":False})
            for inf,pos in zip(b.glyph_infos,b.glyph_positions): out.append((i,s.t[i].getGlyphName(inf.codepoint),x+pos.x_offset*k));x+=pos.x_advance*k+ls
        return out,x-ls
    def w(s,t,z,ls=0): return s.layout(t,z,ls)[1]
    def path(s,txt,x,y,size,anchor="start",ls=0):
        L,w=s.layout(txt,size,ls);k=size/s.u;x-={"start":0,"middle":w/2,"end":w}[anchor];d=[]
        for i,g,gx in L:
            q=pathops.Path();s.g[i][g].draw(q.getPen(glyphSet=s.g[i]));q.simplify(fix_winding=True);p=SVGPathPen(None,ntos=f1);q.draw(TransformPen(p,(k,0,0,-k,x+gx,y)));d.append(p.getCommands())
        return "".join(d)
MC=Face("manufacturing-consent","400");TX=Face("texturina","500");TB=Face("texturina","700")
def text(t,x,y,z,fill=BONE,face=None,anchor="start",ls=0,extra=""): return f'<path fill="{fill}" d="{(face or TX).path(t,x,y,z,anchor,ls)}" {extra}/>'
def otext(t,x,y,z,fill=BONE,face=None,anchor="start",sw=6): return text(t,x,y,z,"#050506",face,anchor,extra=f'stroke="#050506" stroke-width="{sw}" stroke-linejoin="round" opacity=".8"')+text(t,x,y,z,fill,face,anchor)
def wrap(t,z,w,face=None):
    L=[""]
    for q in t.split():
        k=(L[-1]+" "+q).strip()
        if (face or TX).w(k,z)<=w: L[-1]=k
        else: L.append(q)
    return L
def balance(t,z,w,face=None):
    n=len(wrap(t,z,w,face));a=w
    while a>60 and len(wrap(t,z,a-6,face))==n: a-=6
    return wrap(t,z,a,face)
def uri(im,q=82):
    b=io.BytesIO();im.save(b,"webp",quality=q,method=6);return "data:image/webp;base64,"+base64.b64encode(b.getvalue()).decode()
def image(im,x,y,w,h,q=82,extra=""): return f'<image x="{f1(x)}" y="{f1(y)}" width="{f1(w)}" height="{f1(h)}" preserveAspectRatio="none" href="{uri(im,q)}" {extra}/>'
_fc=[0]
def frames(ims,x,y,w,h,dur,q=70,off=0):
    n=len(ims);_fc[0]+=1;c=f"r{_fc[0]}"
    css=f'@keyframes {c}{{0%{{opacity:1}}{100/n:.4f}%,to{{opacity:0}}}}.{c}{{opacity:0;animation:{c} {dur}s step-end infinite}}'
    return css,"".join(f'<image class="{c}" style="animation-delay:{-dur+dur*k/n-off:.3f}s" x="{f1(x)}" y="{f1(y)}" width="{f1(w)}" height="{f1(h)}" preserveAspectRatio="none" href="{uri(i,q)}"/>' for k,i in enumerate(ims))
DEFS='''<radialGradient id="gr"><stop offset="0" stop-color="#ff4a26" stop-opacity=".75"/><stop offset=".3" stop-color="#b5140f" stop-opacity=".30"/><stop offset="1" stop-color="#7a0a08" stop-opacity="0"/></radialGradient><radialGradient id="ge"><stop offset="0" stop-color="#fff0c8"/><stop offset=".18" stop-color="#ffab55" stop-opacity=".85"/><stop offset=".45" stop-color="#e2501c" stop-opacity=".25"/><stop offset="1" stop-color="#c2300c" stop-opacity="0"/></radialGradient>
<linearGradient id="ct" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f3ebdc"/><stop offset=".5" stop-color="#b9b0a4"/><stop offset=".56" stop-color="#7d766f"/><stop offset="1" stop-color="#cfc5b6"/></linearGradient>'''
CSS='''@keyframes pulse{0%,to{opacity:.35}50%{opacity:1}}@keyframes sway{0%,to{transform:rotate(-1.6deg)}50%{transform:rotate(1.6deg)}}
@keyframes ash{0%{transform:translate(0,0);opacity:0}12%{opacity:.9}80%{opacity:.6}to{transform:translate(var(--dx),var(--dy));opacity:0}}'''
def svg(name,w,h,body,css="",defs="",title=""):
    s=(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img"><title>{title}</title><defs>{DEFS}{defs}</defs><style>{CSS}{css}@media(prefers-reduced-motion:reduce){{*{{animation-play-state:paused!important}}}}</style><rect width="{w}" height="{h}" fill="{BG}"/>{body}</svg>')
    open(f"{HERE}/out/{name}.svg","w").write(s);print(f"{name:16}{len(s)//1024} KB")
def ash(n,x0,y0,x1,y1,seed,dy=(-220,-80),cols=("#ff7a3c","#e2431c","#ffb36b","#8d8580"),r=(1,2.8),dur=(4,10)):
    q=random.Random(seed);o=""
    for _ in range(n):
        d=q.uniform(*dur);o+=f'<circle cx="{f1(q.uniform(x0,x1))}" cy="{f1(q.uniform(y0,y1))}" r="{q.uniform(*r):.1f}" fill="{q.choice(cols)}" style="--dx:{f1(q.uniform(-70,110))}px;--dy:{f1(q.uniform(*dy))}px;animation:ash {d:.1f}s linear {-q.uniform(0,d):.1f}s infinite"/>'
    return o
# ---------- Chrome ile SVG -> dizi ----------
_pw=[None]
def raster(body,w,h,scale=1,bg="#000"):
    from playwright.sync_api import sync_playwright
    if _pw[0] is None: p=sync_playwright().start();_pw[0]=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    pg=_pw[0].new_page(viewport={'width':int(w),'height':int(h)},device_scale_factor=scale);pg.set_content(f'<body style="margin:0;background:{bg}"><svg xmlns="http://www.w3.org/2000/svg" style="display:block" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{body}</svg>')
    a=np.asarray(Image.open(io.BytesIO(pg.screenshot())).convert("L")).astype(float)/255;pg.close();return a[:int(h*scale+1e-6),:int(w*scale+1e-6)]
# ---------- metal / taş ışıklandırma ----------
def nz(shape,sx,sy,seed):
    a=gaussian_filter(np.random.default_rng(seed).random(shape),(sy,sx),mode="wrap");return (a-a.mean())/a.std()
def fb(shape,s,seed): return (nz(shape,s,s,seed)+.55*nz(shape,s/2.2,s/2.2,seed+1)+.3*nz(shape,s/5,s/5,seed+2))/1.4
def bevel(m,b,round_=False):
    d=distance_transform_edt(m>.5);d=d-.5+(m-.5)*0;t=np.clip(d/b,0,1);return b*(np.sqrt(1-(1-t)**2) if round_ else t)
def scratches(shape,n,seed):
    from PIL import ImageDraw
    r=random.Random(seed);im=Image.new("L",(shape[1],shape[0]));d=ImageDraw.Draw(im)
    for _ in range(n):
        x,y=r.uniform(0,shape[1]),r.uniform(0,shape[0]);a=r.gauss(.5,.5);l=r.uniform(.03,.22)*max(shape);d.line([(x,y),(x+l*math.cos(a),y+l*math.sin(a))],fill=r.randint(60,255),width=1)
    return np.asarray(im)/255.
def lit(h,col,lights,amb=.10,gloss=30,spec=.8,ao=6,k=1.0):
    """h: piksel cinsinden yükseklik, lights: [(yön(3) ya da konum(x,y,z), renk, konumsal?)]"""
    gy,gx=np.gradient(gaussian_filter(h,.6));n=np.dstack([-gx*k,-gy*k,np.ones_like(h)]);n/=np.linalg.norm(n,axis=2,keepdims=True)
    A=np.clip(1-(gaussian_filter(h,ao)-h)*.11,.25,1.12);c=col*amb*A[...,None];H,W=h.shape;yy,xx=np.mgrid[0:H,0:W]
    for L,lc,pos in lights:
        if pos: l=np.dstack([L[0]-xx,L[1]-yy,np.full_like(h,L[2])]);dist=np.linalg.norm(l,axis=2);l/=dist[...,None];at=1/(1+(dist/L[3])**2)
        else: l=np.array(L,float);l=np.broadcast_to(l/np.linalg.norm(l),n.shape);at=1
        df=np.clip((n*l).sum(2),0,1);hv=l+np.array([0,0,1]);hv=hv/np.linalg.norm(hv,axis=2,keepdims=True);sp=np.clip((n*hv).sum(2),0,1)**gloss
        c=c+(col*df[...,None]+spec*sp[...,None]*(col*.6+.22))*np.array(lc)*(at*A if np.ndim(at) else A)[...,None]
    return c
def tone(c): c=np.clip(c,0,None);return np.clip((c*(2.51*c+.03))/(c*(2.43*c+.59)+.14),0,1)**(1/2.2)
def toimg(c,a=None):
    c=(np.clip(c,0,1)*255).astype("uint8")
    return Image.fromarray(c) if a is None else Image.fromarray(np.dstack([c,(np.clip(a,0,1)*255).astype("uint8")]),"RGBA")
def iron(shape,seed,rust=.5):
    f=fb(shape,shape[1]/22,seed);g=fb(shape,5,seed+9);r=np.clip((f*.6+g*.35+rust-.9)*1.3,0,1)[...,None]
    return np.array([.23,.235,.25])*(1+.16*g[...,None])*(1-r)+np.array([.22,.095,.05])*(1+.25*g[...,None])*r
def edgefade(w,h,mx,my):
    yy,xx=np.mgrid[0:h,0:w];s=lambda t:np.clip(t,0,1)**2*(3-2*np.clip(t,0,1));return (s(xx/mx)*s((w-1-xx)/mx)*s(yy/my)*s((h-1-yy)/my))[...,None]
def title_metal(t,size,face=MC,S=1.6,b=9,seed=3,red=True):
    """tek kare dövme çelik yazı; döner: görüntü, w, h, taban"""
    w=int(face.w(t,size)+70);h=int(size*1.42);base=int(size*1.02);m=raster(f'<path fill="#fff" d="{face.path(t,35,base,size)}"/>',w,h,S);H=bevel(m,b*S*.62)*1.15;sc=scratches(m.shape,170,seed);H=H-.55*sc-.25*fb(m.shape,3,seed)*(m>.5)
    return m,H,w,h,base
def heading(t,cx,y,size=78,seed=3):
    m,H,w,h,base=title_metal(t,size,seed=seed,b=7);col=iron(m.shape,seed,.44)*1.15
    c=lit(H,col,[((-.55,-.75,.62),(2.3,2.2,2.1),False),((.7,.75,.30),(1.1,.09,.05),False)],amb=.08,gloss=24,spec=1.5)
    glow=gaussian_filter(m,9)*.0;a=np.maximum(m,gaussian_filter(m,3.2)*1.2*(1-m));c=np.where(m[...,None]>.02,tone(c*.46-.004),np.array([.01,.01,.012]))
    o=image(toimg(c,np.clip(a,0,1)),cx-w/2,y-base,w,h,80);hw=w/2-10
    for s in(-1,1):
        th="".join(f"M{x} 0l{9} {-13 if i%2 else 13}l3 {13 if i%2 else -13}Z" for i,x in enumerate(range(34,236,34)))
        o=f'<g transform="translate({f1(cx+s*hw)} {y-size*.28:.1f})scale({s} 1)"><path d="M4 0L22 -5L262 -1.200L300 0L262 1.200L22 5Z{th}" fill="#8b857e"/><path d="M4 0L22 -5L262 -1.200L300 0Z" fill="#d9d0c2"/><path d="M12 0L24 -11L36 0L24 11Z" fill="#7a0f0d" stroke="#d9d0c2" stroke-width="1.6"/></g>'+o
    return f'<ellipse cx="{cx}" cy="{y-24}" rx="430" ry="80" fill="url(#gr)" opacity=".28"/>'+o
def ironframe(w,h,bw=22,S=1.25,seed=5,inner=None,plate=74,glow=None):
    """perçinli demir çerçeve + çatlak taş zemin"""
    W,Hh=int(w*S),int(h*S);sh=(Hh,W);b=f'<rect width="{w}" height="{h}" fill="#000"/><path fill="#fff" fill-rule="evenodd" d="M0 0H{w}V{h}H0ZM{bw} {bw}V{h-bw}H{w-bw}V{bw}Z"/>'
    p=""
    for x,y,sx,sy in((0,0,1,1),(w,0,-1,1),(0,h,1,-1),(w,h,-1,-1)): p+=f'<path transform="translate({x} {y})scale({sx} {sy})" fill="#fff" d="M0 0H{plate}L{plate-10} {bw*.5}L{plate+12} {bw}L{plate-26} {bw+10}L{bw+14} {bw+14}L{bw+10} {plate-26}L{bw} {plate+12}L{bw*.5} {plate-10}L0 {plate}Z"/>'
    m=raster(b,w,h,S)[:Hh,:W];q=raster(p,w,h,S)[:Hh,:W];rv=""
    for x,y,sx,sy in((0,0,1,1),(w,0,-1,1),(0,h,1,-1),(w,h,-1,-1)): rv+="".join(f'<circle cx="{x+sx*a}" cy="{y+sy*c}" r="5" fill="#fff"/>' for a,c in((14,14),(50,12),(12,50)))
    n=int(w/92)
    for i in range(2,n-1): rv+="".join(f'<circle cx="{f1(w*i/n)}" cy="{yy}" r="3.8" fill="#fff"/>' for yy in(bw/2,h-bw/2))
    v=raster(rv,w,h,S)[:Hh,:W];H=bevel(m,6*S,True);H=np.where(q>.5,9*S*.8+bevel(q,5*S),H);H+=bevel(v,5*S,True)*1.1
    H-=.5*scratches(sh,int(w*h/2600),seed);H+=.32*fb(sh,3,seed)
    st=fb(sh,26,seed+30)*1.1+fb(sh,6,seed+31)*.28;cr=np.abs(fb(sh,40,seed+40)+.25*fb(sh,9,seed+41));crk=np.clip(1-cr/.045,0,1);st-=crk*3.2
    M=np.maximum(m,q);HH=np.where(M>.5,H+7,st);col=np.where(M[...,None]>.5,iron(sh,seed,.62)*1.05,np.array([.085,.082,.088])*(1+.22*fb(sh,12,seed+50))[...,None]*(1-.6*crk[...,None]))
    L=[((-.5,-.8,.55),(1.55,1.5,1.45),False),((.8,.6,.35),(.95,.09,.05),False)]
    if glow: L.append(((glow[0]*S,glow[1]*S,glow[2]*S,glow[3]*S),glow[4],True))
    sdw=gaussian_filter(np.roll(np.roll(M,int(6*S),0),int(4*S),1),5*S)*(1-M);c=lit(HH,col,L,amb=.12,gloss=20,spec=1.5)*(1-.78*sdw[...,None]);return toimg(tone(c*.165-.002))
