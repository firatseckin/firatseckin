#version 300 es
#define AA 1
precision highp float; uniform vec2 R; uniform float T; out vec4 O;
float h1(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float n2(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*f*(f*(f*6.-15.)+10.);return mix(mix(h1(i),h1(i+vec2(1,0)),f.x),mix(h1(i+vec2(0,1)),h1(i+vec2(1,1)),f.x),f.y);}
const mat2 M=mat2(.8,.6,-.6,.8);
float fbm(vec2 p,int o){float a=.5,s=0.;for(int i=0;i<o;i++){s+=a*n2(p);p=M*p*2.03;a*=.5;}return s;}
float ridge(vec2 p,int o){float a=.55,s=0.,w=1.;for(int i=0;i<o;i++){float n=1.-abs(2.*n2(p)-1.);n*=n;s+=a*n*w;w=clamp(n*1.5,0.,1.);p=M*p*2.07+3.1;a*=.5;}return s;}
const vec3 CA=vec3(3.15,0.,12.4);      // kale
float H(vec2 p,int o){
  float ax=abs(p.x-.5*sin(p.y*.23)); float v=smoothstep(.9+p.y*.055,5.2+p.y*.12,ax);
  float far=smoothstep(17.,27.,p.y);
  float h=-.16+v*(1.0+3.1*ridge(p*.23+vec2(4.7,1.3),o))+far*(1.2+4.2*ridge(p*.16+vec2(9.2,2.),o))*(.55+.45*smoothstep(.0,7.,abs(p.x-1.)));
  float d=length((p-CA.xz)*vec2(1.,.9)); float crag=1.72*pow(smoothstep(2.1,.62,d),1.25);float tx=smoothstep(.55,1.1,d);crag+=tx*(.75*(ridge(p*1.5+3.,max(o-3,3))-.55))*smoothstep(2.1,1.2,d); h=max(h,crag*smoothstep(2.2,1.9,d)-.2*smoothstep(1.7,2.2,d));
  return h;}
float cyl(vec3 p,float r,float h){vec2 d=vec2(length(p.xz)-r,abs(p.y-h*.5)-h*.5);return min(max(d.x,d.y),0.)+length(max(d,0.));}
float cone(vec3 p,float r,float h){vec2 q=vec2(length(p.xz),p.y);vec2 n=normalize(vec2(h,r));return max(dot(q-vec2(0.,h),n),-q.y);}
float box(vec3 p,vec3 b){vec3 d=abs(p)-b;return length(max(d,0.))+min(max(d.x,max(d.y,d.z)),0.);}
float tower(vec3 p,float r,float h,float c){float d=cyl(p,r,h);d=min(d,cyl(p-vec3(0,h-.05,0),r*1.22,.07));return min(d,cone(p-vec3(0,h+.02,0),r*1.32,c));}
float castle(vec3 p){p-=CA+vec3(0,1.62,0);if(length(p-vec3(0,.7,0))>1.9)return length(p-vec3(0,.7,0))-1.7;
  float d=box(p-vec3(0,.2,0),vec3(.62,.3,.3));
  d=min(d,tower(p-vec3(-.1,.2,.1),.17,1.15,.62));d=min(d,tower(p-vec3(.23,.2,.02),.12,.85,.45));
  d=min(d,tower(p-vec3(-.62,-.2,-.2),.13,.82,.36));d=min(d,tower(p-vec3(.62,-.2,-.2),.14,.72,.38));
  d=min(d,tower(p-vec3(-.38,.2,-.28),.08,.52,.3));d=min(d,tower(p-vec3(.42,.2,.25),.09,.78,.36));d=min(d,tower(p-vec3(.0,.2,-.3),.06,.4,.22));
  
  return d*.8;}
vec3 PC;                                  // büyü çemberinin yönü
vec3 sky(vec3 rd,bool st){
  float y=max(rd.y,0.);vec3 c=mix(vec3(.045,.105,.15),vec3(.012,.022,.045),smoothstep(0.,.55,y));
  c+=vec3(.03,.10,.115)*exp(-y*9.);
  vec2 q=rd.xy/(rd.z+.35);
  float neb=fbm(q*2.2+vec2(3.,1.),6);c+=vec3(.045,.035,.085)*smoothstep(.45,.85,neb)*smoothstep(.02,.4,y);
  // kuzey ışığı
  for(int k=0;k<3;k++){float fk=float(k);float x=q.x*1.5+fk*1.7;float base=.10+.10*fk+.10*sin(x*1.3+fk*2.1)+.09*(fbm(vec2(x*1.4,fk*7.),4)-.5);
    float up=(q.y-base);float ray=.35+.65*n2(vec2(x*15.+3.*n2(vec2(x*3.,fk)),fk*3.));ray*=.5+.7*n2(vec2(x*47.,fk+9.));
    float a=smoothstep(-.02,.02,up)*exp(-max(up,0.)*(6.8-ray*2.6))*ray;float ed=smoothstep(.1,.75,abs(q.x)); 
    c+=a*(.22+.78*ed)*mix(vec3(.10,.62,.50),vec3(.30,.22,.62),smoothstep(.04,.42,up))*(.62-.13*fk);}
  float g=max(dot(rd,PC),0.);c+=vec3(1.,.72,.36)*(.09*pow(g,22.)+.14*pow(g,120.));
  if(st){vec2 s=q*190.;vec2 id=floor(s);float r=h1(id);vec2 o=vec2(h1(id+7.1),h1(id+3.3))-.5;float d=length(fract(s)-.5-o*.6);
    c+=step(.955,r)*smoothstep(.20,.0,d)*(.10+.9*h1(id+1.7))*mix(vec3(.7,.85,1.),vec3(1.,.85,.65),h1(id+9.))*smoothstep(.03,.16,y);
    s=q*340.;id=floor(s);r=h1(id+31.);d=length(fract(s)-.5);c+=step(.97,r)*smoothstep(.4,.0,d)*.28*vec3(.7,.85,1.)*smoothstep(.05,.3,y);}
  return c;}
vec3 fogc(vec3 rd){float g=max(dot(normalize(rd*vec3(1.,.6,1.)),normalize(PC*vec3(1.,.3,1.))),0.);return vec3(.022,.066,.092)+vec3(.17,.115,.055)*pow(g,26.)+vec3(.0,.035,.035)*(1.-g);}
float march(vec3 ro,vec3 rd,float tm,out int id,int o,int steps){float t=.05;id=0;for(int i=0;i<steps;i++){vec3 p=ro+rd*t;float d=p.y-H(p.xz,o);float c=castle(p);if(min(d,c)<.0012*t){id=c<d?2:1;return t;}t+=min(d*.42,c)+.0006*t;if(t>tm||p.y>9.)break;}return -1.;}
vec3 nor(vec3 p,float t){float e=.0016*t+.002;float h=H(p.xz,9);return normalize(vec3(h-H(p.xz+vec2(e,0),9),e,h-H(p.xz+vec2(0,e),9)));}
vec3 nc(vec3 p){vec2 e=vec2(.004,0);return normalize(vec3(castle(p+e.xyy)-castle(p-e.xyy),castle(p+e.yxy)-castle(p-e.yxy),castle(p+e.yyx)-castle(p-e.yyx)));}
vec3 LM;
vec3 shadeP(vec3 p,vec3 rd,float t,int id){
  vec3 n=id==2?nc(p):nor(p,t);vec3 Lg=normalize(vec3(-.1,.5,1.));vec3 a;
  if(id==1){float sl=n.y;float hN=fbm(p.xz*6.,5);a=mix(vec3(.085,.10,.125),vec3(.16,.17,.19),hN);
    float fo=smoothstep(.55,.8,sl+.25*(hN-.5))*smoothstep(2.1,.9,p.y);a=mix(a,vec3(.028,.060,.052)*(.6+.9*n2(p.xz*60.)),fo);
    float sn=smoothstep(.52,.78,sl+.35*(hN-.5))*smoothstep(1.7,2.7,p.y+.7*hN);a=mix(a,vec3(.62,.72,.84),sn);}
  else a=vec3(.20,.19,.21)*(.75+.5*n2(p.xy*40.));
  float mo=max(dot(n,LM),0.);int k;if(mo>0.){float s=march(p+n*.02,LM,8.,k,5,60);if(s>0.)mo*=.12;}
  vec3 c=a*(mo*vec3(1.05,1.45,1.9)*.80+max(dot(n,Lg),0.)*vec3(1.7,1.,.4)*.62+(.5+.5*n.y)*vec3(.06,.14,.18)*.9);
  c+=a*pow(1.-max(dot(n,-rd),0.),3.)*vec3(1.2,.85,.45)*max(dot(n,Lg)+.35,0.)*1.2;
  if(id==2){vec3 q=p-CA-vec3(0,1.62,0);float w=smoothstep(.55,.62,abs(fract(q.y*7.)-.5)*2.)*0.;vec2 g=vec2(atan(q.x,q.z)*0.+q.x*17.,q.y*8.5);vec2 gi=floor(g);vec2 gf=abs(fract(g)-.5);
    float on=step(.72,h1(gi+4.))*step(gf.x,.17)*step(gf.y,.24)*step(abs(n.y),.3);c+=on*vec3(5.5,2.7,.8)*step(q.y,1.25);}
  return c;}
vec3 fogit(vec3 c,vec3 p,vec3 rd,float t){float f=1.-exp(-pow(t*.050,1.9));float low=exp(-max(p.y,0.)*2.3)*(1.-exp(-t*.11))*(.35+.75*fbm(p.xz*.55+vec2(2.,T),5));f=clamp(f+low*.55,0.,1.);return mix(c,fogc(rd),f);}
vec3 render(vec2 fc){
  vec2 uv=(fc-.5*R)/R.x;uv.y+=.066;vec3 ro=vec3(.1,1.02,-1.5);vec3 rd=normalize(vec3(uv.x*1.18,uv.y*1.18+.045,1.));
  int id;float t=march(ro,rd,46.,id,9,420);float tw=rd.y<0.?-(ro.y)/rd.y:1e5;vec3 c;
  if(t>0.&&t<tw){vec3 p=ro+rd*t;c=fogit(shadeP(p,rd,t,id),p,rd,t);}
  else if(tw<46.){vec3 p=ro+rd*tw;vec2 w=vec2(fbm(p.xz*vec2(3.,9.)+T,4),fbm(p.xz*vec2(3.,9.)+17.+T,4))-.47;w*=smoothstep(26.,3.,tw)*.8+.2;vec3 n=normalize(vec3(w.x*.05,1.,w.y*.10));vec3 rr=reflect(rd,n);rr.y=abs(rr.y);
    int k;float t2=march(p+vec3(0,.01,0),rr,34.,k,7,200);vec3 rc=t2>0.?fogit(shadeP(p+rr*t2,rr,t2+tw,k),p+rr*t2,rr,t2+tw*.5):sky(rr,false);
    float F=.10+.90*pow(1.-max(dot(-rd,n),0.),3.2);c=mix(vec3(.010,.028,.036),rc*1.05,F);
    float g=max(dot(rr,PC),0.);c+=vec3(1.,.74,.38)*pow(g,60.)*.55*F;c=fogit(c,p,rd,tw*.8);}
  else c=sky(rd,true);
  return c;}
void main(){PC=normalize(vec3(0.,.285,1.));LM=normalize(vec3(-.75,.62,-.28));vec3 c=vec3(0);
  for(int i=0;i<AA;i++)for(int j=0;j<AA;j++)c+=render(gl_FragCoord.xy+(vec2(i,j)+.5)/float(AA)-.5);c/=float(AA*AA);
  c=max(c*.43-.003,0.);c=mix(vec3(dot(c,vec3(.3,.55,.15))),c,1.18);c=(c*(2.51*c+.03))/(c*(2.43*c+.59)+.14);c=pow(c,vec3(1./2.2));O=vec4(c,1.);}
