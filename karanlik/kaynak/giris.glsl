const vec3 MO=vec3(0.,.232,1.);const vec3 CA=vec3(0.,.42,13.2);
float H(vec2 p,int o){float h=.16*fbm(p*.5+3.,o)+.10*fbm(p*1.7,o)-.05;h+=.55*smoothstep(6.5,12.5,p.y)*exp(-p.x*p.x*.02);h+=.035*ridge(p*2.4,o-1);
  h+=smoothstep(5.,13.,abs(p.x))*(.4+2.2*ridge(p*.17+vec2(2.,7.),o))*smoothstep(5.,16.,p.y);h+=smoothstep(24.,34.,p.y)*2.6*ridge(p*.13+4.,o)*smoothstep(1.,7.,abs(p.x));return h;}
float pyr(vec3 p,float r,float h){p.xz=abs(p.xz);float m=max(p.x,p.z);vec2 n=normalize(vec2(h,r));return max(dot(vec2(m,p.y-h),n),-p.y);}
float tow(vec3 p,float w,float h,float s){vec3 q=p;float d=box(p-vec3(0,h*.5,0),vec3(w,h*.5,w));vec2 a=abs(p.xz)-w;
  d=min(d,box(vec3(a.x,p.y-h*.5,a.y),vec3(.07,h*.5+.02,.07)));d=min(d,pyr(vec3(a.x,p.y-h-.02,a.y),.08,.55));
  for(int i=1;i<4;i++){d=min(d,box(p-vec3(0,h*float(i)/3.6,0),vec3(w+.05,.025,w+.05)));}
  // uzun pencereler
  vec3 b=vec3(abs(p.x)-.17,p.y-h*.70,p.z+w);d=max(d,-box(b,vec3(.075,h*.17,.2)));b=vec3(abs(p.x)-.17,p.y-h*.35,p.z+w);d=max(d,-box(b,vec3(.07,h*.12,.12)));
  if(s>0.){d=min(d,pyr(p-vec3(0,h,0),w*.92,s));vec3 e=p-vec3(0,h,0);float rr=w*.92*(1.-e.y/s);if(e.y>0.&&e.y<s){float cr=length(vec3(abs(e.x)-rr,mod(e.y,.22)-.11,abs(e.z)-rr))-.03;d=min(d,cr);}}
  return d;}
float cath(vec3 p,out float em){em=0.;p-=CA;float bb=length(p-vec3(0,2.4,1.))-5.2;if(bb>.6)return bb;
  float d=box(p-vec3(0,1.25,1.95),vec3(.95,1.25,2.5));                      // nef
  {vec3 q=p-vec3(0,2.5,1.95);vec2 n=normalize(vec2(1.15,.95));float g=max(dot(vec2(abs(q.x),q.y)-vec2(0.,1.15),n),abs(q.z)-2.5);g=max(g,-q.y);d=min(d,g);}
  float lt=tow(p-vec3(-1.35,0,-.55),.46,3.7,2.55);float rt=tow(p-vec3(1.35,0,-.55),.46,3.9,0.);
  float cut=p.y-(3.05+.9*(p.x-1.35)+.55*n2(p.xz*5.)+.35*n2(p.xy*9.+3.));rt=max(rt,cut);d=min(d,min(lt,rt));
  // cephe
  float f=box(p-vec3(0,1.7,-.72),vec3(.9,1.7,.12));{vec2 n=normalize(vec2(1.3,.9));f=min(f,max(max(dot(vec2(abs(p.x),p.y)-vec2(0.,4.5),n),abs(p.z+.72)-.1),3.3-p.y));}
  float rr=length(p.xy-vec2(0,2.62));f=max(f,-max(rr-.50,abs(p.z+.85)-.16));
  float po=max(abs(p.x)-.30,p.y-1.0);po=min(po,length(p.xy-vec2(0.,1.0))-.30);f=max(f,-max(po,abs(p.z+.85)-.22));d=min(d,f);
  float an=atan(p.y-2.62,p.x);float sp=max(max(abs(sin(an*6.))*rr-.016,rr-.5),abs(p.z+.78)-.03);sp=min(sp,max(abs(rr-.25)-.02,abs(p.z+.78)-.03));sp=min(sp,max(abs(rr-.52)-.035,abs(p.z+.84)-.05));d=min(d,sp);
  {vec3 g=p-vec3(0,3.42,-.84);g.x=mod(g.x+.09,.18)-.09;float gl=max(box(g,vec3(.022,.16,.03)),abs(p.x)-.86);gl=min(gl,box(p-vec3(0,3.60,-.85),vec3(.9,.03,.06)));gl=min(gl,box(p-vec3(0,3.24,-.85),vec3(.9,.03,.06)));gl=min(gl,box(p-vec3(0,1.72,-.85),vec3(.9,.035,.07)));d=min(d,gl);
   vec2 b=vec2(abs(p.x),p.y);float ln=clamp((4.55-b.y)/1.3,0.,1.);float ed=abs(b.x-ln*.9);float cr=length(vec3(ed,mod(b.y,.17)-.085,p.z+.74))-.045;if(b.y>3.3&&b.y<4.5)d=min(d,cr);d=min(d,pyr(p-vec3(0,4.45,-.72),.06,.5));d=min(d,max(box(vec3(abs(p.x)-.62,p.y-.85,p.z+.86),vec3(.05,.85,.06)),-1.));
   float av=box(vec3(abs(p.x)-2.2,p.y-.7,p.z-1.3),vec3(.42,.7,1.9));av=max(av,p.y-(.95+.75*n2(p.xz*3.1+7.)));vec3 w=vec3(abs(p.x)-2.2,p.y-.7,p.z+.6);av=max(av,-max(max(abs(w.x)-.15,abs(w.y)-.35),abs(w.z)-.3));d=min(d,av);}
  // payandalar
  vec3 q=p;q.x=abs(q.x)-1.75;float iz=clamp(floor((q.z)/.95+.5),0.,4.);q.z-=iz*.95;float k=box(q-vec3(.12,.85,.35),vec3(.12,.85,.09));k=min(k,pyr(q-vec3(.12,1.7,.35),.12,.6));
  float ar=abs(length(q.xy-vec2(-.05,1.05))-.86)-.05;k=min(k,max(max(ar,abs(q.z-.35)-.06),max(-(q.y-1.05),q.x-.1)));d=min(d,k);
  if(p.z>-.745&&p.z<-.6&&rr<.5)em=1.35;if(p.z>-.67&&p.z<-.55&&po<0.)em=.5;
  d+=.03*(n2(p.xy*7.)-.5)+.02*(n2(p.zy*11.)-.5);return d*.75;}
