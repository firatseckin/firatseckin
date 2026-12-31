from lib import *
def mat(yaw,pit):
    c,s=math.cos(yaw),math.sin(yaw);Y=np.array([[c,0,s],[0,1,0],[-s,0,c]]).T;c,s=math.cos(pit),math.sin(pit);X=np.array([[1,0,0],[0,c,-s],[0,s,c]]).T;return Y@X
def proj(M,p,w,h):
    v=M@np.array(p,float);k=7/(7-v[2])/2.62*h;return w/2+v[0]*k,h/2-v[1]*k
P={"ses":(.36,.10),"yuz":(.28,.10),"sohbet":(.36,.10),"kus":(.30,.10)}
def aff(k,sc,ox,oy):
    M=mat(*P[k]);w,h=520,600;o=proj(M,(0,0,.24),w,h);x=proj(M,(.42,0,.24),w,h);y=proj(M,(0,-.42,.24),w,h)
    return "matrix("+" ".join(f"{v:.4f}" for v in((x[0]-o[0])/100*sc,(x[1]-o[1])/100*sc,(y[0]-o[0])/100*sc,(y[1]-o[1])/100*sc,ox+o[0]*sc,oy+o[1]*sc))+")"
C2={"ses":"#8ff5e2","yuz":"#ffb3a0","sohbet":"#a9c4ff","kus":"#ffd98a"}
def base_sigil(c,seed): return ring(100,2,c,.9)+spin(runering(82,20,14,seed,c,.8,1.8),36)+ring(74,1.4,c,.7)
def s_ses(c):
    o=base_sigil(c,3);r=random.Random(4)
    for i in range(13):
        x=-54+i*9;h=(1-abs(i-6)/8)*r.uniform(44,86);o+=f'<rect class="c" x="{x-2.6}" y="{f1(-h/2)}" width="5.2" height="{f1(h)}" rx="2.6" fill="{c}" style="animation:ses {r.uniform(.7,1.4):.2f}s ease-in-out {-r.uniform(0,1.4):.2f}s infinite"/>'
    return o,'@keyframes ses{0%,to{transform:scaleY(.25)}50%{transform:scaleY(1)}}'
def s_yuz(c):
    pt={"a":(0,-56),"b":(-30,-46),"c":(30,-46),"d":(-42,-16),"e":(42,-16),"f":(-36,20),"g":(36,20),"h":(-16,48),"i":(16,48),"j":(0,56),"k":(-20,-14),"l":(20,-14),"m":(0,-20),"n":(0,10),"o":(-9,16),"p":(9,16),"q":(-15,32),"r":(15,32),"s":(0,36)}
    E="ab ac bd ce df eg fh gi hj ij am bk cl dk el km lm mn no np kn ln oq pr qs rs sj qh ri fq gr ok pl bm cm".split()
    o=ring(100,2,c,.9)+spin(ring(90,6,c,.6,"3 14"),30,True)+ring(80,1.2,c,.6)
    o+=f'<path d="{"".join(f"M{pt[e[0]][0]} {pt[e[0]][1]}L{pt[e[1]][0]} {pt[e[1]][1]}" for e in E)}" stroke="{c}" stroke-width="1.5" opacity=".75"/>'
    o+="".join(f'<circle cx="{x}" cy="{y}" r="{4.4 if k in "kl" else 2.8}" fill="#fff" style="animation:pulse {1.6+i%5*.3:.1f}s ease-in-out {-i*.3:.1f}s infinite"/>' for i,(k,(x,y)) in enumerate(pt.items()))
    o+=f'<g style="animation:tara 3.4s ease-in-out infinite"><rect x="-66" y="-1.500" width="132" height="3" fill="#fff"/><rect x="-66" y="-16" width="132" height="32" fill="{c}" opacity=".22"/></g>'
    for sx in(-1,1):
        for sy in(-1,1): o+=f'<path d="M{sx*62} {sy*46}V{sy*64}H{sx*44}" fill="none" stroke="#fff" stroke-width="3.4" opacity=".9"/>'
    return o,'@keyframes tara{0%,to{transform:translateY(-52px)}50%{transform:translateY(52px)}}'
