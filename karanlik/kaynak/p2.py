from lib import *
def spr(pts): return "M"+"L".join(f"{f1(x)} {f1(y)}" for x,y in pts)+"Z"
# ================= 4 LOBİ: oyma taş tablet =================
W,H=1200,860;css="";defs="";b=heading("Yaptıklarım",600,92)
tw,th,S=660,650,1.4;ox,oy=36,150
slab=f"M20 {th-14}V190C20 90 150 20 {tw/2} 14C{tw-150} 20 {tw-20} 90 {tw-20} 190V{th-14}Z"
X=[74+i*73.1 for i in range(8)];y1,y2,y3,y4=540,424,322,228
M1=[(X[2*i]+X[2*i+1])/2 for i in range(4)];M2=[(M1[0]+M1[1])/2,(M1[2]+M1[3])/2];M3=(M2[0]+M2[1])/2
G=[f"M{f1(X[i])} {y1-34}V{y2+34}H{f1(M1[i//2])}V{y2}" for i in range(8)];G2=[f"M{f1(M1[i])} {y2}V{y3+30}H{f1(M2[i//2])}V{y3}" for i in range(4)];G3=[f"M{f1(M2[i])} {y3}V{y4+36}H{f1(M3)}V{y4+4}" for i in range(2)]
gd="".join(G+G2+G3)
sl=raster(f'<path d="{slab}" fill="#fff"/>',tw,th,S);gr=raster(f'<path d="{gd}" fill="none" stroke="#fff" stroke-width="13" stroke-linejoin="round" stroke-linecap="round"/>'+"".join(f'<circle cx="{f1(x)}" cy="{y}" r="13" fill="#fff"/>' for x,y in [(m,y2) for m in M1]+[(m,y3) for m in M2]),tw,th,S)
in_=raster(f'<path d="{slab}" fill="none" stroke="#fff" stroke-width="5" transform="translate({tw*.03} {th*.035})scale(.94)"/>',tw,th,S)
SH="M-23 -26H23V3C23 18 12 27 0 33C-12 27 -23 18 -23 3Z"
EM=["M0 -15L4 -4H15L6 3L9 14L0 7L-9 14L-6 3L-15 -4H-4Z","M-3 -17H3V-6H13V0H3V17H-3V0H-13V-6H-3Z","M0 -16L12 0L0 16L-12 0Z","M-13 -13L-8 -16L0 -5L8 -16L13 -13L4 0L13 13L8 16L0 5L-8 16L-13 13L-4 0Z","M-14 10L-10 -10L-4 0L0 -14L4 0L10 -10L14 10Z","M0 -16C10 -4 12 2 12 6A12 11 0 0 1 -12 6C-12 2 -10 -4 0 -16Z","M-14 -10H14L0 16Z","M0 -14A14 14 0 1 0 12 8A11 11 0 1 1 0 -14Z"]
shd=raster("".join(f'<path transform="translate({f1(x)} {y1})" d="{SH}" fill="#fff"/>' for x in X),tw,th,S);eme=raster("".join(f'<path transform="translate({f1(x)} {y1})" d="{EM[i]}" fill="#fff"/>' for i,x in enumerate(X)),tw,th,S)
CU=f"M-46 -62H46C46 -22 30 2 9 10V26C10 34 26 36 28 44H-28C-26 36 -10 34 -9 26V10C-30 2 -46 -22 -46 -62Z";cupy=y4-52
cu=raster(f'<path transform="translate({f1(M3)} {cupy})" d="{CU}" fill="#fff"/><path transform="translate({f1(M3)} {cupy})" d="M-46 -52H-66C-66 -22 -52 -8 -34 -8M46 -52H66C66 -22 52 -8 34 -8" fill="none" stroke="#fff" stroke-width="9"/>',tw,th,S)
sh=sl.shape;h_=bevel(sl,13*S,True)+fb(sh,30,3)*1.1+fb(sh,7,4)*.42;cr=np.abs(fb(sh,46,9)+.3*fb(sh,11,10));crk=np.clip(1-cr/.035,0,1);h_-=crk*4*(sl>.5);h_-=bevel(gr,5*S,True)*1.25;h_-=bevel(in_,2*S)*1.1
h_+=bevel(shd,4*S)*1.0+bevel(eme,3*S,True)*1.3+bevel(cu,13*S,True)*1.15;chip=np.clip(fb(sh,16,14)-1.55,0,1);h_-=chip*7
col=np.array([.13,.125,.13])*(1+.22*fb(sh,14,20)+.10*nz(sh,1.2,1.2,21))[...,None]*(1-.5*crk[...,None]);met=np.maximum(shd,cu)>.5;col=np.where(met[...,None],iron(sh,8,.55)*1.15,col);col=np.where((eme>.5)[...,None],np.array([.5,.44,.36]),col)
stn=np.clip(gaussian_filter(gr,7*S)*2.2-.2,0,1)*np.clip(.5+.5*fb(sh,10,31),0,1);col=col*(1-stn[...,None]*.75)+np.array([.16,.012,.010])*(stn[...,None]*.75)
c=lit(h_,col,[((-.55,-.75,.5),(1.75,1.7,1.7),False),((.85,.35,.3),(1.0,.085,.045),False),((M3*S,cupy*S,120,230),(3.2,.42,.14),True)],amb=.11,gloss=18,spec=.45,ao=6)
al=np.clip(np.maximum(sl,gaussian_filter(np.roll(sl,10,0),12)*.9),0,1);b+=f'<ellipse cx="{ox+tw/2}" cy="{oy+260}" rx="450" ry="400" fill="url(#gr)" opacity=".34"/>'+image(toimg(np.where(sl[...,None]>.02,tone(c*.34-.003),0),al),ox,oy,tw,th,84)
# oluklardan akan kan
css+='.kn{fill:none;stroke-linejoin:round;stroke-linecap:round;stroke-dasharray:300;stroke-dashoffset:300}'
for r,(a,e) in enumerate(((6,24),(30,44),(50,62))): css+=f'@keyframes kn{r}{{0%,{a}%{{stroke-dashoffset:300;opacity:1}}{e}%,93%{{stroke-dashoffset:0;opacity:1}}99%,to{{stroke-dashoffset:0;opacity:0}}}}.k{r}{{animation:kn{r} 10s ease-in-out infinite}}'
css+='@keyframes dol{0%,60%{transform:scaleY(0)}76%,93%{transform:scaleY(1);opacity:1}99%,to{transform:scaleY(1);opacity:0}}@keyframes par{0%,62%{opacity:0}76%,92%{opacity:1}to{opacity:0}}@keyframes tas{0%,74%{opacity:0;stroke-dashoffset:120}76%{opacity:1;stroke-dashoffset:120}86%,93%{stroke-dashoffset:0;opacity:1}99%,to{opacity:0;stroke-dashoffset:0}}'
def flow(d,r): return "".join(f'<path class="kn k{r}" d="{d}" stroke="{c_}" stroke-width="{w}" {ex}/>' for c_,w,ex in(("#3a0403",10,""),("#a50f0c",7,""),("#ff5a3c",2,'opacity=".75" transform="translate(-1.6 -1.2)"')))
def pool(x,y,r): return f'<circle cx="{f1(x)}" cy="{y}" r="9" fill="#a50f0c" stroke="#3a0403" stroke-width="2" style="animation:par{r} 10s infinite"/><circle cx="{f1(x-2.6)}" cy="{y-3}" r="2.2" fill="#ff8a6a" style="animation:par{r} 10s infinite"/>'
for r,(a,e) in enumerate(((22,25),(42,45))): css+=f'@keyframes par{r}{{0%,{a}%{{opacity:0}}{e}%,93%{{opacity:1}}99%,to{{opacity:0}}}}'
o="".join(flow(G[i],0) for i in(1,2,5,6))+"".join(pool(m,y2,0) for m in M1)+flow(G2[1],1)+flow(G2[2],1)+"".join(pool(m,y3,1) for m in M2)+flow(G3[0],2)
defs+=f'<clipPath id="kc"><path transform="translate({f1(M3)} {cupy})scale(.86 .9)translate(0 -4)" d="M-46 -62H46C46 -22 30 2 9 10H-9C-30 2 -46 -22 -46 -62Z"/></clipPath>'
o+=f'<circle cx="{f1(M3)}" cy="{cupy-10}" r="170" fill="url(#gr)" style="animation:par 10s infinite"/><g clip-path="url(#kc)"><rect x="{f1(M3-50)}" y="{cupy-70}" width="100" height="84" fill="#8c0d0a" opacity=".88" style="transform-origin:0 {cupy+14}px;animation:dol 10s ease-in-out infinite"/><path d="M{f1(M3-34)} {cupy-50}C{f1(M3-32)} {cupy-26} {f1(M3-24)} {cupy-10} {f1(M3-14)} {cupy-4}" stroke="#ff7a5a" stroke-width="3" fill="none" style="animation:par 10s infinite"/></g>'
o+="".join(f'<path d="M{f1(M3+dx)} {cupy-60}C{f1(M3+dx+3)} {cupy-20} {f1(M3+dx-4)} {cupy+10} {f1(M3+dx+1)} {cupy+dy}" fill="none" stroke="#a50f0c" stroke-width="5" stroke-linecap="round" stroke-dasharray="120" style="animation:tas 10s ease-in infinite"/>' for dx,dy in((-40,18),(42,30)))
b+=f'<g transform="translate({ox} {oy})">{o}</g>'+ash(22,90,300,680,800,7,dy=(-240,-90))
tx=742;S2=1.4;m,Hm_,w,h,base=title_metal("Lobi",150,S=S2,b=11,seed=15);c=lit(Hm_,iron(m.shape,15,.44)*1.15,[((-.5,-.8,.55),(2.3,2.2,2.1),False),((.7,.7,.3),(1.1,.09,.05),False)],amb=.08,gloss=24,spec=1.5);al=np.clip(np.maximum(m,gaussian_filter(m,5)*1.5),0,1)
b+=image(toimg(np.where(m[...,None]>.02,tone(c*.46-.004),np.array([.01,.01,.012])),al),tx-38,320-base,w,h,82)
y=392
for l in wrap("E-spor ve halı saha turnuvalarını yöneten masaüstü uygulaması. Takipçiler canlı skoru telefondan izliyor.",34,424): b+=text(l,tx,y,34,BONE);y+=45
b+=f'<path d="M{tx} {y-10}L{tx+410} {y-12}L{tx} {y-7}Z" fill="#8c0d0a"/>';y+=34
for l in("C#, .NET 10, DevExpress","EF Core, SQLite, Gemini API","335 test metodu"): b+=text(l,tx,y,31,"#c9a58c",TB);y+=42
svg("4-lobi",W,H,b,css,defs,"Lobi")
# ================= 5-8 MÜHÜRLER =================
RV="M22 128C18 104 30 82 50 74C50 60 62 49 77 52C84 53 89 58 90 64L108 74L88 76C90 96 80 118 62 130L58 150L52 134L40 138L26 176L18 170Z"
E={
"ses":[('<path d="M34 126C52 158 108 162 138 122C152 102 158 84 160 58L190 40C196 92 178 136 146 160C106 188 50 176 22 138Z"/>',15),('<path d="M156 60L192 36L196 44L161 70ZM118 134L136 152L128 158L110 141ZM72 152L76 174L67 172L64 150ZM22 122L42 118L46 128L22 142Z"/>',5),('<path d="M150 26C140 20 128 18 118 20M156 10C138 0 118 0 104 6M144 42C138 38 130 36 122 38" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round"/>',4)],
"yuz":[('<path d="M100 18C62 18 46 48 48 88C50 124 70 160 100 182C130 160 150 124 152 88C154 48 138 18 100 18Z"/>',24),('<path d="M94 60H106L112 116H88ZM56 74C70 62 84 66 92 74L90 80C80 74 68 74 58 82ZM144 74C130 62 116 66 108 74L110 80C120 74 132 74 142 82Z"/>',5),('<path d="M97 18H103V60H97Z"/>',4),('-<path d="M60 90C70 80 84 82 90 92C82 100 68 100 60 90ZM140 90C130 80 116 82 110 92C118 100 132 100 140 90ZM80 138C92 132 108 132 120 138C108 144 92 144 80 138Z"/>',9),('-<path d="M64 112L74 126M136 112L126 126M100 150V172" fill="none" stroke="#fff" stroke-width="3"/>',3)],
"sohbet":[('<path d="M30 74H170V166H30Z"/>',9),('-<path d="M30 74L100 126L170 74M30 166L82 114M170 166L118 114" fill="none" stroke="#fff" stroke-width="4"/>',4),('<path d="M100 98C116 96 128 108 126 122C130 136 116 150 102 147C86 151 72 138 75 123C71 109 84 97 100 98Z"/>',9),('<path d="M93 34H107V112L100 192L93 112Z"/>',6),('<path d="M62 34C62 26 70 24 78 26H122C130 24 138 26 138 34C138 42 130 42 122 40H78C70 42 62 42 62 34Z"/>',6),('<path d="M95 -8H105V28H95Z"/>',5),('<circle cx="100" cy="-10" r="9"/>',7),('-<path d="M100 46V104" fill="none" stroke="#fff" stroke-width="2.6"/>',2)],
"kus":[('<path d="M24 176L42 150L32 150L50 124L41 124L58 96C60 62 86 38 115 42C133 44 144 54 148 68L149 98C150 118 145 138 150 162L137 154L139 182L123 164L117 194L102 170L88 192L77 168L58 188L58 166Z"/>',15),('<path d="M136 58C156 60 178 70 196 88C196 93 193 98 188 100C176 97 160 97 142 100C134 90 132 70 136 58Z"/>',8),('-<path d="M138 86C158 84 176 86 192 93" fill="none" stroke="#fff" stroke-width="3.4"/><circle cx="117" cy="70" r="8"/>',5),('<path d="M98 58C108 50 124 52 132 62L128 67C120 59 108 58 100 64Z"/>',4),('-<path d="M70 110C76 126 74 140 68 152M88 108C94 126 94 142 90 158M106 108C112 126 112 144 108 160M124 108C128 122 130 136 128 148M82 76C78 84 72 92 70 98" fill="none" stroke="#fff" stroke-width="3"/>',3)]}
TIT=[("5-ses","ses","Ses ve metin","Türkçe yazıyı okur, konuşmayı internetsiz yazıya çevirir."),("6-yuz","yuz","Yüz tanıma","Kameradaki yüzü bulur, kime ait olduğunu tahmin eder."),("7-sohbet","sohbet","Sohbet","TCP sunucusu ve istemcisi. Genel ve özel mesajlaşma."),("8-kus","kus","Flappy Bird","Hazır motor kullanmadan, GDI+ ile yazdığım oyun.")]
def seal(k,seed,s=1.12):
    w=330;c0=w/2;R=138;fill=lambda q,z:raster(f'<g fill="#fff">{q}</g>',w,w,s)
    sp=''.join(spr([(c0+r_*math.sin(6.2832*(i+o_)/16),c0-r_*math.cos(6.2832*(i+o_)/16)) for r_,o_ in((132,-.17),(141,-.05),(164,0),(141,.05),(132,.17))]) for i in range(16))
    base=np.maximum(fill(f'<circle cx="{c0}" cy="{c0}" r="{R}"/>',0),fill(f'<path d="{sp}"/>',0));dish=fill(f'<circle cx="{c0}" cy="{c0}" r="112"/>',0);rim=fill(f'<circle cx="{c0}" cy="{c0}" r="125" fill="none" stroke="#fff" stroke-width="3"/>',0)
    r=random.Random(seed);nt="".join(f'<path transform="translate({c0} {c0})rotate({f1(360*i/36)})translate(0 -125)" d="{r.choice(("M0 -7V7","M-4 -6L4 6","M-4 -6L4 6M4 -6L-4 6","M-4 -5H4M0 -5V7","M-4 6L0 -6L4 6"))}" fill="none" stroke="#fff" stroke-width="2.4"/>' for i in range(36));nt=fill(nt,0)
    Hh=bevel(base,9*s,True)-bevel(dish,8*s)*1.05-bevel(rim,2*s)*0-bevel(nt,1.6*s)*1.5;em=np.zeros(base.shape,bool)
    for q,z in E[k]:
        neg=q[0]=="-";q=q[1:] if neg else q;a=raster(f'<g fill="#fff" transform="translate({c0-100*.98} {c0-100*.98})scale(.98)">{q}</g>',w,w,s);B=bevel(a,z*s,True);Hh=Hh-B*1.3 if neg else Hh+B*1.15
        if not neg: em|=a>.5
    Hh-=.5*scratches(base.shape,120,seed);Hh+=.30*fb(base.shape,3,seed)*(base>.5)
    col=iron(base.shape,seed,.56)*1.1;col=np.where(em[...,None],np.array([.40,.35,.30])*(1+.22*fb(base.shape,6,seed+3))[...,None],col);pit=np.clip((-(Hh-gaussian_filter(Hh,6)))*.16,0,1)[...,None];col=col*(1-pit*.8)
    a=np.clip(np.maximum(base,gaussian_filter(np.roll(base,9,0),12)*.95),0,1);out=[];n=12
    for j in range(n):
        t=6.2832*j/n;c=lit(Hh,col,[((math.cos(t-1.9)*.8,math.sin(t-1.9)*.8,.5),(2.3,2.25,2.2),False),((math.cos(t+1.2),math.sin(t+1.2),.32),(1.5,.13,.065),False)],amb=.10,gloss=20,spec=1.3,ao=5);out.append(toimg(np.where(base[...,None]>.02,tone(c*.145-.0015),0),a))
    return out,w
