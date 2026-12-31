"""Fırat: profil sayfasındaki nehri çizer. Tek büyük piksel haritası üretir, dilimlere böler, animasyonlu SVG yazar."""
import math, os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from fontTools.ttLib import TTFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.environ.get("FONTS", os.path.join(HERE, "fonts"))
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "out")
os.makedirs(OUT, exist_ok=True)
W, U = 240, 4                     # dünya genişliği, bir pikselin SVG birimi
rng = np.random.default_rng(23)

# ---------- dilimler ----------
SL = [("kaynak", 128), ("hakkimda", 76), ("yetenekler", 98), ("yaptiklarim", 66), ("lobi", 80),
      ("ses", 50), ("yuz", 50), ("sohbet", 50), ("kus", 50), ("basarilar", 86), ("yapacaklarim", 142),
      ("deniz", 46), ("iletisim", 58)]
Y = {}; y = 0
for n, h in SL: Y[n] = y; y += h
H = y

def hx(c): c = c.lstrip("#"); return np.array([int(c[i:i+2], 16) for i in (0, 2, 4)], float)

# ---------- yazı ----------
class Font:
    def __init__(s, name, size):
        s.f = []; s.c = []
        for p in ("latin", "latin-ext"):
            fp = os.path.join(FONTS, f"{name}-{p}-400.ttf")
            s.f.append(ImageFont.truetype(fp, size)); s.c.append(TTFont(fp).getBestCmap())
    def pick(s, ch): return 0 if ord(ch) in s.c[0] else 1
    def w(s, t): return sum(round(s.f[s.pick(c)].getlength(c)) for c in t)
    def mask(s, t, x, y, m=None):
        im = Image.new("1", (W, H)) if m is None else m
        d = ImageDraw.Draw(im); d.fontmode = "1"
        for c in t:
            f = s.f[s.pick(c)]; d.text((x, y), c, font=f, fill=1); x += round(f.getlength(c))
        return im
T = Font("tiny5", 8); J = Font("jersey-10", 20); JB = Font("jersey-10", 40)

def wrap(f, t, w):
    L = [""]
    for word in t.split():
        k = (L[-1] + " " + word).strip()
        if f.w(k) <= w: L[-1] = k
        else: L.append(word)
    return L

# ---------- zemin renkleri (gece -> gün doğumu) ----------
def stops(y, st):
    for (a, ca), (b, cb) in zip(st, st[1:]):
        if y <= b: return ca, cb, (y - a) / (b - a)
    return st[-1][1], st[-1][1], 0
P0 = Y["yapacaklarim"]
GROUND = [(0, "#1b2350"), (70, "#1b2350"), (Y["yetenekler"], "#1f2856"), (Y["lobi"], "#262a5c"), (Y["yuz"], "#2c2b60"),
          (Y["kus"], "#332c64"), (Y["basarilar"] + 20, "#3d2f69"), (P0 - 8, "#4c356f"), (P0 + 6, "#874a78"), (P0 + 16, "#c0616f"),
          (P0 + 26, "#e88b63"), (P0 + 36, "#f3b265"), (Y["deniz"] - 8, "#f8c878"), (H, "#fbdc9a")]
WATER = [(0, "#2a6b9c"), (Y["basarilar"], "#2f78a6"), (P0, "#4b7fb0"), (P0 + 30, "#8d86b6"), (P0 + 70, "#d58ea2"),
         (Y["deniz"], "#ee9c8d"), (H, "#f3a582")]
FOAM = [(0, "#8fdcea"), (Y["basarilar"], "#9be0ea"), (P0 + 10, "#cfd9ea"), (P0 + 60, "#ffd9b8"), (H, "#ffeab5")]
BAYER = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]) / 16 + 1 / 32

def noise(w, h, cell, r):
    gh, gw = h // cell + 3, w // cell + 3; g = r.random((gh, gw))
    yy, xx = np.mgrid[0:h, 0:w] / cell; iy, ix = yy.astype(int), xx.astype(int); fy, fx = yy - iy, xx - ix
    fy = fy * fy * (3 - 2 * fy); fx = fx * fx * (3 - 2 * fx)
    return (g[iy, ix] * (1 - fx) + g[iy, ix + 1] * fx) * (1 - fy) + (g[iy + 1, ix] * (1 - fx) + g[iy + 1, ix + 1] * fx) * fy
N1 = noise(W, H, 26, rng); N2 = noise(W, H, 9, rng)

