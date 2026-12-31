import time,sys
from glsl import render
from PIL import Image
s=time.time();w=int(sys.argv[1]);aa=sys.argv[2]
a=render(open(sys.argv[4] if len(sys.argv)>4 else 'hero.glsl').read().replace('#define AA 1','#define AA '+aa),w,w*720//1200)[0]
Image.fromarray(a[...,:3]).save(sys.argv[3]);print(time.time()-s)