float sword(vec3 p,float s){p/=s;float w=.034*(1.-.35*clamp(p.y,0.,1.)*0.);float d=box(p-vec3(0,.36,0),vec3(.030,.42,.007));d=max(d,(abs(p.x)*.9+abs(p.z)*2.2-.030)/2.4);d=min(d,box(p-vec3(0,.80,0),vec3(.135,.014,.016)));d=min(d,cap(p,vec3(0,.80,0),vec3(0,1.0,0),.013));d=min(d,length(p-vec3(0,1.02,0))-.028);return d*s;}
float one(vec3 p,vec2 id,float C){float r=h1(id+11.);vec2 c=(id+.5)*C+(vec2(h1(id+3.),h1(id+5.))-.5)*.3;if(r<.42||c.y<.75||c.y>10.8||abs(c.x)<.34+.05*c.y)return 1e3;
  vec3 q=p-vec3(c.x,H(c,4)-.05,c.y);q.xz=rot(h1(id+7.)*6.3)*q.xz;q.xy=rot((h1(id+9.)-.5)*.62)*q.xy;q.zy=rot((h1(id+2.)-.5)*.5)*q.zy;return sword(q,.50+.44*h1(id+21.))*.85;}
float field(vec3 p){const float C=.60;vec2 b=floor(p.xz/C-.5);float d=.17;for(int i=0;i<2;i++)for(int j=0;j<2;j++)d=min(d,one(p,b+vec2(i,j),C));return d;}
float cloud(vec2 q){vec2 w=vec2(fbm(q*1.6+3.,5),fbm(q*1.6+9.2,5));return fbm(q*1.5+w*1.7,7);}
vec3 sky(vec3 rd){vec2 q=rd.xy/rd.z;vec2 m=MO.xy/MO.z;float r=length(q-m);float cl=cloud(q*vec2(1.5,2.5)+vec2(1.3,.4));
  vec3 c=mix(vec3(.016,.015,.018),vec3(.004,.004,.006),smoothstep(0.,.7,q.y));float glow=exp(-r*3.1);c+=vec3(.30,.020,.012)*glow*.5;
  float R0=.222;float disc=smoothstep(R0,R0-.004,r);vec2 u=(q-m)/R0;float cr=fbm(u*2.1+5.,6),c2=ridge(u*3.+1.,5);vec3 mc=vec3(.62,.050,.026)*(.42+.95*smoothstep(.3,.7,cr))*(.45+.85*c2);mc*=.55+.55*sqrt(max(0.,1.-dot(u,u)));
  float band=smoothstep(.50,.72,cl+.16*sin(q.y*9.+q.x*1.5));c=mix(c,mc*1.05,disc*(1.-band*.86));
  float lit=smoothstep(.36,.80,cl);vec3 cc=mix(vec3(.010,.009,.011),vec3(.045,.040,.043),lit)*(1.-.6*disc);cc+=vec3(.40,.030,.016)*lit*pow(glow,1.3);
  c=mix(c,c*.35+cc,smoothstep(.40,.62,cl)*(1.-disc*.55));
  if(T>.5){float L=exp(-length((q-vec2(-.42,.40))*vec2(1.,1.5))*2.6);c+=vec3(.62,.70,.86)*(L*1.5+.07)*(.18+lit*1.2);}
  return c;}
