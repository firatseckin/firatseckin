// zırhlı nöbetçi: kapalı miğfer, yırtık pelerin, parçalanmış sancak. T: 0..1 döngü
#ifndef MODE
#define MODE 0
#endif
const float TAU=6.2831853;
float gT;vec3 gP;
float ell(vec3 p,vec3 r){float k=length(p/r);return k*(k-1.)/max(length(p/(r*r)),1e-4);}
float cape(vec3 p){ // sırttan yere, rüzgârla sağa
  float v=clamp((1.62-p.y)/1.62,0.,1.);float w=TAU*gT;vec3 q=p;float bl=v*v;q.x-=bl*(.30+.06*sin(w))+.05*bl*sin(q.y*4.+w);
  float hw=.27+.34*v;float an=q.x*13.;float fold=(.045*sin(an+2.*sin(q.y*2.+1.)+w)+.028*sin(an*2.1-q.y*5.-w))*smoothstep(.02,.6,v);
  float z0=.17+.30*v+.05*sin(w+q.y*3.)*v-.35*q.x*q.x*(1.-v)*2.;float d=abs(q.z-z0-fold)-.012;
  float edge=1.60-1.02*step(0.,1.)*1.36-.0;float hem=.13+.17*n2(vec2(q.x*7.,3.))+.16*n2(vec2(q.x*19.,8.))+.10*abs(sin(q.x*9.));
  d=max(d,abs(q.x)-hw-.03*n2(vec2(q.y*9.,2.)));d=max(d,hem-q.y);d=max(d,q.y-1.60);
  float ho=n2(q.xy*vec2(8.,5.)+20.);if(v>.45)d=max(d,(.13-ho)*.10);
  return d*.45;}
float banner(vec3 p){vec3 q=p-vec3(-.52,2.62,.05);float w=TAU*gT;float u=q.x;float s=clamp(u/1.35,0.,1.);
  float dy=.16*s*s*-1.+.075*s*sin(u*5.-w)+.03*s*sin(u*11.-2.*w);float z=s*(.17*sin(u*4.2-w+q.y*1.7)+.07*sin(u*9.+q.y*3.-2.*w));
  float yy=q.y-dy;float d=abs(q.z-z)-.007;float L=1.12+.22*n2(vec2(yy*8.,1.))+.24*n2(vec2(yy*23.,5.))-.42*exp(-pow((yy+.30)/.09,2.))-.25*exp(-pow((yy+.52)/.05,2.));
  d=max(d,max(-u,u-L));d=max(d,max(yy-.02,-.62-yy+.10*s*n2(vec2(u*9.,2.))+.10*n2(vec2(u*21.,7.))));float ho=n2(vec2(u*6.,yy*9.)+31.);d=max(d,(.17-ho)*.09*step(.25,s));return d*.42;}