OV={"ses":"".join(f'<path d="M{f1(352-r*.55)} {f1(118-r*.62)}A{r} {r} 0 0 1 {f1(352+r*.62)} {f1(118+r*.45)}" fill="none" stroke="#ff4a2a" stroke-width="3" stroke-linecap="round" style="animation:ses 2.8s linear {-i*.7:.1f}s infinite;transform-origin:352px 118px"/>' for i,r in enumerate((40,40,40,40))),
"yuz":'<g style="animation:pulse 2.4s ease-in-out infinite"><ellipse cx="275" cy="190" rx="30" ry="15" fill="url(#ge)"/><ellipse cx="325" cy="190" rx="30" ry="15" fill="url(#ge)"/></g><g style="animation:tr 4.2s ease-in-out infinite"><path d="M196 0H404" stroke="#ff4a2a" stroke-width="2.4"/><rect x="196" y="-22" width="208" height="44" fill="url(#trg)"/></g>'+"".join(f'<path d="M{300+sx*106} {200+sy*74}V{200+sy*106}H{300+sx*74}" fill="none" stroke="#ff5a3a" stroke-width="4" style="animation:pulse 2.4s infinite"/>' for sx in(-1,1) for sy in(-1,1)),
"sohbet":'<circle cx="300" cy="222" r="70" fill="url(#gr)" style="animation:pulse 1.9s ease-in-out infinite"/><path d="M300 290C301 306 297 318 300 332" stroke="#a50f0c" stroke-width="5" stroke-linecap="round" fill="none" stroke-dasharray="50" style="animation:kd 3.6s ease-in infinite"/><path d="M0 -8C4 -2 6 2 6 5A6 6 0 0 1 -6 5C-6 2 -4 -2 0 -8Z" fill="#a50f0c" style="animation:dm 3.6s ease-in infinite"/>',
"kus":'<circle cx="318" cy="168" r="15" fill="url(#ge)" style="animation:pulse 2s infinite"/>'+"".join(f'<path d="M0 0C6 -9 18 -12 27 -9C20 -3 10 3 0 0Z" fill="#0a0708" stroke="#6b1512" stroke-width=".8" style="animation:ty {5+i*.9:.1f}s linear {-i*1.7:.1f}s infinite;--a:{f1(210+i*42)}px;--b:{f1(230+i*34)}px"/>' for i in range(5))}
CS={"ses":"@keyframes ses{0%{transform:scale(.5);opacity:0}25%{opacity:.95}to{transform:scale(2.6);opacity:0}}","yuz":"@keyframes tr{0%,to{transform:translateY(106px)}50%{transform:translateY(296px)}}","sohbet":"@keyframes kd{0%{stroke-dashoffset:50}45%,70%{stroke-dashoffset:0;opacity:1}85%,to{opacity:0;stroke-dashoffset:0}}@keyframes dm{0%,45%{transform:translate(300px,336px);opacity:0}48%{opacity:1}80%{transform:translate(300px,404px);opacity:1}84%,to{transform:translate(300px,408px);opacity:0}}","kus":"@keyframes ty{0%{transform:translate(var(--a),70px) rotate(0);opacity:0}15%{opacity:1}80%{opacity:1}to{transform:translate(var(--b),390px) rotate(400deg);opacity:0}}"}
for i,(fn,k,t,d) in enumerate(TIT):
    W,H=600,560;fr,w=seal(k,50+i);css,fb_=frames(fr,300-w*.56,200-w*.56,w*1.12,w*1.12,5.4,68,i*.9);css+=CS[k]
    b=f'<circle cx="300" cy="200" r="290" fill="url(#gr)" opacity=".36" style="animation:pulse 5s ease-in-out {-i*1.2}s infinite"/>{fb_}{OV[k]}'
    b+=text(t,302,437,58,"#000",MC,"middle",extra='opacity=".8"')+text(t,300,434,58,"url(#ct)",MC,"middle")
    for j,l in enumerate(balance(d,30,530)): b+=text(l,300,478+j*38,30,"#cfc6b8",TX,"middle")
    b+=ash(10,140,240,460,400,80+i,dy=(-170,-70))
    svg(fn,W,H,b,css,'<linearGradient id="trg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ff3a1c" stop-opacity="0"/><stop offset=".5" stop-color="#ff3a1c" stop-opacity=".30"/><stop offset="1" stop-color="#ff3a1c" stop-opacity="0"/></linearGradient>',t)
