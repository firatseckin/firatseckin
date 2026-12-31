// yıkık avlu: kırık sivri kemerler, ortada ateş
const vec3 FI=vec3(.55,.32,3.4);
float Hh(vec2 p){return .10*fbm(p*.9+5.,6)+.05*ridge(p*2.1,5)-.06;}
float cylz(vec3 p,float r,float h){vec2 d=vec2(length(p.xz)-r,abs(p.y-h*.5)-h*.5);return min(max(d.x,d.y),0.)+length(max(d,0.));}
float arc(vec3 p,float s){ // sivri kemer, açıklık 1.3
  p.x=abs(p.x);float w=.95;vec2 c=vec2(-.55,2.25);float r=length(p.xy-c)-1.5;float a=max(abs(r)-.13,max(c.y-p.y,abs(p.z)-.20));float in2=max(abs(r+.10)-.05,max(c.y-p.y,abs(p.z)-.27));return min(a,in2);}
float wallr(vec3 p){vec3 q=p-vec3(0,0,6.6);float id=clamp(floor(q.x/1.9+.5),-3.,3.);vec3 a=q;a.x-=id*1.9;float d=1e3;
  vec3 c=q;float ic=clamp(floor(c.x/1.9),-4.,3.)+.5;c.x-=ic*1.9;float hc=2.35;d=cylz(c,.17,hc);for(int i=0;i<4;i++){float an=float(i)*1.5708+.785;d=min(d,cylz(c-vec3(cos(an),0,sin(an))*.17,.06,hc));}
  d=min(d,cylz(c,.30,.22));d=min(d,cylz(c-vec3(0,2.2,0),.30,.14));
  d=min(d,arc(a,1.));float up=box(q-vec3(0,4.05,0),vec3(6.6,.55,.17));{vec3 t=a;t.x=abs(t.x);float r=length(t.xy-vec2(-.55,2.25))-1.42;up=max(up,-r);}float fill=box(q-vec3(0,3.0,0),vec3(6.6,.75,.16));{vec3 t=a;t.x=abs(t.x);float r=length(t.xy-vec2(-.55,2.25))-1.45;fill=max(fill,-max(r,2.0-t.y));}d=min(d,min(up,fill));
  float br=2.5+2.2*n2(vec2(q.x*.55+3.7,2.))+.55*n2(vec2(q.x*2.7,9.))+.25*n2(vec2(q.x*8.,4.));br=mix(br,1.1+.9*n2(vec2(q.x*2.2,6.)),smoothstep(.9,0.,abs(q.x-.8)-1.1));d=max(d,q.y-br);
  d+=.028*(n2(p.xy*8.)-.5)+.018*(n2(p.xy*21.)-.5);d+=.018*smoothstep(.04,.0,abs(fract(q.y*3.2)-.5)-.44);return d*.72;}
float rub(vec3 p){float d=1e3;vec2 b=floor(p.xz/.8-.5);for(int i=0;i<2;i++)for(int j=0;j<2;j++){vec2 id=b+vec2(i,j);if(h1(id+4.)<.52||id.y<2.)continue;vec2 c=(id+.5)*.8;if(length(c-FI.xz)<1.)continue;vec3 q=p-vec3(c.x,Hh(c)+.02,c.y);q.xz=rot(h1(id)*6.)*q.xz;q.xy=rot(h1(id+2.)-.5)*q.xy;float s=.08+.15*h1(id+8.);d=min(d,box(q,vec3(s,s*.6,s*.75))-.015);}return d*.8;}
float swd(vec3 p,vec3 o,float a,float l,float s){p-=o;p.xz=rot(a)*p.xz;p.xy=rot(l)*p.xy;p/=s;float d=box(p-vec3(0,.36,0),vec3(.032,.42,.007));d=min(d,box(p-vec3(0,.80,0),vec3(.14,.014,.016)));d=min(d,cap(p,vec3(0,.80,0),vec3(0,1.0,0),.013));d=min(d,length(p-vec3(0,1.02,0))-.028);return d*s;}
float map(vec3 p,out int id){id=1;float d=(p.y-Hh(p.xz))*.65;float w=wallr(p);if(w<d){d=w;id=2;}float r=rub(p);if(r<d){d=r;id=2;}
  float s=swd(p,vec3(-2.5,0.,4.4),.3,.12,1.15);s=min(s,swd(p,vec3(-3.1,0.,5.0),1.0,-.16,1.));s=min(s,swd(p,vec3(2.9,0.,4.7),-.4,-.10,1.2));s=min(s,swd(p,vec3(-1.75,0.,5.3),.1,.2,.95));s=min(s,swd(p,vec3(3.6,0.,4.1),.5,.18,1.05));if(s<d){d=s;id=3;}
  float st=1e3;for(int i=0;i<9;i++){float a=float(i)*.698;vec3 c=vec3(FI.x+.40*cos(a),Hh(FI.xz)+.04,FI.z+.34*sin(a));st=min(st,length((p-c)*vec3(1.,1.25,1.))-.085-.02*h1(vec2(a,2.)));}st=min(st,cap(p,FI+vec3(-.26,-.24,.1),FI+vec3(.22,-.12,-.08),.045));st=min(st,cap(p,FI+vec3(.25,-.25,.08),FI+vec3(-.2,-.10,-.05),.04));if(st*.8<d){d=st*.8;id=4;}return d;}