float armor(vec3 p,out float m){m=1.;float ax=abs(p.x);vec3 q=vec3(ax,p.yz);
  float d=ell(p-vec3(0,1.33,0),vec3(.235,.30,.17));d=smin(d,ell(p-vec3(0,1.02,0),vec3(.18,.17,.14)),.05);
  // etek zırhı
  {float k=length(p.xz*vec2(1.,1.25));float r=.205+(.98-p.y)*.30;float e=abs(k-r)-.012+.010*smoothstep(.02,.0,abs(mod(p.y,.085)-.042));e=max(e,abs(p.y-.84)-.15);d=min(d,e*.8);}
  // bacak
  {vec3 a=q-vec3(.115,0,0);float l=cap(a,vec3(0,.86,0),vec3(.02,.50,-.02),.088);l=smin(l,cap(a,vec3(.02,.46,-.02),vec3(.03,.10,.02),.070),.03);l=min(l,ell(a-vec3(.02,.49,-.05),vec3(.082,.085,.085)));l=min(l,ell(a-vec3(.035,.045,-.07),vec3(.07,.06,.15)));d=min(d,l);}
  // omuzluk: geniş, katlı, dikenli
  for(int i=0;i<4;i++){float f=float(i);vec3 s=q-vec3(.300+f*.030,1.545-f*.074,0);float o=ell(s,vec3(.200-f*.013,.130-f*.006,.190-f*.010));o=max(o,-(s.y+.022));o=max(o,-ell(s,vec3(.186-f*.013,.116,.176-f*.010)));d=min(d,o);}
  {for(int i=0;i<3;i++){float f=float(i);vec3 a=vec3(.27+.085*f,1.655-.040*f*f*.6,.02);vec3 b=a+vec3(.035+.045*f,.155-.030*f,.01);vec3 w=q-a,v=b-a;float hh=clamp(dot(w,v)/dot(v,v),0.,1.);d=min(d,length(w-v*hh)-.026*(1.-hh*.93));}}
  // kollar: sol kol sancağı tutar, sağ kol kılıç kabzasında
  {float a=cap(p,vec3(-.32,1.45,0),vec3(-.47,1.20,-.05),.068);a=min(a,cap(p,vec3(-.47,1.20,-.05),vec3(-.53,1.40,-.20),.058));a=min(a,ell(p-vec3(-.53,1.42,-.20),vec3(.062,.07,.065)));a=min(a,ell(p-vec3(-.48,1.19,-.03),vec3(.078)));
   a=min(a,cap(p,vec3(.32,1.45,0),vec3(.42,1.14,.02),.068));a=min(a,cap(p,vec3(.42,1.14,.02),vec3(.36,.92,-.15),.057));a=min(a,ell(p-vec3(.36,.90,-.16),vec3(.065,.06,.06)));a=min(a,ell(p-vec3(.425,1.13,.03),vec3(.078)));d=min(d,a);}
  d=min(d,cap(p,vec3(0,1.56,0),vec3(0,1.68,-.01),.085));
  // miğfer: tepesi basık, haç yarıklı
  {vec3 h=p-vec3(0,1.765,-.03);h.zy=rot(.13)*h.zy;float k=length(h.xz*vec2(1.10,.86));float up=max(0.,h.y+.02);float f=k-(.132-up*up*1.9-.012*smoothstep(-.04,-.2,h.y));float e=max(f*.8,-h.y-.17);e=max(e,h.y-.235);
   e=smin(e,length(vec3(h.x,h.y-.215,h.z))-.018,.02);float cr=max(abs(h.x)-.011,max(k-(.150-up*up*1.9),-h.y+.02));cr=max(cr,h.y-.25);e=min(e,cr*.8);
   float ri=max(abs(k-.137)-.010,abs(h.y+.005)-.014);e=min(e,ri);
   if(h.z<0.){float sl=max(abs(h.y-.030)-.0105,ax-.098);e=max(e,-sl);float br=length(vec2(mod(ax-.030,.022)-.011,mod(h.y+.12,.030)-.015))-.0052;if(ax>.028&&ax<.075&&h.y<-.04&&h.y>-.145)e=max(e,-br);e=min(e,max(max(abs(h.x)-.010,k-.150),h.y-.02));}
   d=min(d,e);
   float av=max(abs(length(p.xz-vec2(0,.0))-(.125+(1.66-p.y)*.62))-.014,abs(p.y-1.595)-.075);d=min(d,av*.8);}
  // kemer + kılıç
  {float b=max(abs(length(p.xz*vec2(1.,1.25))-.195)-.016,abs(p.y-.985)-.026);d=min(d,b);
   vec3 s=p-vec3(.33,.90,-.05);s.xy=rot(-.20)*s.xy;s.zy=rot(.42)*s.zy;float w=box(s-vec3(0,-.42,0),vec3(.030,.44,.010));w=min(w,box(s-vec3(0,.03,0),vec3(.13,.014,.016)));w=min(w,cap(s,vec3(0,.03,0),vec3(0,.20,0),.015));w=min(w,length(s-vec3(0,.225,0))-.030);d=min(d,w);}
  return d;}