def s_sohbet(c):
    o=base_sigil(c,9)
    for s in(-1,1): o+=f'<g transform="translate({s*38} {s*14})"><circle r="30" fill="url(#gt)" opacity=".8"/><path d="M-22 -16H22V12H{4*s+6}L{s*10} 24L{4*s-6} 12H-22Z" fill="#0d1533" stroke="{c}" stroke-width="2.6" stroke-linejoin="round"/>'+"".join(f'<circle cx="{q*11}" cy="-2" r="3.4" fill="#fff" style="animation:pulse 1.2s {q*.2+(.6 if s>0 else 0):.1f}s infinite"/>' for q in(-1,0,1))+"</g>"
    for d,b,p in((2.4,0,"M-38 -14C-20 -66 30 -50 38 0"),(2.4,-1.2,"M38 14C20 66 -30 50 -38 0")):
        o+=f'<path d="{p}" fill="none" stroke="{c}" stroke-width="1.4" stroke-dasharray="3 6" opacity=".8"/><circle r="13" fill="url(#gg)"><animateMotion dur="{d}s" begin="{b}s" repeatCount="indefinite" path="{p}"/></circle><circle r="3.6" fill="#fff"><animateMotion dur="{d}s" begin="{b}s" repeatCount="indefinite" path="{p}"/></circle>'
    return o,""
def s_kus(c):
    o=ring(100,2,c,.9)+ring(80,1.4,c,.7)+spin(ring(90,7,c,.55,"2 12"),50)
    col=lambda x,g:f'<g transform="translate({x} 0)"><path d="M-9 -82V{g-26}M9 -82V{g-26}M-9 82V{g+26}M9 82V{g+26}M0 -82V{g-26}M0 82V{g+26}" stroke="{c}" stroke-width="2" opacity=".8"/><path d="M-14 {g-26}H14V{g-19}H-14ZM-14 {g+26}H14V{g+19}H-14Z" fill="{c}"/></g>'
    o+=f'<g clip-path="url(#kc)"><g style="animation:kay 4s linear infinite">'+"".join(col(x,g) for x,g in((-80,14),(0,-16),(80,14),(160,-16)))+'</g></g>'
    o+=f'<g style="animation:uc 4s ease-in-out infinite"><circle r="34" fill="url(#gg)"/><path d="M-22 2C-14 -10 2 -13 13 -7L25 -3L14 1C6 12 -8 12 -22 2Z" fill="#fff6dc"/><path d="M-22 2L-34 -4L-31 3L-35 10Z" fill="#fff6dc"/><path d="M-6 -6C-14 -26 -2 -32 6 -30C4 -20 6 -12 4 -6Z" fill="#ffe2a0" stroke="#7a4a18" stroke-width="1"><animate attributeName="d" dur=".36s" repeatCount="indefinite" values="M-6 -6C-14 -26 -2 -32 6 -30C4 -20 6 -12 4 -6Z;M-6 0C-14 18 -4 24 4 22C3 14 5 6 4 0Z;M-6 -6C-14 -26 -2 -32 6 -30C4 -20 6 -12 4 -6Z"/></path><circle cx="13" cy="-4" r="1.9" fill="#2a1608"/></g>'
    return o,'@keyframes kay{to{transform:translateX(-160px)}}@keyframes uc{0%,to{transform:translate(-14px,-16px)}25%{transform:translate(-14px,0)}50%{transform:translate(-14px,14px)}75%{transform:translate(-14px,0)}}'
CARD=[("5-ses","ses",s_ses,"Yazıyı konuşturan büyü","Türkçe yazıyı okur, konuşmayı internetsiz yazıya çevirir."),("6-yuz","yuz",s_yuz,"Yüzleri tanıyan büyü","Kameradaki yüzü bulur, kime ait olduğunu tahmin eder."),
      ("7-sohbet","sohbet",s_sohbet,"Uzaktan fısıldama büyüsü","TCP ile çalışan sohbet, genel ve özel mesajlaşma."),("8-kus","kus",s_kus,"Kuş uçurma büyüsü","Hazır motor kullanmadan yazdığım Flappy Bird benzeri oyun.")]