vec3 sky(vec3 rd){vec2 q=rd.xy/rd.z;float c=fbm(q*2.+fbm(q*3.+2.,5)*1.4+4.,7);vec3 s=mix(vec3(.006,.006,.009),vec3(.050,.016,.016),smoothstep(.35,.8,c));s+=vec3(.16,.012,.007)*exp(-abs(q.y-.02)*5.)*.8;return s;}
vec3 render(vec2 fc){vec2 uv=(fc-.5*R)/R.x;vec3 ro=vec3(0,1.02,-1.2),rd=normalize(vec3(uv.x*1.08,uv.y*1.08+.055,1.));float t=.2;int id;bool hit=false;for(int i=0;i<340;i++){float d=map(ro+rd*t,id);if(d<.0009*t){hit=true;break;}t+=d;if(t>26.)break;}if(!hit)return sky(rd);
  vec3 p=ro+rd*t;map(p,id);vec2 e=vec2(.0013*t+.001,0);int k;vec3 n=normalize(vec3(map(p+e.xyy,k)-map(p-e.xyy,k),map(p+e.yxy,k)-map(p-e.yxy,k),map(p+e.yyx,k)-map(p-e.yyx,k)));
  vec3 a=id==1?vec3(.10,.090,.085)*(.4+1.1*fbm(p.xz*6.,5)):id==2?vec3(.17,.155,.150)*(.4+1.*fbm(p.xy*4.+p.z,6)):id==3?vec3(.24,.23,.24)*(.4+.9*n2(p.xy*22.)):vec3(.12,.10,.09);
  vec3 lp=FI+vec3(0,.22,-.02);vec3 L=lp-p;float ld=length(L);L/=ld;float sh=1.;if(id!=4){float s=.05;for(int i=0;i<44;i++){float d=map(p+n*.015+L*s,k);if(k==4&&s>ld-.75)break;sh=min(sh,9.*d/s);s+=clamp(d,.03,.3);if(s>ld-.45||sh<.02)break;}sh=clamp(sh,0.,1.);}
  float at=2.6/(.25+ld*ld*.62);vec3 fc3=vec3(3.0,.98,.26);vec3 V=-rd,h=normalize(L+V);vec3 c=a*fc3*at*max(dot(n,L),0.)*sh+fc3*at*pow(max(dot(n,h),0.),24.)*(id==3?.5:.03)*sh;
  c+=a*(vec3(.16,.022,.018)*(.5+.5*n.z)*1.0+vec3(.055,.06,.08)*(.5+.5*n.y));float f=1.-exp(-pow(t*.07,2.));return mix(c,vec3(.030,.008,.008),f*.75);}
void main(){vec3 c=vec3(0);for(int i=0;i<AA;i++)for(int j=0;j<AA;j++)c+=render(gl_FragCoord.xy+(vec2(i,j)+.5)/float(AA)-.5);c/=float(AA*AA);O=vec4(tone(c*.42-.002),1.);}
