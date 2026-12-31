import os
from sov import sov
if not os.path.exists("img/n0.png"):
    LN="Ls[0]=vec3(-.95,-.10,-.62);Lc[0]=vec3(4.6,1.45,.42);Ls[1]=vec3(-.75,.45,-.9);Lc[1]=vec3(1.5,.40,.12);Ls[2]=vec3(.7,.8,.5);Lc[2]=vec3(.12,.13,.17);Ls[3]=vec3(1.,.2,-.4);Lc[3]=vec3(.55,.05,.03);"
    for i,q in enumerate(sov(420,560,[k/14 for k in range(14)],3.55,2.30,.98,-.12,1,LN,"vec3(.022,.020,.022)")): q.save(f"img/n{i}.png")
