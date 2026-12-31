"""GLSL parça gölgelendiricisini başsız Chrome'da karo karo çizer -> numpy RGB(A)"""
import base64, io, json, numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright
PAGE='''<canvas id=c></canvas><script>
const c=document.getElementById('c');let gl,prog,U={};
function init(w,h,fs){c.width=w;c.height=h;gl=c.getContext('webgl2',{preserveDrawingBuffer:true,antialias:false,premultipliedAlpha:false});if(!gl)return 'no webgl2';
const sh=(t,s)=>{const o=gl.createShader(t);gl.shaderSource(o,s);gl.compileShader(o);if(!gl.getShaderParameter(o,gl.COMPILE_STATUS))throw gl.getShaderInfoLog(o);return o};
prog=gl.createProgram();gl.attachShader(prog,sh(gl.VERTEX_SHADER,`#version 300 es
in vec2 p;void main(){gl_Position=vec4(p,0,1);}`));gl.attachShader(prog,sh(gl.FRAGMENT_SHADER,fs));gl.linkProgram(prog);if(!gl.getProgramParameter(prog,gl.LINK_STATUS))throw gl.getProgramInfoLog(prog);
gl.useProgram(prog);const b=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,b);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),gl.STATIC_DRAW);gl.enableVertexAttribArray(0);gl.vertexAttribPointer(0,2,gl.FLOAT,false,0,0);gl.viewport(0,0,w,h);return gl.getParameter(gl.VERSION)}
function tile(x,y,w,h,t){gl.enable(gl.SCISSOR_TEST);gl.scissor(x,y,w,h);gl.uniform2f(gl.getUniformLocation(prog,'R'),c.width,c.height);gl.uniform1f(gl.getUniformLocation(prog,'T'),t);gl.drawArrays(gl.TRIANGLES,0,3);const p=new Uint8Array(4);gl.readPixels(x,y,1,1,gl.RGBA,gl.UNSIGNED_BYTE,p);}
function png(){return c.toDataURL('image/png').split(',')[1]}
</script>'''
def render(fs,w,h,times=(0,),tile=100):
    out=[]
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--disable-gpu-watchdog'])
        pg=b.new_page();pg.set_default_timeout(0);pg.set_content(PAGE);v=pg.evaluate('([w,h,f])=>init(w,h,f)',[w,h,fs])
        for t in times:
            for y in range(0,h,tile):
                for x in range(0,w,tile*2): pg.evaluate('a=>tile(...a)',[x,y,min(tile*2,w-x),min(tile,h-y),t])
            out.append(np.array(Image.open(io.BytesIO(base64.b64decode(pg.evaluate('png()'))))))
        b.close()
    return out