for i,(fn,k,sg,t,d) in enumerate(CARD):
    W,H=600,580;bk=Image.open(f"img/b_{k}.png");sc=.66;w,h=520*sc,600*sc;x,y=300-w/2+6,8;c=C2[k];s,css=sg(c)
    defs=f'<radialGradient id="cg"><stop offset="0" stop-color="{c}" stop-opacity=".42"/><stop offset=".5" stop-color="{c}" stop-opacity=".12"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient><clipPath id="kc"><circle r="79"/></clipPath>'
    b=f'<ellipse cx="300" cy="215" rx="290" ry="235" fill="url(#cg)" style="animation:pulse 5s ease-in-out {-i}s infinite"/><g transform="translate(300 205)" opacity=".34">'+spin(ring(199,1.6,c,.8)+runering(184,36,14,20+i,c,.8),80,i%2==1)+spin(f'<path d="{poly(174,7,3)}" fill="none" stroke="{c}" stroke-width="1.1" opacity=".6"/>',110)+"</g>"
    b+=f'<ellipse cx="304" cy="400" rx="120" ry="13" fill="#000" opacity=".5"/>'
    b+=f'<g style="animation:bob {5+i*.5}s ease-in-out {-i*1.1}s infinite">'+image(bk,x,y,w,h,86)+f'<g transform="{aff(k,sc,x,y)}">{s}</g></g>'
    b+=motes(12,120,250,480,420,60+i,dy=(-190,-70))
    z=46
    while GO.w(t,z)>560: z-=1
    b+=text(t,300,466,z,"url(#gold)",GO,"middle")
    for j,l in enumerate(balance(d,31,540)): b+=text(l,300,508+j*37,31,"#d3dfe0",GR,"middle")
    svg(fn,W,H,b,css,defs,t)