float map(vec3 p,out int id){id=1;float m;float d=armor(p,m)*.8;float c=cape(p);if(c<d){d=c;id=2;}
  #if MODE==0
  float s=cap(p,vec3(-.52,.0,-.20+.0),vec3(-.52,2.78,.05-.25+.2),.016);s=min(s,max(length(vec3((p.x+.52)*1.,0,p.z-.05))-.035*clamp((3.02-p.y)/.22,0.,1.),abs(p.y-2.90)-.12));s=min(s,length(p-vec3(-.52,2.77,.05))-.028);if(s<d){d=s;id=3;}
  float b=banner(p);if(b<d){d=b;id=4;}
  #endif
  return d;}
vec4 shot(vec2 fc){vec2 uv=(fc-.5*R)/R.y;gT=T;vec3 ro=vec3(0,1.5,-9.),rd=normalize(vec3(uv*ZOOM,9.));ro.y=YC;ro.x=XC;float a=ANG;ro.xz=rot(a)*ro.xz;rd.xz=rot(a)*rd.xz;
  float t=6.;int id=0;bool hit=false;for(int i=0;i<320;i++){vec3 p=ro+rd*t;float d=map(p,id);if(d<.0009){hit=true;break;}t+=d;if(t>12.)break;}if(!hit)return vec4(0);
  vec3 p=ro+rd*t;map(p,id);vec2 e=vec2(.0016,0);int k;vec3 n=normalize(vec3(map(p+e.xyy,k)-map(p-e.xyy,k),map(p+e.yxy,k)-map(p-e.yxy,k),map(p+e.yyx,k)-map(p-e.yyx,k)));vec3 V=-rd;
  vec3 a_;float gl;if(id==1){float ru=fbm(p.xy*9.+p.z*5.,5);a_=mix(vec3(.095,.096,.105),vec3(.070,.034,.024),smoothstep(.52,.72,ru))*(.6+.8*n2(p.xy*40.+p.z*30.));gl=1.;}else if(id==2){a_=vec3(.034,.028,.030)*(.7+.6*n2(p.xy*60.));gl=.05;}else if(id==3){a_=vec3(.06,.045,.035);gl=.25;}else{a_=vec3(.10,.010,.010)*(.35+.95*fbm(p.xy*vec2(7.,5.),5));gl=.04;}
  vec3 c=vec3(0);vec3 Ls[4];vec3 Lc[4];LIGHTS
  for(int i=0;i<4;i++){vec3 L=normalize(Ls[i]);float sh=1.;float s=.04;for(int j=0;j<22;j++){float d=map(p+n*.012+L*s,k);sh=min(sh,8.*d/s);s+=clamp(d,.03,.2);if(sh<.02||s>2.)break;}sh=clamp(sh,0.,1.);if(id==4)sh=max(sh,.25);
    float df=max(dot(n,L),0.);if(id==4)df=pow(max(df,.42*max(dot(-n,L),0.)),1.5);vec3 h=normalize(L+V);c+=Lc[i]*(a_*df*1.3+gl*.35*pow(max(dot(n,h),0.),34.)+gl*.05*pow(max(dot(n,h),0.),6.))*sh;c+=Lc[i]*pow(1.-max(dot(n,V),0.),4.)*max(dot(n,L)+.25,0.)*sh*(.05+.13*gl);}
  c+=a_*AMB;
  #ifdef EYE
  {vec3 h=p-vec3(0,1.80,-.02);float g=exp(-pow((abs(h.x)-.046)/.018,2.)-pow((h.y-.012)/.012,2.))*step(h.z,-.02);c+=vec3(3.2,.22,.08)*g*EYE;}
  #endif
  return vec4(tone(c),1.);}
void main(){vec4 s=vec4(0);for(int i=0;i<AA;i++)for(int j=0;j<AA;j++){vec4 q=shot(gl_FragCoord.xy+(vec2(i,j)+.5)/float(AA)-.5);s+=vec4(q.rgb*q.a,q.a);}s/=float(AA*AA);O=vec4(s.a>0.?s.rgb/s.a:vec3(0),s.a);}
