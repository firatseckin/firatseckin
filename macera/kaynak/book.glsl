#version 300 es
#define AA 1
precision highp float; uniform vec2 R; uniform float T; out vec4 O;
float h1(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float n2(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h1(i),h1(i+vec2(1,0)),f.x),mix(h1(i+vec2(0,1)),h1(i+vec2(1,1)),f.x),f.y);}
float fbm(vec2 p){float a=.5,s=0.;for(int i=0;i<6;i++){s+=a*n2(p);p=mat2(.8,.6,-.6,.8)*p*2.03;a*=.5;}return s;}
float rb(vec3 p,vec3 b,float r){vec3 d=abs(p)-b+r;return length(max(d,0.))+min(max(d.x,max(d.y,d.z)),0.)-r;}
mat3 rx(float a){float c=cos(a),s=sin(a);return mat3(1,0,0,0,c,-s,0,s,c);} mat3 ry(float a){float c=cos(a),s=sin(a);return mat3(c,0,s,0,1,0,-s,0,c);}
// malzeme: 1 deri 2 sayfa 3 altın
vec2 mn(vec2 a,vec2 b){return a.x<b.x?a:b;}
float cover(vec2 q){ // kapak kabartması
  vec2 a=abs(q);float e=max(a.x-.60,a.y-.86);float l=smoothstep(.012,.0,abs(e))*.012;l+=smoothstep(.008,.0,abs(e+.05))*.008;return l;}
vec2 map(vec3 p){
  vec3 q=p;vec2 d=vec2(1e3,0);
  float lea=.004*(fbm(q.xy*9.)-.5)+.0010*n2(q.xy*55.);
  float fr=rb(q-vec3(0,0,.205),vec3(.75,1.03,.035),.03)-lea; d=mn(d,vec2(fr,1.));
  d=mn(d,vec2(rb(q+vec3(0,0,.205),vec3(.75,1.03,.035),.03),1.));
  float pg=rb(q-vec3(.015,0,0),vec3(.70,.975,.18),.01)-.004*sin(q.z*190.)*step(.66,max(abs(q.x)-.02,abs(q.y)-.29));d=mn(d,vec2(pg,2.));
  vec3 s=q-vec3(-.70,0,0);float sp=length(vec2(s.x*1.35,s.z))-.235;sp=max(sp,abs(s.y)-1.03);sp=max(sp,s.x-.02);sp-=.018*smoothstep(.05,.02,abs(abs(mod(s.y+.3,.6)-.3)-.0));d=mn(d,vec2(sp*.8,1.));
  // altın köşelikler
  vec3 c=vec3(abs(q.x-.0)-.60,abs(q.y)-.88,q.z-.222);float cr=max(rb(c,vec3(.165,.165,.034),.015),-(c.x+c.y+.02+.03*sin(atan(c.y,c.x)*6.)));d=mn(d,vec2(cr,3.));
  float st=length(vec3(abs(q.x)-.66,abs(q.y)-.94,(q.z-.255)))-.035;d=mn(d,vec2(st,3.));
  // toka
  d=mn(d,vec2(rb(q-vec3(.74,0,0.),vec3(.06,.11,.27),.03),3.));d=mn(d,vec2(rb(q-vec3(.62,0,.245),vec3(.16,.055,.02),.015),3.));
  // orta madalyon çemberi
  float r=length(q.xy);d=mn(d,vec2(max(abs(r-.50)-.022,abs(q.z-.24)-.018)-.006,3.));
  return d;}
vec3 nor(vec3 p){vec2 e=vec2(.0016,0);return normalize(vec3(map(p+e.xyy).x-map(p-e.xyy).x,map(p+e.yxy).x-map(p-e.yxy).x,map(p+e.yyx).x-map(p-e.yyx).x));}
vec4 shot(vec2 fc){vec2 uv=(fc-.5*R)/R.y;mat3 m=ry(YAW)*rx(PIT);vec3 ro=vec3(0,0,7.),rd=normalize(vec3(uv*2.62,-7.));ro=ro*m;rd=rd*m;ro=ro;
  float t=5.;vec2 h;bool hit=false;for(int i=0;i<140;i++){h=map(ro+rd*t);if(h.x<.0006){hit=true;break;}t+=h.x*.7;if(t>10.)break;}
  if(!hit)return vec4(0);vec3 p=ro+rd*t,n=nor(p);vec3 L=normalize(vec3(-.5,.75,.75))*m,L2=normalize(vec3(.9,.1,.25))*m,V=-rd;
  float sh=1.;{float s=.03;for(int i=0;i<30;i++){float d=map(p+n*.01+L*s).x;sh=min(sh,9.*d/s);s+=clamp(d,.02,.12);if(s>1.5)break;}sh=clamp(sh,0.,1.);}
  float ao=clamp(map(p+n*.06).x/.06,.0,1.)*.6+.4;float df=max(dot(n,L),0.)*sh,rm=max(dot(n,L2),0.);vec3 H=normalize(L+V);float sp=max(dot(n,H),0.);
  vec3 c;if(h.y<1.5){float g=fbm(p.xy*6.+3.);vec3 a=COL*(.55+.75*g);a*=.8+.3*n2(p.xy*60.);float w=smoothstep(.62,.75,abs(p.x))+smoothstep(.9,1.03,abs(p.y));a=mix(a,COL*1.9+.03,.25*w*g);
     float e=max(abs(p.x)-.60,abs(p.y)-.86);float ln=max(smoothstep(.010,.004,abs(e+.06)),smoothstep(.006,.002,abs(e+.085)))*step(.2,p.z);
     c=a*(df*1.5+.22*ao)+pow(sp,28.)*.16*sh+a*rm*vec3(.35,1.1,1.)*.9;c=mix(c,vec3(1.,.70,.32)*(df*1.1+.22+pow(sp,30.)*1.2*sh),ln*.85);
     float r=length(p.xy);if(p.z>.2&&r<.5)c*=mix(.32,1.,smoothstep(.40,.5,r));}
  else if(h.y<2.5){float l=.75+.25*sin(p.z*190.);c=vec3(.80,.68,.46)*l*(df*1.1+.25*ao)+vec3(.8,.68,.46)*rm*vec3(.2,.7,.65)*.6;}
  else{vec3 a=vec3(1.,.56,.17);float w=fbm(p.xy*14.);c=a*(df*.8+.13*ao)*(.6+.6*w)+a*pow(sp,40.)*2.2*sh+a*pow(sp,8.)*.35*sh+vec3(.5,.95,.8)*pow(rm,3.)*.7;}
  c*=.40;c=max(c-.004,0.);c=(c*(2.51*c+.03))/(c*(2.43*c+.59)+.14);return vec4(pow(c,vec3(1./2.2)),1.);}
void main(){vec4 s=vec4(0);for(int i=0;i<AA;i++)for(int j=0;j<AA;j++){vec4 q=shot(gl_FragCoord.xy+(vec2(i,j)+.5)/float(AA)-.5);s+=vec4(q.rgb*q.a,q.a);}s/=float(AA*AA);O=vec4(s.a>0.?s.rgb/s.a:vec3(0),s.a);}
