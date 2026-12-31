import math, base64, io, os, random
import numpy as np, uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from PIL import Image
import pathops
HERE=os.path.dirname(os.path.abspath(__file__)); BG="#0d1117"
GOLD,GOLD2,GOLDD,TEAL,INK,PAPER,MUTE="#f3cd86","#fff0c4","#b07c3a","#6fe3cd","#eef3f1","#ecd9ae","#a9bcc0"
f1=lambda v:("%.1f"%v).rstrip("0").rstrip(".") if v==v else "0"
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
            for inf,pos in zip(b.glyph_infos,b.glyph_positions):
                out.append((i,s.t[i].getGlyphName(inf.codepoint),x+pos.x_offset*k));x+=pos.x_advance*k+ls
        return out,x-ls
    def w(s,t,z,ls=0): return s.layout(t,z,ls)[1]
    def path(s,txt,x,y,size,anchor="start",ls=0):
        L,w=s.layout(txt,size,ls);k=size/s.u;x-={"start":0,"middle":w/2,"end":w}[anchor];d=[]
        for i,g,gx in L:
            q=pathops.Path();s.g[i][g].draw(q.getPen(glyphSet=s.g[i]));q.simplify(fix_winding=True);p=SVGPathPen(None,ntos=f1);q.draw(TransformPen(p,(k,0,0,-k,x+gx,y)));d.append(p.getCommands())
        return "".join(d)
GO=Face("grenze-gotisch","600");GOM=Face("grenze-gotisch","500");GR=Face("grenze","500");GRB=Face("grenze","600")
def text(t,x,y,z,fill=INK,face=None,anchor="start",ls=0,extra=""): return f'<path fill="{fill}" d="{(face or GR).path(t,x,y,z,anchor,ls)}" {extra}/>'
def wrap(t,z,w,face=None):
    L=[""]
    for q in t.split():
        k=(L[-1]+" "+q).strip()
        if (face or GR).w(k,z)<=w: L[-1]=k
        else: L.append(q)
    return L
def balance(t,z,w,face=None):
    n=len(wrap(t,z,w,face));a=w
    while a>60 and len(wrap(t,z,a-6,face))==n: a-=6
    return wrap(t,z,a,face)
def para(t,x,y,z,w,lh=None,**k): return "".join(text(l,x,y+i*(lh or z*1.22),z,**k) for i,l in enumerate(wrap(t,z,w,k.get("face"))))
def uri(im,q=82,fmt="webp"):
    b=io.BytesIO();im.save(b,fmt,quality=q,method=6);return f"data:image/{fmt};base64,"+base64.b64encode(b.getvalue()).decode()
def image(im,x,y,w,h,q=82,extra=""): return f'<image x="{f1(x)}" y="{f1(y)}" width="{f1(w)}" height="{f1(h)}" preserveAspectRatio="none" href="{uri(im,q)}" {extra}/>'
def frames(ims,x,y,w,h,dur,q=70,extra=""):
    n=len(ims);css=f'@keyframes fr{n}{{0%{{opacity:1}}{100/n:.4f}%,to{{opacity:0}}}}.fr{n}{{opacity:0;animation:fr{n} {dur}s step-end infinite}}'
    return css,"".join(f'<image class="fr{n}" style="animation-delay:{-dur+dur*k/n:.3f}s" x="{x}" y="{y}" width="{w}" height="{h}" preserveAspectRatio="none" href="{uri(i,q)}" {extra}/>' for k,i in enumerate(ims))
DEFS=f'''<linearGradient id="gold" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff6d8"/><stop offset=".45" stop-color="#f3cd86"/><stop offset=".55" stop-color="#d79f52"/><stop offset="1" stop-color="#f7dca0"/></linearGradient>
<radialGradient id="gg"><stop offset="0" stop-color="#ffe2a0" stop-opacity=".9"/><stop offset=".25" stop-color="#f6bd62" stop-opacity=".38"/><stop offset="1" stop-color="#f6bd62" stop-opacity="0"/></radialGradient>
<radialGradient id="gt"><stop offset="0" stop-color="#d6fff5" stop-opacity=".95"/><stop offset=".25" stop-color="#5fe0c8" stop-opacity=".4"/><stop offset="1" stop-color="#5fe0c8" stop-opacity="0"/></radialGradient>'''
CSS='''@keyframes rot{to{transform:rotate(360deg)}}@keyframes tor{to{transform:rotate(-360deg)}}@keyframes pulse{0%,to{opacity:.35}50%{opacity:1}}@keyframes bob{0%,to{transform:translateY(-6px)}50%{transform:translateY(6px)}}
@keyframes rise{0%{transform:translate(0,0);opacity:0}15%{opacity:1}75%{opacity:.8}to{transform:translate(var(--dx),var(--dy));opacity:0}}
.c{transform-box:fill-box;transform-origin:center}'''
def svg(name,w,h,body,css="",defs="",title="",bg=True):
    s=(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img"><title>{title}</title><defs>{DEFS}{defs}</defs><style>{CSS}{css}@media(prefers-reduced-motion:reduce){{*{{animation-play-state:paused!important}}}}</style>'
       +(f'<rect width="{w}" height="{h}" fill="{BG}"/>' if bg else "")+body+"</svg>")
    open(f"{HERE}/out/{name}.svg","w").write(s);print(f"{name:18}{len(s)//1024} KB")