# ================= LOBİ =================
W,H=1200,800;b="";css="";c="#ffd98a"
defs='<linearGradient id="isk" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#ffd58a" stop-opacity=".50"/><stop offset="1" stop-color="#ffd58a" stop-opacity="0"/></linearGradient><radialGradient id="cg"><stop offset="0" stop-color="#7d8cff" stop-opacity=".30"/><stop offset="1" stop-color="#7d8cff" stop-opacity="0"/></radialGradient>'
b+=heading("Topladığım büyüler",600,92)
bw=700;bh=bw*760/1100;bx,by=20,372
b+=f'<ellipse cx="370" cy="560" rx="380" ry="250" fill="url(#cg)"/><ellipse cx="370" cy="764" rx="300" ry="22" fill="#000" opacity=".55"/>'
b+=image(Image.open("img/open.png").resize((1000,691),Image.LANCZOS),bx,by,bw,bh,86)
b+=f'<path d="M210 610L60 170H680L530 610Z" fill="url(#isk)" style="animation:pulse 4s ease-in-out infinite"/><ellipse cx="370" cy="606" rx="190" ry="46" fill="url(#gg)" opacity=".9"/>'
b+=f'<g transform="translate(370 604)scale(1 .24)">'+spin(glowring(170)+runering(154,34,18,31,GOLD,.9,2.4)+f'<path d="{poly(140,8,3)}" fill="none" stroke="{GOLD2}" stroke-width="2"/>',30)+"</g>"
# turnuva ağacı
X=[96+i*78.3 for i in range(8)];y1,y2,y3,y4=486,402,324,250
win=[2,5,2] # kazananlar: 1. maç->... yol
EM=["M0 -9L3 -2H10L4 2L6 9L0 5L-6 9L-4 2L-10 -2H-3Z","M-9 7L0 -10L9 7Z","M0 -10L9 0L0 10L-9 0Z","M-8 -8L8 8M8 -8L-8 8","M0 -10V10M-10 0H10","M-9 4Q0 -14 9 4M-9 9H9","M-9 -7H9L0 10Z","M-9 0A9 9 0 1 0 9 0A9 9 0 1 0 -9 0"]
CL=["#d86a5c","#5fa7d8","#7ad69a","#c98be0","#e0b050","#5ed6c4","#e07fa6","#9fb3c8"]
ln=lambda d,cl="ln",ex="":f'<path d="{d}" fill="none" class="{cl}" {ex}/>'
css+='.ln{stroke:#ffe2a6;stroke-width:2.4;opacity:.45}.wn{stroke:#fff3cf;stroke-width:4.5;stroke-linecap:round;stroke-dasharray:240;animation:ak 8s ease-in-out infinite}'
css+='@keyframes ak{0%{stroke-dashoffset:240;opacity:1}100%{stroke-dashoffset:240}}'
for r,(a,bb) in enumerate(((8,22),(30,42),(50,60))): css+=f'@keyframes ak{r}{{0%,{a}%{{stroke-dashoffset:240}}{bb}%,94%{{stroke-dashoffset:0;opacity:1}}98%,to{{stroke-dashoffset:0;opacity:0}}}}.w{r}{{animation-name:ak{r}}}'
css+='@keyframes kupa{0%,58%{opacity:.25;transform:scale(.86)}64%{opacity:1;transform:scale(1.18)}70%,94%{opacity:1;transform:scale(1)}to{opacity:.25;transform:scale(.86)}}@keyframes isin{0%,60%{opacity:0}68%,92%{opacity:1}to{opacity:0}}'
M1=[(X[2*i]+X[2*i+1])/2 for i in range(4)];M2=[(M1[0]+M1[1])/2,(M1[2]+M1[3])/2];M3=(M2[0]+M2[1])/2
for i in range(8): b+=ln(f"M{f1(X[i])} {y1-22}V{y2+22}H{f1(M1[i//2])}V{y2}")
for i in range(4): b+=ln(f"M{f1(M1[i])} {y2}V{y3+20}H{f1(M2[i//2])}V{y3}")
for i in range(2): b+=ln(f"M{f1(M2[i])} {y3}V{y4+34}H{f1(M3)}V{y4+10}")
for i in(1,2,5,6): b+=ln(f"M{f1(X[i])} {y1-22}V{y2+22}H{f1(M1[i//2])}V{y2}","wn w0")
for i in(1,2): b+=ln(f"M{f1(M1[i])} {y2}V{y3+20}H{f1(M2[i//2])}V{y3}","wn w1")
b+=ln(f"M{f1(M2[0])} {y3}V{y4+34}H{f1(M3)}V{y4+10}","wn w2")
for x,y in[(m,y2) for m in M1]+[(m,y3) for m in M2]: b+=f'<circle cx="{f1(x)}" cy="{y}" r="17" fill="url(#gg)"/><path transform="translate({f1(x)} {y})" d="M0 -8L8 0L0 8L-8 0Z" fill="{GOLD2}"/>'
for i,x in enumerate(X): b+=f'<g transform="translate({f1(x)} {y1})"><circle r="34" fill="url(#gg)" opacity=".5"/><path d="M-20 -22H20V2C20 14 10 22 0 27C-10 22 -20 14 -20 2Z" fill="#101a26" stroke="{CL[i]}" stroke-width="3"/><path d="{EM[i]}" fill="{CL[i] if i not in(3,4) else "none"}" stroke="{CL[i]}" stroke-width="{3 if i in(3,4) else 0}"/></g>'
b+=f'<g transform="translate({f1(M3)} {y4-34})"><g style="animation:isin 8s infinite">'+spin("".join(f'<path transform="rotate({a})" d="M-7 -44L0 -104L7 -44Z" fill="#ffe7ad" opacity=".5"/>' for a in range(0,360,30)),20)+f'<circle r="100" fill="url(#gg)"/></g><g class="c" style="animation:kupa 8s infinite"><path d="M-26 -34H26C26 -4 16 10 5 14V26H18V36H-18V26H-5V14C-16 10 -26 -4 -26 -34Z" fill="url(#gold)" stroke="#6b4316" stroke-width="2"/><path d="M-26 -27H-42C-42 -8 -34 2 -20 2M26 -27H42C42 -8 34 2 20 2" fill="none" stroke="{GOLD}" stroke-width="5"/><path d="M0 -26L4 -17H13L6 -11L8 -2L0 -7L-8 -2L-6 -11L-13 -17H-4Z" fill="#8a5a20"/></g></g>'
b+=motes(26,120,420,620,620,77,dy=(-300,-120),r=(4,11))
# yazı
tx=752;b+=text("Lobi",tx-4,304,132,"url(#gold)",GO)+text("Turnuva çağırma büyüsü",tx,360,44,TEAL,GOM)
y=420
for l in wrap("E-spor ve halı saha turnuvalarını yöneten masaüstü uygulaması. Takipçiler canlı skoru telefondan izliyor.",36,410): b+=text(l,tx,y,36,INK);y+=45
y+=12;b+=f'<path d="M{tx} {y-14}H{tx+400}" stroke="{GOLDD}" stroke-width="1.6"/><path d="M{tx+200} {y-22}L{tx+208} {y-14}L{tx+200} {y-6}L{tx+192} {y-14}Z" fill="{GOLD}"/>';y+=32
for l in("C#, .NET 10, DevExpress","EF Core, SQLite, Gemini API"): b+=text(l,tx,y,33,GOLD);y+=42
svg("4-lobi",W,H,b,css,defs,"Lobi")