def paint_stops(st, wobble):
    yy = np.arange(H)[:, None] + (N1 - .5) * wobble
    ys = np.array([a for a, _ in st], float); cs = np.array([hx(c) for _, c in st])
    k = np.clip(np.searchsorted(ys, yy, "right") - 1, 0, len(st) - 2)
    t = np.clip((yy - ys[k]) / (ys[k + 1] - ys[k]), 0, 1)
    t = np.clip((t - .5) * 2.2 + .5, 0, 1)               # geçişler dar, düz alanlar geniş
    b = np.tile(BAYER, (H // 4 + 1, W // 4 + 1))[:H, :W]
    return cs[np.where(t > b, k + 1, k)]
base = paint_stops(GROUND, 26)
water = paint_stops(WATER, 6); foam = paint_stops(FOAM, 6)

def shade(c, f): return np.clip(np.asarray(c, float) * f, 0, 255)
def lift(c, a, t="#ffffff"): return np.asarray(c, float) * (1 - a) + hx(t) * a

# ---------- nehrin yolu ----------
CP = [(178, 74, 5), (182, 88, 9), (206, 108, 14), (212, 132, 17), (200, 160, 19), (208, 195, 20), (214, 235, 21), (204, 275, 21),
      (196, Y["yaptiklarim"] + 4, 21), (150, Y["yaptiklarim"] + 28, 22), (90, Y["yaptiklarim"] + 42, 22), (42, Y["yaptiklarim"] + 60, 22),
      (32, Y["lobi"] + 30, 23), (38, Y["lobi"] + 75, 23), (30, Y["yuz"], 23), (38, Y["sohbet"], 24), (30, Y["kus"], 24),
      (36, Y["basarilar"] + 6, 25), (30, Y["basarilar"] + 50, 26), (36, P0 + 20, 29), (36, P0 + 60, 30), (34, P0 + 100, 33),
      (40, Y["deniz"] - 8, 38), (52, Y["deniz"] + 12, 50), (60, Y["deniz"] + 34, 60)]
pts = []
for i in range(len(CP) - 1):
    p0, p1, p2, p3 = (np.array(CP[max(0, min(len(CP) - 1, j))], float) for j in (i - 1, i, i + 1, i + 2))
    for t in np.linspace(0, 1, 40, endpoint=False):
        q = .5 * (2 * p1 + (p2 - p0) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t ** 2 + (3 * p1 - p0 - 3 * p2 + p3) * t ** 3); pts.append(q)
pts = np.array(pts); seg = np.hypot(*(np.diff(pts[:, :2], axis=0).T)); arc = np.concatenate([[0], np.cumsum(seg)])
tan = np.gradient(pts[:, :2], axis=0)
S = np.zeros((H, W)); D = np.full((H, W), 999.); HW = np.ones((H, W))
gx = np.arange(W)
for yy in range(70, H):
    near = np.where(abs(pts[:, 1] - yy) < 70)[0]; dx = gx[:, None] - pts[near, 0]; dy = yy - pts[near, 1]
    d2 = dx ** 2 + dy ** 2 - 0; k = np.argmin(np.sqrt(d2) - pts[near, 2] / 2, axis=1); i = near[k]
    dd = np.sqrt(d2[np.arange(W), k]); sg = np.sign((gx - pts[i, 0]) * tan[i, 1] - (yy - pts[i, 1]) * tan[i, 0])
    S[yy] = arc[i]; D[yy] = dd * np.where(sg == 0, 1, sg); HW[yy] = pts[i, 2] / 2
edge = HW + (N2 - .5) * 3.2
river = abs(D) < edge
river[:76] = False
sea_y = Y["deniz"] + 10 + ((N1[0] - .5) * 10 + 5 * np.cos((gx - 95) / 38)).astype(int)
sea = np.arange(H)[:, None] > sea_y[None, :]
river |= sea

img = base.copy()
occ = np.zeros((H, W), bool)          # dolu alanlar: yazı, bina
def nb(m, dy, dx): return np.roll(np.roll(m, dy, 0), dx, 1)
img[river] = water[river]
deep = river & (abs(D) < edge * .55) & ~sea
img[deep] = shade(water[deep], .9)
bank = ~river & (nb(river, 1, 0) | nb(river, -1, 0) | nb(river, 0, 1) | nb(river, 0, -1)); bank[:76] = False
img[bank] = lift(base[bank], .22, "#ffe2b0")
shore = river & (nb(~river, 1, 0)); shore[:78] = False
img[shore] = lift(water[shore], .45, "#dff6ff")

# ---------- animasyon kayıtları ----------
ANIM = []      # (dilim, [(kare maskeleri: dict renk->mask)], süre, css türü)
def frames(sl, fr, dur): ANIM.append((sl, fr, dur))
def blank(): return np.full((H, W, 3), -1.)

# ---------- çizim yardımcıları ----------
class Lay:
    def __init__(s, a): s.a = a
    def p(s, x, y, c):
        if 0 <= x < W and 0 <= y < H: s.a[int(y), int(x)] = hx(c) if isinstance(c, str) else c
    def r(s, x, y, w, h, c): s.a[max(0, int(y)):int(y + h), max(0, int(x)):int(x + w)] = hx(c) if isinstance(c, str) else c
    def art(s, x, y, rows, pal):
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch in pal: s.p(x + i, y + j, pal[ch])
    def text(s, f, t, x, y, c):
        m = np.array(f.mask(t, x, y)); s.a[m] = hx(c); return m
B = Lay(img)
def keep(x, y, w, h): occ[max(0, y):y + h, max(0, x):x + w] = True

INK_L, SOFT_L, WARM = "#f4efff", "#b9bfe6", "#ffcf6b"
INK_D, SOFT_D = "#33184a", "#7a2f52"
def say(f, t, x, y, c):
    m = B.text(f, t, x, y, c); keep(x - 3, y - 1, f.w(t) + 6, {T: 11, J: 19, JB: 38}[f])
def para(t, x, y, w, c, lh=10):
    for l in wrap(T, t, w): say(T, l, x, y, c); y += lh
    return y

# ================= KAYNAK =================
SKY = [(0, "#0f1338"), (22, "#161a48"), (40, "#23235c"), (54, "#3b2f70"), (64, "#5b3f82"), (72, "#86538a"), (90, "#86538a")]
sky = paint_stops(SKY, 10)
hill = 71 + (N1[5] * 5).astype(int)
for x in range(W): img[:hill[x], x] = sky[:hill[x], x]
def ridge(y0, amp, col, sd, top=None):
    r = np.random.default_rng(sd); n = noise(W, 1, 34, r)[0] * amp + noise(W, 1, 9, r)[0] * amp * .32
    for x in range(W):
        yt = int(y0 - n[x]); img[yt:hill[x], x] = hx(col)
        if top: img[yt:yt + 1 + int(N2[3, x] * 2.4), x] = hx(top)
ridge(79, 18, "#38306f", 4, "#5d538f"); ridge(80, 16, "#29285f", 9)
for x in range(W): img[hill[x], x] = hx("#2c3468")
# kale tepesi
for x in range(136, 226):
    c = (x - 184) / 42; t = int(56 + 24 * abs(c) ** 2.1 + N2[9, x] * 3)
    for yy in range(t, hill[x] + 6):
        d = yy - t; img[yy, x] = hx("#5a4a80") if d < 1 else hx("#40366e") if (N2[yy, x] > .56) else hx("#332e64")
        occ[yy, x] = True
river[:86] &= False
STONE, STL, STD = "#8a6f8f", "#b592a0", "#5e4c78"
def tower(x, y, w, h):
    B.r(x, y, w, h, STONE); B.r(x, y, 2, h, STL); B.r(x + w - 2, y, 2, h, STD)
    for i in range(0, w, 3): B.r(x + i, y - 2, 2, 2, STL if i < 2 else STONE)
    for k in range(int(h * w / 16)): B.p(x + 1 + rng.integers(w - 2), y + 1 + rng.integers(h - 1), STD)
B.r(162, 52, 48, 9, STONE)
for i in range(162, 210, 3): B.r(i, 50, 2, 2, STONE)
for k in range(28): B.p(163 + rng.integers(46), 53 + rng.integers(7), STD)
tower(156, 46, 9, 17); tower(178, 41, 13, 18); tower(203, 47, 9, 15)
B.r(168, 55, 5, 6, "#2a2450"); B.r(169, 54, 3, 1, "#2a2450")
WIN = [(159, 51), (183, 46), (186, 46), (206, 52), (196, 55)]
for x, yy in WIN: B.r(x, yy, 1, 2, "#ffb84d")
# ay
for yy in range(24):
    for x in range(24):
        if (x - 10) ** 2 + (yy - 10) ** 2 < 56 and (x - 13.5) ** 2 + (yy - 8) ** 2 > 42: B.p(212 + x - 4, 6 + yy - 2, "#fff1c9")
# yıldızlar
st = []
while len(st) < 64:
    x, yy = int(rng.integers(2, W - 2)), int(rng.integers(1, 56))
    if yy < 14 or x < 12 or yy > 48 or x > 190:
        if tuple(img[yy, x]) in {tuple(hx(c)) for _, c in SKY} and not (206 < x < 226 and yy < 24): st.append((x, yy))
for i, (x, yy) in enumerate(st): B.p(x, yy, "#7f86c9" if i % 3 else "#c9cdf4")
fr = []
for k in range(6):
    a = blank(); L = Lay(a)
    for i, (x, yy) in enumerate(st):
        if i % 6 == k:
            L.p(x, yy, "#ffffff")
            if i % 4 == 0:
                for q in ((1, 0), (-1, 0), (0, 1), (0, -1)): L.p(x + q[0], yy + q[1], "#8e95d8")
    for i, (x, yy) in enumerate(WIN):
        if (i + k) % 3 == 0: L.r(x, yy, 1, 2, "#ffe08a")
    fr.append(a)
frames("kaynak", fr, 4.8)
# kayan yıldız: 40 karelik döngünün başında geçer
fr = []
for k in range(40):
    a = blank(); L = Lay(a)
    if k < 6:
        for q in range(7): L.p(150 - k * 7 + q, 2 + k * 2 + 0 - q // 3, ["#ffffff", "#e9ecff", "#b9bfe6", "#8e95d8", "#6b70b8", "#4a4e93", "#34387a"][q])
    fr.append(a)
frames("kaynak", fr, 7)
# isim: harflerin içinden nehir akar
nm = np.array(JB.mask("Fırat Seçkin", 11, 8)); ys, xs = np.where(nm); ty0, ty1 = ys.min(), ys.max()
sh = np.roll(np.roll(nm, 2, 0), 1, 1) & ~nm; img[sh] = hx("#0a0d2b")
for a_, b_ in zip(ys, xs):
    t = (a_ - ty0) / (ty1 - ty0); img[a_, b_] = hx("#dff7fb") if t < .3 else hx("#a9e6ef") if t + N2[a_, b_] * .25 < .72 else hx("#6fc3dc")
lane = rng.integers(0, 32, W); ln = rng.integers(3, 8, W); on = rng.random(W) < .62
fr = []
for k in range(16):
    a = blank(); q = (np.arange(H)[:, None] - 2 * k + lane[None]) % 32
    m = nm & (q < ln[None]) & on[None]; a[m] = hx("#ffffff"); m2 = nm & (q >= 16) & (q < 16 + ln[None]) & on[None]; a[m2] = hx("#4fa9cf"); fr.append(a)
frames("kaynak", fr, 1.9)
occ[ty0 - 3:ty1 + 4, 8:200] = True
sub = np.array(T.mask("Yazılım mühendisliği öğrencisi", 12, 44))
halo = sub.copy()
for a_ in (-1, 0, 1):
    for b_ in (-1, 0, 1): halo |= nb(sub, a_, b_)
img[halo] = hx("#17194a"); img[sub] = hx("#f4efff")
# kamp ateşi ve kodlayan kişi
px, py = 40, 100
keep(px - 8, py - 6, 48, 26)
GL = "#33366a"
for yy in range(-9, 10):
    for x in range(-24, 25):
        r = (x / 24) ** 2 + (yy / 9) ** 2
        if r < 1 and (r < .5 or (x + yy) % 2 == 0): B.p(px + 21 + x, py + 11 + yy, GL if r > .35 else "#4a3f6c")
PERSON = ["...hhhh....", "..hhhhhh...", "..hhssss...", "..hsesse...", "...ssss....", "..bbbbbb...", ".bbbBbbbb..", ".bbbBbbsllk", ".bbbBBBsllk", ".bbbbbggggg", ".ppppppp...", "pppppppppp.", "oo.ppp.ooo."]
B.art(px, py, PERSON, {"h": "#2a1a33", "s": "#e8a77c", "e": "#2a1a33", "b": "#d8574e", "B": "#a83e48", "p": "#3b4a86", "o": "#1a1838", "l": "#8b93c4", "k": "#c6cbf0", "g": "#6b73a8"})
fx, fy = px + 24, py + 12
B.r(fx - 1, fy + 1, 9, 1, "#5b3a3a"); B.r(fx, fy + 2, 7, 1, "#3d2836")
FL = [["...r...", "..ro...", "..roo..", ".royor.", ".royyo.", "royyyor", ".oywyo."], [".......", "...r...", "..ror..", "..oor..", ".oyyor.", ".oywyor", "royywo."],
      ["....r..", "...rr..", "..roo..", ".rooyr.", ".oyyor.", "roywyo.", ".oywyor"], [".......", "..r....", "..oor..", ".royo..", ".oyyoo.", "royywyr", ".oywyo."]]
fr = []
for k in range(4):
    a = blank(); L = Lay(a); L.art(fx, fy - 6, FL[k], {"r": "#e4503f", "o": "#ff8a3c", "y": "#ffc94d", "w": "#fff3c0"})
    for q in range(2): L.p(fx + 1 + (k * 3 + q * 4) % 6, fy - 8 - (k * 2 + q * 5) % 8, "#ffb04d")
    if k % 2: L.p(px + 6, py + 8, "#f7c79a")
    fr.append(a)
frames("kaynak", fr, .72)

# ---------- küçük dünya nesneleri ----------
def poplar(x, y, h=15, L=B):
    g = img[min(H - 1, y), min(W - 1, max(0, x))].copy(); d = y > P0 + 34
    c1, c2, c3 = ("#5b8a5e", "#7fae63", "#3f6a56") if d else ("#2f5a72", "#427a83", "#234460")
    for j in range(h):
        w = 1 + round(2.1 * math.sin(math.pi * min(1, (j + 1.2) / h) ** .8));
        for i in range(-w, w + 1): L.p(x + i, y - 3 - h + j, c2 if i < -w + 2 and (j + i) % 3 else c3 if i > w - 2 else c1)
    L.r(x, y - 3, 1, 3, "#4a3450"); L.r(x - 2, y, 6, 1, shade(g, .8))
def bush(x, y):
    d = y > P0 + 34; c1, c2 = ("#6f9a5c", "#a3bf68") if d else ("#2b4f6e", "#3f7283")
    B.r(x, y - 2, 6, 3, c1); B.r(x + 1, y - 3, 3, 1, c2); B.r(x + 1, y - 2, 2, 1, c2)
def rock(x, y):
    g = img[y, x].copy(); B.r(x, y - 2, 5, 2, lift(g, .28)); B.r(x + 1, y - 3, 3, 1, lift(g, .42)); B.r(x, y, 5, 1, shade(g, .75))

# ================= HAKKIMDA =================
y0 = Y["hakkimda"]
say(J, "Hakkımda", 12, y0 + 2, WARM)
para("Fırat Üniversitesi'nde yazılım mühendisliği okuyorum. En çok oyun geliştirme ve yapay zekâ ilgimi çekiyor. Şu sıralar C# ile masaüstü uygulamaları yapıyorum, sırada kendi oyunlarım var.", 13, y0 + 23, 158, INK_L)

# ================= YETENEKLER =================
y0 = Y["yetenekler"]
say(J, "Yeteneklerim", 12, y0 + 2, WARM)
for i, (a_, b_) in enumerate([("Diller", "C#, Java"), ("Masaüstü", "Windows Forms, DevExpress"), ("Veri, web", "EF Core, SQLite, ASP.NET Core"),
                              ("Ses, görüntü", "Vosk, OpenCvSharp"), ("Yapay zekâ", "Gemini API, Claude"), ("Araçlar", "Git, Visual Studio, IntelliJ")]):
    say(T, a_, 13, y0 + 24 + i * 11, SOFT_L); say(T, b_, 66, y0 + 24 + i * 11, INK_L)
# kelek: Fırat'ın eski salı, nehir boyunca iner
KEL = ["....w......", "....ww.....", "....www....", "....wwww...", "....m......", ".cc.m.dd...", ".cC.m.dD.y.", "bbbbbbbbbbb", "BaBaBaBaBaB", ".a.a.a.a.a."]
KP = {"w": "#f3e6d0", "m": "#7a4f43", "c": "#c98a4b", "C": "#93603c", "d": "#d8574e", "D": "#a83e48", "y": "#ffd76b", "b": "#a8714b", "B": "#6f4640", "a": "#4a3148"}
def rx(yy): i = np.argmin(abs(pts[:, 1] - yy)); return pts[i, 0]
span = Y["yaptiklarim"] - Y["hakkimda"];
def drift(sl, hgt, n, dur, art, pal, w):
    fr = []
    for k in range(n):
        a = blank(); yy = Y[sl] - 11 + (hgt + 12) * k / n; Lay(a).art(int(rx(yy + 7) - w / 2 + round(math.sin(k / 3))), int(yy), art, pal); fr.append(a)
    frames(sl, fr, dur)
drift("hakkimda", 174, 72, 19, KEL, KP, 11)

# ================= YAPTIKLARIM =================
y0 = Y["yaptiklarim"]
say(J, "Yaptıklarım", 12, y0 + 2, WARM)
# taş köprü
bx = 118; col = np.where(river[y0:y0 + 66, bx + 5])[0] + y0; b0, b1 = col.min() - 5, col.max() + 6
B.r(bx - 1, b0, 14, b1 - b0, "#4a3d6c"); B.r(bx + 1, b0, 10, b1 - b0, "#9b8099")
for yy in range(b0, b1):
    if (yy - b0) % 4 == 0: B.r(bx + 1, yy, 10, 1, "#7d6687")
    if (yy - b0) % 4 == 2: B.p(bx + 5, yy, "#7d6687")
B.r(bx - 1, b0, 2, b1 - b0, "#c3a3ac"); B.r(bx + 11, b0, 2, b1 - b0, "#6b577c")
river[b0:b1, bx - 1:bx + 13] = False; keep(bx - 4, b0 - 4, 20, b1 - b0 + 8)
WK = [["hhh", "hsh", "bbb", "bbb", "p.p"], ["hhh", "hsh", "bbb", "bbb", ".pp"]]
fr = []
for k in range(24):
    a = blank(); t = b0 - 4 + (b1 - b0 + 2) * (k / 24); Lay(a).art(bx + 5, int(t), WK[k % 2], {"h": "#2a1a33", "s": "#e8a77c", "b": "#d8574e", "p": "#2b2f66"}); fr.append(a)
frames("yaptiklarim", fr, 7.5)
def path_dots(pts_):
    for x, yy in pts_: B.r(x, yy, 2, 1, lift(img[yy, x], .16, "#ffe2b0"))
path_dots([(bx + 5 + int(3 * math.sin(i)), b1 + 1 + i * 3) for i in range(3)])

TX, TW = 112, 122
def project(sl, title, text, tech, dy=2):
    y0 = Y[sl]; say(J, title, TX, y0 + dy, INK_L); yy = para(text, TX + 1, y0 + dy + 19, TW, SOFT_L)
    if tech: say(T, tech, TX + 1, yy + 1, WARM)

# ---- Lobi: ışıklı arena
project("lobi", "Lobi", "E-spor ve halı saha turnuvalarını yöneten masaüstü uygulaması. Takipçiler canlı skoru telefondan izliyor.", "C#, DevExpress, EF Core")
x0, y0 = 58, Y["lobi"] + 22
keep(x0 - 2, y0 - 12, 50, 50)
def ell(L, cx, cy, a, b, c, half=None):
    for yy in range(int(cy - b), int(cy + b) + 1):
        for x in range(int(cx - a), int(cx + a) + 1):
            if ((x - cx) / a) ** 2 + ((yy - cy) / b) ** 2 <= 1 and (half is None or half(x, yy)): L.p(x, yy, c)
cx, cy = x0 + 22, y0 + 18
ell(B, cx, cy + 9, 23, 11, "#1a1d47");
for k in range(9, 0, -1): ell(B, cx, cy + k - 1, 22, 11, "#5d4c86" if k > 2 else "#6f5b97")
for i in range(-20, 21, 5): B.r(cx + i, cy + 7 + int(9 * math.sqrt(max(0, 1 - (i / 22) ** 2))) - 4, 2, 4, "#362c62")
ell(B, cx, cy - 1, 22, 11, "#8f78b4"); ell(B, cx, cy, 18, 8, "#4a3d78"); ell(B, cx, cy + 1, 14, 5, "#3f9a72"); B.r(cx, cy - 4, 1, 11, "#8fd6a8"); ell(B, cx, cy + 1, 3, 1, "#8fd6a8")
for i in range(26):
    t = rng.random() * 6.28; B.p(cx + 16.5 * math.cos(t), cy + 7 * math.sin(t), ["#ffcf6b", "#d8574e", "#8fdcea", "#f4efff"][i % 4])
for sx in (cx - 21, cx + 20):
    B.r(sx, cy - 22, 1, 20, "#a99ac6"); B.r(sx - 1, cy - 24, 3, 3, "#fff3c0")
CUP = ["yyyyyyy", "y.yyw.y", "yyyywyy", "..yyy..", "...y...", "..yyy.."]
fr = []
for k in range(8):
    a = blank(); L = Lay(a)
    L.art(cx - 3, cy - 21 + [0, 0, 1, 1, 2, 2, 1, 1][k], CUP, {"y": "#ffc94d", "w": "#fff7d6"})
    for i in range(16):
        if (i * 5 + k) % 8 < 2: t = i / 16 * 6.28; L.p(cx + 20 * math.cos(t), cy - 1 + 9.6 * math.sin(t), "#ffffff")
    for sx, s_ in ((cx - 21, 1), (cx + 20, -1)):
        for q in range(3, 17):
            if (q + k) % 2: L.p(sx + s_ * q, cy - 22 + q, "#ffe9a8")
    bxp = cx - 9 + abs(k - 4) * 4; L.p(bxp, cy + 1, "#ffffff")
    fr.append(a)
frames("lobi", fr, 1.8)

# ---- Ses: yayın kulesi
project("ses", "Ses ve metin", "Türkçe yazıyı sesli okuyor, konuşmayı internetsiz yazıya çeviriyor.", None)
x0, y0 = 82, Y["ses"] + 45; keep(60, Y["ses"] + 3, 46, 45)
for k in range(28):
    w = 1 + k * 8 // 28; yy = y0 - 28 + k; B.p(x0 - w, yy, "#c9b8dc"); B.p(x0 + w, yy, "#8b7ab0")
    if k % 5 == 4: B.r(x0 - w, yy, 2 * w + 1, 1, "#a493c6")
    elif k > 4: q = (k % 5) * w // 3; B.p(x0 - w + q, yy, "#75659d"); B.p(x0 + w - q, yy, "#75659d")
B.r(x0 - 10, y0, 21, 1, "#1a1d47"); B.r(x0, y0 - 33, 1, 5, "#c9b8dc"); B.r(x0 - 1, y0 - 35, 3, 3, "#d8574e")
fr = []
for k in range(8):
    a = blank(); L = Lay(a)
    for r0 in (0, 1):
        r = 4 + ((k + r0 * 4) % 8) * 1.9
        for t in np.linspace(-.85, .85, 40):
            for s_ in (1, -1): L.p(round(x0 + s_ * r * math.cos(t)), round(y0 - 34 + r * math.sin(t)), "#8fdcea" if r < 11 else "#5a9cc4")
    if k < 4: L.r(x0 - 1, y0 - 35, 3, 3, "#ffb0a0")
    for yy, x in zip(*np.where(a[:, :, 0] >= 0)):
        if yy < Y["ses"] or x < 60 or x > 106: a[yy, x] = -1
    fr.append(a)
frames("ses", fr, 1.6)

# ---- Yüz: gören deniz feneri
project("yuz", "Yüz tanıma", "Kameradaki yüzü buluyor, kime ait olduğunu tahmin ediyor.", None)
x0, y0 = 82, Y["yuz"] + 26; keep(60, Y["yuz"] + 3, 46, 45)
FACE = ["....hhhhhh....", "..hhhhhhhhhh..", ".hhhhhhhhhhhh.", ".hhssssssshhh.", ".hsssssssssh..", ".hsssssssssss.", ".ssewsssewsss.", ".sseesssseess.", ".sssssssSssss.", ".ssssssSSssss.", "..sssssssssS..", "..sssmmmmssS..", "...sssssssS...", "....sssssS....", ".....sssS.....", "..bbbsssSbbb..", ".bbbbbssbbbbb.", "bbbbbbbbbbbbbb"]
B.art(x0 - 7, y0 - 10, FACE, {"h": "#6a3b4a", "s": "#e8a77c", "S": "#c47f66", "e": "#2a1a33", "w": "#ffffff", "m": "#a8485a", "b": "#4b8fae"})
fr = []
for k in range(12):
    a = blank(); L = Lay(a); g = [3, 2, 1, 0, 0, 0, 0, 0, 0, 0, 1, 2][k]; c = "#7df0b0" if 3 <= k < 10 else "#ffcf6b"
    x1, y1, x2, y2 = x0 - 12 - g, y0 - 13 - g, x0 + 11 + g, y0 + 9 + g
    for (cx_, cy_, sx, sy) in ((x1, y1, 1, 1), (x2, y1, -1, 1), (x1, y2, 1, -1), (x2, y2, -1, -1)):
        for q in range(6): L.p(cx_ + sx * q, cy_, c); L.p(cx_, cy_ + sy * q, c)
    if k in (6,): L.r(x0 - 4, y0 - 4, 2, 2, "#c47f66"); L.r(x0 + 1, y0 - 4, 2, 2, "#c47f66")
    if k < 3: L.r(x0 - 11, y0 - 9 + k * 7, 22, 1, "#8fdcea")
    if 4 <= k < 10:
        for q, w in enumerate((9, 6, 11)[:k - 3]): L.r(x0 - 8, y0 + 13 + q * 2, w + 5, 1, "#7df0b0")
    fr.append(a)
frames("yuz", fr, 3.2)

# ---- Sohbet: iki ev, aralarında mesaj
project("sohbet", "Sohbet", "TCP ile çalışan sunucu ve istemci. Genel ve özel mesajlaşma var.", None)
y0 = Y["sohbet"] + 42; keep(56, Y["sohbet"] + 3, 50, 45)
def house(x, yy, c, r):
    B.r(x, yy - 8, 13, 8, c); B.r(x + 10, yy - 8, 3, 8, shade(hx(c), .78))
    for q in range(6): B.r(x - 2 + q, yy - 9 - q, 17 - 2 * q, 1, r if q % 2 else shade(hx(r), .85))
    B.r(x + 2, yy - 6, 3, 3, "#ffc94d"); B.r(x + 7, yy - 5, 3, 5, "#3a2a50"); B.r(x - 2, yy, 17, 1, "#1a1d47")
house(59, y0, "#c9a9a0", "#d8574e"); house(89, y0 - 4, "#a3a9cf", "#3f7fa8")
fr = []
for k in range(20):
    a = blank(); L = Lay(a); fwd = k < 10; t = (k % 10) / 9; t = t if fwd else 1 - t
    x = 66 + 28 * t; yy = y0 - 18 - 4 * t - 11 * math.sin(math.pi * t)
    L.art(int(x) - 3, int(yy) - 2, ["eeeeeee", "eEeeeEe", "eeEeEee", "eeeEeee", "eeeeeee"], {"e": "#fff4dc" if fwd else "#aee9f2", "E": "#b06a6a" if fwd else "#3f7fa8"})
    if (k % 10) > 7: q = 89 if fwd else 59; L.r(q + 2, y0 - (10 if fwd else 6), 3, 3, "#ffffff")
    fr.append(a)
frames("sohbet", fr, 4)

# ---- Kuş: borular
project("kus", "Flappy Bird", "Hazır motor kullanmadan, GDI+ ile çizilen küçük oyun.", None)
y0 = Y["kus"]; vx, vy, vw, vh = 58, y0 + 5, 46, 40; keep(vx - 2, vy - 2, vw + 4, vh + 4)
B.r(vx - 2, vy - 2, vw + 4, vh + 4, "#1a1d47"); B.r(vx - 1, vy - 1, vw + 2, vh + 2, "#c9b8dc"); B.r(vx, vy, vw, vh, "#7fc7dc")
for x, yy, w in ((4, 8, 9), (26, 14, 11), (14, 22, 7)): B.r(vx + x, vy + yy, w, 2, "#c9ecf2"); B.r(vx + x + 2, vy + yy - 1, w - 4, 1, "#c9ecf2")
B.r(vx, vy + vh - 5, vw, 5, "#e2b76c"); B.r(vx, vy + vh - 5, vw, 1, "#7cc25e")
fr = []; per = 36; gaps = [12, 17]
for k in range(36):
    a = blank(); L = Lay(a)
    def pipe(x, g):
        for i in range(8):
            if 0 <= x + i < vw:
                c = "#a5e07a" if i < 2 else "#4d9c4a" if i > 5 else "#6cc25a"
                L.r(vx + x + i, vy, 1, g - 6, c); L.r(vx + x + i, vy + g + 8, 1, vh - 5 - g - 8, c)
        for i in range(-1, 9):
            if 0 <= x + i < vw: L.r(vx + x + i, vy + g - 8, 1, 2, "#3b7f43"); L.r(vx + x + i, vy + g + 8, 1, 2, "#3b7f43")
    off = k * 2
    for j in range(-1, 4):
        x = j * per - off % 72 + 14
        pipe(x, gaps[j % 2])
    # kuşun yüksekliği boru aralıklarını izler
    phase = ((off - 14 + 12) / per) ; j = math.floor(phase + .5); f = phase + .5 - j
    g0, g1 = gaps[(j) % 2], gaps[(j + 1) % 2]; s_ = min(1, max(0, (f - .35) / .5)); yb = g0 + (g1 - g0) * s_ + 1.6 * math.sin(k * 6.283 * 4 / 36)
    L.art(vx + 9, int(vy + yb - 2), [".yyyy..", "yyyyWk.", ("wwyyyoo" if k % 4 < 2 else "yyyyyoo"), ("yyyyyo." if k % 4 < 2 else "wwyyyo."), ".yyyy.."], {"y": "#ffc94d", "W": "#ffffff", "k": "#2a1a33", "o": "#e4603f", "w": "#fff3c0"})
    fr.append(a)
frames("kus", fr, 3.6)

# ================= BAŞARILARIM =================
y0 = Y["basarilar"]; AX = 62
say(J, "Başarılarım", AX, y0 + 3, WARM)
ACH = [("52", "commit ile Lobi'yi 17 günde bitirdim"), ("6", "C# projem var, hepsi GitHub'da açık"), ("112", "katkı yaptım, 2026 yılı boyunca"), ("*", "GitHub'dan Pull Shark rozeti aldım")]
for i, (a_, b_) in enumerate(ACH):
    yy = y0 + 25 + i * 14
    B.r(AX, yy + 1, 19, 10, "#8a7aa8"); B.r(AX + 1, yy, 17, 1, "#b7a6cc"); B.r(AX, yy + 1, 1, 9, "#b7a6cc"); B.r(AX + 18, yy + 1, 1, 10, "#5f5085"); B.r(AX - 1, yy + 11, 21, 1, "#2a2350")
    keep(AX - 2, yy - 1, 24, 14)
    if a_ == "*": B.art(AX + 4, yy + 3, ["....f......", "...ff...f..", ".ffffffff..", "fefffffff..", ".fffff..f.."], {"f": "#2b2458", "e": "#ffcf6b"})
    else: B.text(T, a_, AX + 10 - T.w(a_) // 2, yy + 1, "#2b2458")
    say(T, b_, AX + 25, yy + 1, INK_L)
fr = []
for k in range(24):                         # taşların üzerinden ışık geçer
    a = blank(); L = Lay(a); i, q = divmod(k, 6)
    yy = y0 + 25 + i * 14
    for h in range(10):
        x = AX + 1 + q * 4 - h // 3
        for z in (0, 1):
            if AX < x + z < AX + 18 and (img[yy + 1 + h, x + z] == hx("#8a7aa8")).all(): L.p(x + z, yy + 1 + h, "#e6d9f2")
    fr.append(a)
frames("basarilar", fr, 4.2)

# ================= YAPACAKLARIM =================
y0 = P0 + 34; PX = 104
say(J, "Yapacaklarım", 74, y0 + 2, "#5a1f4e")
def plan(i, t, d): yy = y0 + 23 + i * 29; say(J, t, PX, yy - 3, INK_D) ; para(d, PX + 1, yy + 14, 128, SOFT_D); return yy
for i, (a_, b_) in enumerate([("Idle RPG", "Telefon ve PC için kendi oyunum."), ("Roblox parkuru", "ASMR sesli bir tırmanma kulesi."), ("Hedefim", "Oyun geliştirme ve yapay zekâ.")]):
    plan(i, a_, b_)
# taştaki kılıç
sx, sy = 86, y0 + 25; keep(74, y0 + 20, 26, 90)
B.art(sx - 6, sy, ["......g......", "......g......", "....gGgGg....", "......S......", ".....sSd.....", ".....sSd.....", ".....sSd.....", ".....sSd.....", ".....sSd.....", "...aaaSaaa...", "..aAAAAAAAa..", ".aAAAAAAAAAb.", ".AAAAAbAAAbb.", "AAAAbbAAAbbbb", "cccccccccccccc"],
      {"g": "#8a4a3a", "G": "#c9743f", "s": "#ffffff", "S": "#dfe6f2", "d": "#94a3c4", "a": "#d9b8a8", "A": "#a88594", "b": "#7f6280", "c": "#d59a58"})
tx, tyy = 78, y0 + 73
for i, c in enumerate(("#5b8fd0", "#8a6fc4", "#d8574e")): B.r(tx + i * 2, tyy - i * 6 - 5, 17 - i * 4, 5, c); B.r(tx + i * 2, tyy - i * 6 - 5, 17 - i * 4, 1, lift(hx(c), .45)); B.r(tx + i * 2, tyy - i * 6, 17 - i * 4, 1, shade(hx(c), .6))
B.r(84, y0 + 83, 1, 20, "#7a4a48"); B.r(80, y0 + 103, 10, 1, "#d59a58")
fr = []
for k in range(12):
    a = blank(); L = Lay(a)
    q = k if k < 5 else None
    if q is not None: L.p(sx, sy + 8 - q, "#ffffff");
    if k in (5, 6):
        for o in range(1, 3 if k == 5 else 4):
            for u, v in ((o, 0), (-o, 0), (0, o), (0, -o)): L.p(sx + u, sy + 3 + v, "#fffbe0")
    hop = [0, 0, 2, 4, 5, 4, 2, 0, 0, 0, 0, 0][k]; L.r(tx + 6, tyy - 21 - hop, 4, 4, "#ffd76b"); L.p(tx + 7, tyy - 20 - hop, "#33184a"); L.p(tx + 9, tyy - 20 - hop, "#33184a")
    for c in range(11):
        o = round(1.1 * math.sin((k / 12) * 6.283 * 1 - c * .75) * min(1, c / 3)); L.r(85 + c, y0 + 84 + o, 1, 7, "#d8574e" if (c // 3) % 2 == 0 else "#f27d62")
    fr.append(a)
frames("yapacaklarim", fr, 1.8)

# ================= DENİZ =================
ds, il = Y["deniz"], Y["iletisim"]
SUNX, SUNY, SR = 120, ds + 38, 25
for yy in range(ds + 14, H):
    for x in range(W):
        if sea[yy, x]:
            r = math.hypot(x - SUNX, (yy - SUNY) * 1.05)
            b = BAYER[yy % 4, x % 4]
            if r < 62 + b * 26: img[yy, x] = hx("#f8bd84")
            if r < 40 + b * 12: img[yy, x] = hx("#fdd08c")
sunf = {"deniz": [], "iletisim": []}
for k in range(16):
    a = blank(); L = Lay(a)
    for yy in range(SUNY - SR, SUNY + SR + 14):
        d = yy - SUNY; w = math.sqrt(max(0, SR ** 2 - d ** 2)) if d < SR else 0
        ph = k / 16 * 6.283; o = round(1.6 * math.sin(yy * .9 + ph) * (0.3 + max(0, d + SR) / (2 * SR)))
        if d > 6 and (yy + k // 4) % 4 == 0: w *= .55
        if d >= SR - 4: w = (9 - (d - SR) * .5) * (1 if (yy + k // 4) % 3 == 0 else 0)
        if w > 0.5:
            c = "#fff6cf" if d < -4 else "#ffedae" if d < 12 else "#ffe08f"
            L.r(round(SUNX - w + o), yy, round(2 * w), 1, c)
    m = ~sea; m[:, :] |= False; a[m] = -1; fr_ = a
    rp = np.random.default_rng(5)                 # dalga çizgileri
    for i in range(150):
        x, yy, l = rp.integers(0, W), rp.integers(ds + 14, H), rp.integers(3, 10); p = rp.integers(0, 16); v = (k + p) % 16
        if v < 9 and abs(x - SUNX) > 30:
            g = l if 2 < v < 7 else l // 2
            for q in range(g):
                xx = x + q + (9 - v) // 5
                if xx < W and sea[yy, xx] and yy > sea_y[xx] + 2: a[yy, xx] = hx("#ffe9bd") if i % 3 else hx("#d9828a")
    for s_ in sunf: sunf[s_].append(a)
river_only = river & ~sea
# iki yelkenli: bağlantılar
def boat(cx, yb, label, c1, c2):
    L_ = []
    for k in range(8):
        a = blank(); L = Lay(a); dy = [0, 0, 1, 1, 2, 2, 1, 1][k]; y_ = yb + dy; w = T.w(label)
        half = max(24, w // 2 + 8)
        L.r(cx - half + 4, y_ + 1, 2 * half - 8, 1, "#8a4a4a");
        for q in range(6): L.r(cx - half + q, y_ + 2 + q, 2 * half - 2 * q, 1, c1 if q > 0 else c2)
        L.r(cx, y_ - 27, 1, 28, "#6f3f45")
        top = y_ - 24
        for q in range(22):
            bul = round(3 * math.sin(math.pi * q / 21)); L.r(cx - half + 5 - bul // 2, top + q, 2 * half - 10 + bul, 1, "#fffaf0" if q > 1 else "#f0d9c4")
        L.r(cx + half - 7, top + 2, 2, 20, "#f0d9c4"); L.art(cx + 1, y_ - 29, ["cc..", "cccc", "cc.."], {"c": c1})
        m = np.array(T.mask(label, cx - w // 2, top + 7)); a[m] = hx("#33184a")
        for q in range(2 * half + 4):
            if (q + k) % 5 < 3: L.p(cx - half - 2 + q, y_ + 8, "#fff3cf")
            if (q + 2 + k) % 7 < 2: L.p(cx - half + q, y_ + 10, "#d9828a")
        L_.append(a)
    return L_
boats = [boat(62, il + 36, "LinkedIn", "#3f7fa8", "#79b4cf"), boat(178, il + 36, "E-posta", "#d8574e", "#f08a72")]

# ================= doğa serpiştirme =================
sprk = occ.copy()
for m_ in range(3): sprk |= nb(sprk, 1, 0) | nb(sprk, -1, 0) | nb(sprk, 0, 1) | nb(sprk, 0, -1)
def free(x, y, w, h):
    if x < 0 or x + w > W or y < 0 or y >= H - 1: return False
    a = slice(max(0, y - h), y + 2), slice(x, x + w); return not (sprk[a].any() or river[a].any() or bank[a].any() or sea[a].any())
def put(fn, n, w, h, ylo, yhi, cond=lambda x, y: True, tries=5000):
    while n and tries:
        tries -= 1; x, yy = int(rng.integers(0, W - w)), int(rng.integers(ylo, yhi))
        if free(x, yy, w, h) and cond(x, yy): fn(x + (w // 2 if fn is poplar else 0), yy); sprk[max(0, yy - h):yy + 2, x:x + w] = True; n -= 1
nearb = lambda lo, hi: (lambda x, y: lo < abs(D[y, x]) - HW[y, x] < hi)
put(poplar, 26, 7, 19, 100, ds - 2, nearb(3, 22)); put(bush, 30, 7, 5, 92, ds, nearb(2, 40)); put(rock, 20, 6, 4, 92, ds)
for _ in range(1500):
    x, yy = int(rng.integers(1, W - 4)), int(rng.integers(82, H - 1))
    if free(x - 1, yy, 5, 3) and N2[yy, x] > .45:
        c = lift(img[yy, x], .13, "#9fd0c0" if yy < P0 else "#a86a3c"); B.p(x, yy - 1, c); B.p(x + 1, yy, c); B.p(x + 2, yy - 1, c)
for _ in range(400):                       # sazlık
    x, yy = int(rng.integers(1, W - 2)), int(rng.integers(100, ds))
    if bank[yy, x] and not occ[yy, x] and rng.random() < .8:
        c = "#4f8f86" if yy < P0 + 20 else "#7d9a55"; B.r(x, yy - 3, 1, 4, c); B.p(x, yy - 4, "#c98a4b")

# ================= nehrin akışı =================
lane = np.round(D).astype(int) + 200; r2 = np.random.default_rng(8)
LP = r2.integers(0, 32, 700); LL = r2.integers(2, 7, 700); LO = r2.random(700) < .72
keepn = noise(W, H, 7, r2) > .42
flow = []
for k in range(16):
    a = blank(); q = (S - 2 * k + LP[lane % 700]) % 32
    m = river_only & (q < LL[lane % 700]) & LO[lane % 700] & keepn & (abs(D) < edge - 1); a[m] = foam[m]; flow.append(a)

# ================= SVG =================
def rects(rgb, mask):
    """aynı renkli yatay koşuları dikeyde birleştirip path'e çevirir"""
    by = {}
    h, w = mask.shape; op = {}
    code = np.where(mask, (rgb[..., 0].round().astype(int) << 16) | (rgb[..., 1].round().astype(int) << 8) | rgb[..., 2].round().astype(int), -1)
    for y in range(h + 1):
        cur = {}
        if y < h:
            row = code[y]; ch = np.flatnonzero(np.diff(row)) + 1; b = np.concatenate([[0], ch, [w]])
            for i, j in zip(b[:-1], b[1:]):
                if row[i] >= 0: cur[(int(i), int(j), int(row[i]))] = y
        for k_, y0_ in list(op.items()):
            if k_ in cur: cur[k_] = y0_
            else: by.setdefault(k_[2], []).append((k_[0], y0_, k_[1] - k_[0], y - y0_))
        op = cur
    return by
def paths(by, skip=None):
    o = []
    for c, rs in by.items():
        if c == skip: continue
        d = "".join(f"M{x} {y}h{w}v{h}h-{w}z" for x, y, w, h in rs); o.append(f'<path fill="#{c:06x}" d="{d}"/>')
    return "".join(o)

SZ = lambda w, h: "" if os.environ.get("NOSIZE") else f'width="{w * U}" height="{h * U}" '
def write(name, y0, h, x0=0, w=W, title="", fsets=None):
    st = img[y0:y0 + h, x0:x0 + w]; by = rects(st, np.ones((h, w), bool)); area = {c: sum(a * b for _, _, a, b in r) for c, r in by.items()}; bg = max(area, key=area.get)
    css, body, used = [], [], {}
    for j, (frs, dur) in enumerate(fsets):
        n = len(frs); key = n
        if n not in used: used[n] = 1; css.append(f"@keyframes k{n}{{0%{{opacity:1}}{100 / n:.4g}%,to{{opacity:0}}}}")
        css.append(f".a{j} g{{opacity:0;animation:k{n} {dur}s step-end infinite}}")
        css.append(".a%d g:first-child{opacity:1}" % j)
        gs = []
        for k, a in enumerate(frs):
            s_ = a[y0:y0 + h, x0:x0 + w]; p = paths(rects(np.maximum(s_, 0), s_[..., 0] >= 0))
            gs.append(f'<g style="animation-delay:{-dur + dur * k / n:.3f}s">{p}</g>')
        body.append(f'<g class="a{j}">{"".join(gs)}</g>')
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" {SZ(w, h)}preserveAspectRatio="none" shape-rendering="crispEdges" role="img"><title>{title}</title>'
           f'<style>{"".join(css)}@media(prefers-reduced-motion:reduce){{g g{{animation:none!important}}}}</style>'
           f'<rect width="{w}" height="{h}" fill="#{bg:06x}"/>{paths(by, bg)}{"".join(body)}</svg>')
    open(os.path.join(OUT, name + ".svg"), "w").write(svg); print(f"{name:16}{w}x{h}  {len(svg) // 1024} KB")

TIT = {"kaynak": "Fırat Seçkin", "hakkimda": "Hakkımda", "yetenekler": "Yeteneklerim", "yaptiklarim": "Yaptıklarım", "lobi": "Lobi", "ses": "Ses ve metin", "yuz": "Yüz tanıma",
       "sohbet": "Sohbet", "kus": "Flappy Bird", "basarilar": "Başarılarım", "yapacaklarim": "Yapacaklarım", "deniz": "Gün doğumu"}
GROUPS = [("nehir-1-ust", ["kaynak", "hakkimda", "yetenekler", "yaptiklarim"]), ("nehir-2-lobi", ["lobi"]), ("nehir-3-ses", ["ses"]), ("nehir-4-yuz", ["yuz"]),
          ("nehir-5-sohbet", ["sohbet"]), ("nehir-6-kus", ["kus"]), ("nehir-7-alt", ["basarilar", "yapacaklarim", "deniz"])]
HT = dict(SL)
for g, ns in GROUPS:
    fs = [(flow, 2.1)] + [(f, d) for s_, f, d in ANIM if s_ in ns] + ([(sunf["deniz"], 3.4)] if "deniz" in ns else [])
    write(g, Y[ns[0]], sum(HT[n] for n in ns), title=", ".join(TIT[n] for n in ns), fsets=fs)
write("nehir-8-linkedin", il, HT["iletisim"], 0, 120, "LinkedIn", [(sunf["iletisim"], 3.4), (boats[0], 3.2)])
write("nehir-8-eposta", il, HT["iletisim"], 120, 120, "E-posta", [(sunf["iletisim"], 3.4), (boats[1], 3.7)])
Image.fromarray(np.clip(img, 0, 255).astype("uint8")).resize((W * 3, H * 3), 0).save(os.path.join(OUT, "_static.png"))
print("toplam yükseklik", H)
