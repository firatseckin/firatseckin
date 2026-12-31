import sys
from r import src
from glsl import render
from PIL import Image
A="Ls[0]=vec3(-.6,.5,.75);Lc[0]=vec3(3.2,.34,.17);Ls[1]=vec3(.8,.35,.6);Lc[1]=vec3(2.2,.22,.12);Ls[2]=vec3(-.4,.7,-.6);Lc[2]=vec3(.50,.54,.62);Ls[3]=vec3(.9,.1,-.3);Lc[3]=vec3(.18,.19,.22);"
def sov(w,h,ts,ang,zoom=3.6,yc=1.55,xc=.1,mode=0,lights=A,amb="vec3(.05,.052,.06)",eye=None,aa=2):
    s=src('sovalye.glsl',aa).replace('#ifndef MODE',f'#define MODE {mode}\n#ifndef MODE',1).replace('ZOOM',f'{zoom:.3f}').replace('YC',f'{yc:.3f}').replace('XC',f'{xc:.3f}').replace('ANG',f'{ang:.3f}').replace('LIGHTS',lights).replace('AMB',amb)
    if eye: s=s.replace('float gT;',f'#define EYE {eye}\nfloat gT;',1)
    return [Image.fromarray(a,'RGBA') for a in render(s,w,h,ts,90)]
if __name__=="__main__":
    a=sov(560,640,(0,),3.5)[0];b=sov(560,640,(.4,),.35)[0]
    o=Image.new('RGB',(1720,640),(40,14,14));o.paste(a,(0,0),a);o.paste(b,(560,0),b);g=Image.open('a.png').resize((600,400));o.paste(g,(1120,0));o.save('v.png')
