#version 300 es
#define AA 1
precision highp float; uniform vec2 R; uniform float T; out vec4 O;
float h1(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float n2(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h1(i),h1(i+vec2(1,0)),f.x),mix(h1(i+vec2(0,1)),h1(i+vec2(1,1)),f.x),f.y);}
float fbm(vec2 p){float a=.5,s=0.;for(int i=0;i<6;i++){s+=a*n2(p);p=mat2(.8,.6,-.6,.8)*p*2.03;a*=.5;}return s;}
float rb(vec3 p,vec3 b,float r){vec3 d=abs(p)-b+r;return length(max(d,0.))+min(max(d.x,max(d.y,d.z)),0.)-r;}
float pg(float x){x=abs(x);return .30*(1.-exp(-x*9.))*exp(-x*.55)+.05*sin(x*2.2);}
vec2 map(vec3 p){vec2 d=vec2(rb(p-vec3(0,-.04,0),vec3(1.62,.035,1.12),.03)-.003*fbm(p.xz*9.),1.);
  float t=pg(p.x);float b=max(max(abs(p.x)-1.5,abs(p.z)-1.03),max(p.y-t,-p.y));if(b*.6<d.x)d=vec2(b*.6,2.);
  vec3 c=vec3(abs(p.x)-1.47,p.y-.0,abs(p.z)-.97);float cr=max(rb(c,vec3(.17,.05,.17),.02),-(c.x+c.z+.03));if(cr<d.x)d=vec2(cr,3.);
  float r=max(abs(p.x-.12-.03*sin(p.z*3.))-.035,max(abs(p.z-.35)-.92,abs(p.y-pg(p.x)-.004)-.006));if(r*.6<d.x)d=vec2(r*.6,4.);return d;}
vec3 nor(vec3 p){vec2 e=vec2(.0016,0);return normalize(vec3(map(p+e.xyy).x-map(p-e.xyy).x,map(p+e.yxy).x-map(p-e.yxy).x,map(p+e.yyx).x-map(p-e.yyx).x));}
vec4 shot(vec2 fc){vec2 uv=(fc-.5*R)/R.x;vec3 ro=vec3(0,3.6,5.2),f=normalize(vec3(0,.08,0.)-ro),r=normalize(cross(f,vec3(0,1,0))),u=cross(r,f);vec3 rd=normalize(f*1.46+uv.x*r+uv.y*u);
  float t=3.;vec2 h;bool hit=false;for(int i=0;i<170;i++){h=map(ro+rd*t);if(h.x<.0006){hit=true;break;}t+=h.x*.7;if(t>11.)break;}if(!hit)return vec4(0);
  vec3 p=ro+rd*t,n=nor(p);vec3 lp=vec3(0,1.25,0.)-p;float ld=length(lp);vec3 L=lp/ld;float at=1.9/(.30+ld*ld*1.15);vec3 L2=normalize(vec3(-.6,.7,.3));
  float sh=1.;float s=.03;for(int i=0;i<30;i++){float d=map(p+n*.012+L*s).x;sh=min(sh,8.*d/s);s+=clamp(d,.02,.1);if(s>ld)break;}sh=clamp(sh,0.,1.);
  float df=max(dot(n,L),0.)*sh*at,d2=max(dot(n,L2),0.);vec3 c,a;vec3 gl=vec3(1.,.74,.38),am=vec3(.10,.22,.24);
  if(h.y<1.5){a=vec3(.10,.05,.22)*(.6+.8*fbm(p.xz*7.));c=a*(df*gl*2.2+d2*vec3(.3,.7,.7)+am);}
  else if(h.y<2.5){a=vec3(.86,.72,.48)*(.80+.32*fbm(p.xz*4.));if(n.y<.55){a*=.45+.35*sin(p.y*230.);}
    else{float ax=abs(p.x);a*=smoothstep(.0,.22,ax)*.6+.4;vec2 g=vec2(ax*26.,(p.z+.0)*13.);float ln=smoothstep(.22,.34,abs(fract(g.y)-.5))<.5?1.:0.;ln=step(abs(fract(g.y)-.5),.15);float wd=step(.22,h1(floor(vec2(ax*17.,g.y))))*step(.25,n2(vec2(ax*90.,g.y*1.0)));float mg=step(.30,ax)*step(ax,1.32)*step(abs(p.z),.80);
      float dia=p.x>0.?step(.50,length(p.xz-vec2(.82,-.28)))*1.:1.;a=mix(a,vec3(.20,.10,.05),ln*wd*mg*.72*dia);
      if(p.x>0.){float q=length(p.xz-vec2(.82,-.28));float o=smoothstep(.014,.006,abs(q-.42))+smoothstep(.012,.005,abs(q-.34));float an=atan(p.z+.28,p.x-.82);o+=step(q,.42)*step(.34,q)*step(.55,sin(an*24.));o+=step(q,.34)*smoothstep(.02,.008,abs(sin(an*3.)*q));a=mix(a,vec3(.45,.13,.08),clamp(o,0.,1.)*.8);}}
    c=a*(df*gl*2.0+d2*vec3(.22,.42,.45)*.5+am*.7);}
  else if(h.y<3.5){a=vec3(1.,.58,.18);vec3 H=normalize(L-rd);c=a*(df*1.5+.12)+a*pow(max(dot(n,H),0.),30.)*2.*at;}
  else c=vec3(.5,.06,.08)*(df*gl*2.+.2);
  c*=.46;c=(c*(2.51*c+.03))/(c*(2.43*c+.59)+.14);return vec4(pow(c,vec3(1./2.2)),1.);}
void main(){vec4 s=vec4(0);for(int i=0;i<AA;i++)for(int j=0;j<AA;j++){vec4 q=shot(gl_FragCoord.xy+(vec2(i,j)+.5)/float(AA)-.5);s+=vec4(q.rgb*q.a,q.a);}s/=float(AA*AA);O=vec4(s.a>0.?s.rgb/s.a:vec3(0),s.a);}