# ---- süs ve büyü öğeleri ----
def rune(r):
    """uydurma rün: dikey gövde + rastgele kollar (0..10 x 0..16)"""
    s="M3 0V16"
    for _ in range(r.randint(1,3)):
        a=r.choice((0,3,5,8,11));s+=r.choice((f"M3 {a}L9 {a+4}",f"M3 {a+5}L9 {a+1}",f"M3 {a}L8 {a+3}L3 {a+6}",f"M-2 {a+2}L8 {a+5}"))
    return s
def runering(R,n,sz,seed,col=GOLD,op=.9,sw=1.6):
    r=random.Random(seed);k=sz/16;return f'<g fill="none" stroke="{col}" stroke-width="{f1(sw/k)}" stroke-linecap="round" opacity="{op}">'+"".join(f'<path transform="rotate({f1(360*i/n)})translate({f1(-3*k)} {f1(-R-sz/2)})scale({f1(k*10)[:5] if 0 else round(k,3)})" d="{rune(r)}"/>' for i in range(n))+"</g>"
def poly(R,n,step=1,ph=0):
    p=[(R*math.sin(2*math.pi*(i*step)/n+ph),-R*math.cos(2*math.pi*(i*step)/n+ph)) for i in range(n)]
    if step>1 and math.gcd(n,step)>1:
        g=math.gcd(n,step);o=""
        for j in range(g): o+="M"+"L".join(f"{f1(R*math.sin(2*math.pi*(j+i*step)/n+ph))} {f1(-R*math.cos(2*math.pi*(j+i*step)/n+ph))}" for i in range(n//g))+"Z"
        return o
    return "M"+"L".join(f"{f1(x)} {f1(y)}" for x,y in p)+"Z"
def ring(R,sw,col=GOLD,op=1,dash=""): return f'<circle r="{f1(R)}" fill="none" stroke="{col}" stroke-width="{sw}" opacity="{op}" {f"stroke-dasharray={chr(34)}{dash}{chr(34)}" if dash else ""}/>'
def glowring(R,col=GOLD): return ring(R,14,col,.07)+ring(R,7,col,.12)+ring(R,2.2,col,.95)
def spin(b,dur,rev=False): return f'<g style="animation:{"tor" if rev else "rot"} {dur}s linear infinite">{b}</g>'
def motes(n,x0,y0,x1,y1,seed,cols=("gg","gt"),r=(5,14),dy=(-160,-60),dur=(6,13)):
    q=random.Random(seed);o=""
    for i in range(n):
        d=q.uniform(*dur);z=q.uniform(*r)
        o+=f'<circle cx="{f1(q.uniform(x0,x1))}" cy="{f1(q.uniform(y0,y1))}" r="{f1(z)}" fill="url(#{q.choice(cols)})" style="--dx:{f1(q.uniform(-60,60))}px;--dy:{f1(q.uniform(*dy))}px;animation:rise {d:.1f}s ease-in-out {-q.uniform(0,d):.1f}s infinite"/>'
    return o
def heading(t,cx,y,z=78):
    w=GO.w(t,z)/2+34;o=f'<ellipse cx="{cx}" cy="{y-24}" rx="{f1(w+150)}" ry="70" fill="url(#gg)" opacity=".28"/>'
    for s in(-1,1):
        o+=f'<g transform="translate({f1(cx+s*w)} {y-22})scale({s} 1)" fill="none" stroke="{GOLD}" stroke-width="2.4" stroke-linecap="round"><path d="M14 0H250" opacity=".8"/><path d="M40 0C70 -26 96 -22 98 -8C99 4 82 5 82 -6M40 0C70 26 96 22 98 8C99 -4 82 -5 82 6M112 0C140 -16 160 -13 162 -4M112 0C140 16 160 13 162 4"/><path d="M0 0L10 -10L20 0L10 10Z" fill="{GOLD}" stroke="none"/><circle cx="256" r="4" fill="{GOLD}" stroke="none"/></g>'
    return o+text(t,cx+3,y+4,z,"#04070c",GO,"middle",extra='opacity=".8"')+text(t,cx,y,z,"url(#gold)",GO,"middle")
def frame(x,y,w,h,fill="#0b1219",op=.86):
    """köşeleri işlemeli çift çizgili çerçeve"""
    c=34;o=f'<path d="M{x+c} {y}H{x+w-c}Q{x+w-c} {y+c} {x+w} {y+c}V{y+h-c}Q{x+w-c} {y+h-c} {x+w-c} {y+h}H{x+c}Q{x+c} {y+h-c} {x} {y+h-c}V{y+c}Q{x+c} {y+c} {x+c} {y}Z" fill="{fill}" fill-opacity="{op}" stroke="{GOLDD}" stroke-width="3"/>'
    i=11;o+=f'<rect x="{x+i}" y="{y+i}" width="{w-2*i}" height="{h-2*i}" fill="none" stroke="{GOLD}" stroke-width="1.3" opacity=".55" />'
    for sx,sy,px,py in((1,1,x,y),(-1,1,x+w,y),(1,-1,x,y+h),(-1,-1,x+w,y+h)):
        o+=f'<g transform="translate({px} {py})scale({sx} {sy})" fill="none" stroke="{GOLD}" stroke-width="2.2"><path d="M6 6L22 22M10 60C10 30 30 10 60 10M18 78C16 46 34 40 40 48C44 56 32 60 31 50M78 18C46 16 40 34 48 40C56 44 60 32 50 31"/><circle cx="12" cy="12" r="6" fill="{GOLD}" stroke="none"/></g>'
    return o