vec3 fogc(vec3 rd){vec2 q=rd.xy/rd.z;float r=length((q-MO.xy)*vec2(1.,.8));vec3 c=vec3(.012,.010,.013)+vec3(.17,.012,.008)*exp(-r*3.4);if(T>.5)c+=vec3(.10,.115,.145)*(.5+exp(-abs(q.x+.4)*2.));return c;}
float map(vec3 p,int o,out int id,out float em){float g=(p.y-H(p.xz,o))*.6;id=1;float d=g;float c=cath(p,em);if(c<d){d=c;id=2;}if(p.y<1.7&&p.z<11.4){float s=field(p);if(s<d){d=s;id=3;}}return d;}
vec3 render(vec2 fc){vec2 uv=(fc-.5*R)/R.x;vec3 ro=vec3(0.,.92,-1.6);vec3 rd=normalize(vec3(uv.x*1.12,uv.y*1.12+.135,1.));float t=.3;int id=0;float em=0.;bool hit=false;
  for(int i=0;i<460;i++){vec3 p=ro+rd*t;float d=map(p,6,id,em);if(d<.0011*t){hit=true;break;}t+=d;if(t>48.||(rd.y>.0&&p.y>9.))break;}
  if(!hit)return sky(rd);
  vec3 p=ro+rd*t;map(p,8,id,em);vec2 e=vec2(.0014*t+.0012,0);int k;float x;vec3 n=normalize(vec3(map(p+e.xyy,8,k,x)-map(p-e.xyy,8,k,x),map(p+e.yxy,8,k,x)-map(p-e.yxy,8,k,x),map(p+e.yyx,8,k,x)-map(p-e.yyx,8,k,x)));
  vec3 L=normalize(vec3(MO.x,MO.y+.12,MO.z));vec3 a;float gl;if(id==1){a=vec3(.055,.050,.050)*(.5+1.1*fbm(p.xz*7.,5));gl=smoothstep(.50,.36,fbm(p.xz*1.3+2.,5));a*=1.-.5*gl;}else if(id==2){a=vec3(.095,.088,.088)*(.45+.95*fbm(p.xy*3.5+p.z,6))*(.75+.4*n2(p.xy*vec2(9.,26.)));gl=.15;}else{a=vec3(.22,.21,.22)*(.4+.9*n2(p.xy*24.));a=mix(a,vec3(.14,.055,.03),smoothstep(.45,.8,n2(p.xy*13.+4.)));gl=.8;}
  float sh=1.;{float s=.05;for(int i=0;i<46;i++){vec3 q=p+n*.015+L*s;float d=map(q,4,k,x);sh=min(sh,7.*d/s);s+=clamp(d,.03,.5);if(sh<.02||s>14.)break;}sh=clamp(sh,0.,1.);}
  float df=max(dot(n,L),0.);vec3 V=-rd,Hh=normalize(L+V);float sp=pow(max(dot(n,Hh),0.),id==3?38.:22.);float fr=pow(1.-max(dot(n,V),0.),3.5);
  vec3 mo=vec3(2.3,.23,.12);vec3 c=a*mo*df*sh*2.4+mo*sp*(.05+.55*gl)*sh+mo*fr*.075*(.4+gl)*sh;
  c+=a*(vec3(.10,.105,.125)*(.45+.55*n.y)+vec3(.12,.11,.11)*max(dot(n,normalize(vec3(-.5,.5,-.6))),0.))*1.15;
  if(id==1){vec3 r=reflect(rd,normalize(n+vec3(0,2.5,0)));c+=sky(r)*gl*.40*(.25+fr*2.);}
  if(id==2&&em>0.)c+=vec3(2.6,.26,.07)*em*(.6+.5*n2(p.xy*30.));
  if(T>.5){vec3 l=normalize(vec3(-.55,.6,.35));float d2=max(dot(n,l),0.);c+=a*vec3(.75,.86,1.05)*(d2*3.4+.45)+vec3(.7,.8,1.)*pow(max(dot(n,normalize(l+V)),0.),30.)*(.1+gl)*.8;}
  float f=1.-exp(-pow(t*.043,2.1));float low=exp(-max(p.y-.1,0.)*2.4)*(1.-exp(-t*.10))*(.25+.95*fbm(p.xz*.6+vec2(1.,3.),5));return mix(c,fogc(rd),clamp(f+low*.5,0.,1.));}
void main(){vec3 c=vec3(0);for(int i=0;i<AA;i++)for(int j=0;j<AA;j++)c+=render(gl_FragCoord.xy+(vec2(i,j)+.5)/float(AA)-.5);c/=float(AA*AA);O=vec4(tone(c*(T>.5?.52:.66)-.0035),1.);}
