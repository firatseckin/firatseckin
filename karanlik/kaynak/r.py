"""python3 r.py sahne.glsl genişlik yükseklik AA T çıktı"""
import sys
from glsl import render
from PIL import Image
def src(f,aa): return "#version 300 es\nprecision highp float;precision highp int;\n#define AA %d\nuniform vec2 R;uniform float T;out vec4 O;\n"%aa+open('ortak.glsl').read()+open(f).read()
if __name__=="__main__":
    f,w,h,aa,t,o=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),float(sys.argv[5]),sys.argv[6]
    a=render(src(f,aa),w,h,(t,),80)[0];Image.fromarray(a[...,:3]).save(o)
