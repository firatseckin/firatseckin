from glsl import render
from PIL import Image
src=open('book.glsl').read().replace('#define AA 1','#define AA 3')
B={"ses":("vec3(.035,.17,.16)",.36,.10),"yuz":("vec3(.22,.045,.055)",-.02+.30,.10),"sohbet":("vec3(.045,.075,.26)",.36,.10),"kus":("vec3(.24,.115,.025)",.30,.10)}
for k,(c,y,p) in B.items():
    a=render(src.replace('COL',c).replace('YAW',f'{y:.4f}').replace('PIT',f'{p:.4f}'),520,600)[0];Image.fromarray(a,'RGBA').save(f'img/b_{k}.png')
i=Image.new('RGB',(1040,600),(13,17,23))
for n,k in enumerate(('ses','yuz')): q=Image.open(f'img/b_{k}.png');i.paste(q,(n*520,0),q)
i.save('v.png')
a=render(open('open.glsl').read().replace('#define AA 1','#define AA 3'),1100,760)[0];Image.fromarray(a,'RGBA').save('img/open.png')
i=Image.new('RGB',(2140,760),(13,17,23))
for n,k in enumerate(('ses','yuz')): q=Image.open(f'img/b_{k}.png');i.paste(q,(n*520,0),q)
q=Image.open('img/open.png');i.paste(q,(1040,0),q);i.resize((1070,380)).save('v.png')
