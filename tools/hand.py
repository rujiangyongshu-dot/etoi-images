"""ETOI v5「人の手」リール（2027-01-02）。紙の上に絵のプリントを置き、手で書いて赤ペンを入れる作り。
usage: python3 tools/hand.py reels/RID/cfg.py reels/RID.mp4 [--sheet=確認用.png] [--still=秒:出力.jpg]
cfg: IMAGES, DUR, END, SLIDES。SLIDES の1ショット：
  't': 手書きの文字（行のリスト） 'ty': 1行目の上端y 'size': 大きさ 'tx': 中央x 'rot': 傾き 'wr': 書く秒数（0で最初から出る）
  'prints': [{'img','crop':(x0,y0,x1,y1) 0-1,'w','c':(x,y),'rot','tape'}]
  'marks': [{'k':'circle|arrow|cross|line|text|strike', 'at':秒, 'p':(u,v) or 'px':(x,y), ...}]  p は1枚目のプリントの中の位置 0-1
  'desk': 番号（同じ番号のショットは紙の位置とテープがつながる）。マークの 'seed' をそろえて 'dur':0 にすると、前のショットの赤ペンの跡が残る
  'peel': {'to': 画像キー, 'at':秒, 'dur':秒}  絵の具がはがれて下の絵が出る
動きは12コマ/秒（コマ撮り）。場面はパッと切りかえる（溶かさない）。
"""
import sys, os, math, random, subprocess, wave, importlib.util, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
W, H, FPS = 1080, 1920, 12
HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('cfg', sys.argv[1]); C = importlib.util.module_from_spec(spec); spec.loader.exec_module(C)
CD = os.path.dirname(os.path.abspath(sys.argv[1])); OUT = sys.argv[2]
opt = dict(a[2:].split('=', 1) for a in sys.argv[3:] if a.startswith('--'))
FB = os.path.join(HERE, 'fonts', 'YujiSyuku-Regular.ttf'); FP = os.path.join(HERE, 'fonts', 'KleeOne-SemiBold.ttf')
IM = {k: Image.open(os.path.join(CD, v)).convert('RGB') for k, v in C.IMAGES.items()}
INK = getattr(C, 'INK', (28, 25, 24)); RED = getattr(C, 'RED', (204, 38, 30)); SS = 2
rs = np.random.RandomState(getattr(C, 'SEED', 7))

def noise(w, h, cell, r=rs):
    a = r.rand(h // cell + 3, w // cell + 3).astype(np.float32)
    return np.asarray(Image.fromarray(a).resize((w, h), Image.BICUBIC))
def paper():
    base = np.array(getattr(C, 'PAPER', (232, 225, 210)), np.float32)
    g = (noise(W + 80, H + 80, 620) - .5) * 9 + (noise(W + 80, H + 80, 3) - .5) * 9 + rs.randn(H + 80, W + 80) * 4.2
    yy, xx = np.mgrid[0:H + 80, 0:W + 80]; g -= ((xx / W - .42) ** 2 + (yy / H - .4) ** 2) * 42
    im = Image.fromarray(np.clip(base + g[..., None], 0, 255).astype(np.uint8)); d = ImageDraw.Draw(im, 'RGBA')
    for _ in range(90):
        x, y = rs.randint(0, W + 80), rs.randint(0, H + 80); l = rs.randint(5, 26); a = rs.rand() * 6.28
        d.line([x, y, x + l * math.cos(a), y + l * math.sin(a)], fill=(110, 95, 75, rs.randint(20, 60)), width=1)
    return im
PAPER = paper()

def crop(k, c):
    im = IM[k]; return im.crop((int(c[0] * im.width), int(c[1] * im.height), int(c[2] * im.width), int(c[3] * im.height)))
def make_print(art, w, tape=True, seed=0):
    r = random.Random(seed); h = int(art.height * w / art.width); a = art.resize((w, h), Image.LANCZOS)
    b = int(w * .022) + 6; P = Image.new('RGBA', (w + 2 * b + 120, h + 2 * b + 120), (0, 0, 0, 0))
    sh = Image.new('L', P.size, 0); ImageDraw.Draw(sh).rectangle([66, 72, 66 + w + 2 * b, 74 + h + 2 * b], fill=120)
    P.putalpha(sh.filter(ImageFilter.GaussianBlur(13)))
    d = ImageDraw.Draw(P); d.polygon([(60, 61), (60 + w + 2 * b, 59), (62 + w + 2 * b, 60 + h + 2 * b), (59, 62 + h + 2 * b)], fill=(250, 247, 239, 255))
    P.paste(a, (60 + b, 60 + b))
    if tape:
        for (tx, ty, an) in ((60 + w * .1, 62, -7 + r.random() * 8), (60 + w * .93, 66, 5 + r.random() * 9)):
            T = Image.new('RGBA', (190, 52), (222, 205, 160, 172)); td = ImageDraw.Draw(T)
            for q in range(0, 52, 6): td.line([0, q, r.randint(2, 6), q + 3], fill=(0, 0, 0, 0), width=4); td.line([190 - r.randint(2, 6), q, 190, q + 3], fill=(0, 0, 0, 0), width=4)
            T = T.rotate(an, expand=True, resample=Image.BICUBIC); P.alpha_composite(T, (max(0, int(tx - T.width / 2)), max(0, int(ty - T.height / 2))))
    return P, 60 + b, w, h

def glyphs(lines, size, font, seed, jitter=1.0):
    """1字ずつ、少しだけ大きさ・傾き・高さを変えた文字の一覧"""
    r = random.Random(seed); out = []; y = 0
    while True:
        ws = [sum(ImageFont.truetype(font, size).getlength(c) for c in ln) for ln in lines]
        if max(ws) <= getattr(C, 'TW', 960): break
        size -= 2
    for ln, lw in zip(lines, ws):
        x = -lw / 2 + r.uniform(-14, 14) * jitter; dr = r.uniform(-.018, .012) * jitter
        for c in ln:
            s = int(size * (1 + r.uniform(-.055, .065) * jitter)); f = ImageFont.truetype(font, s * SS); w = ImageFont.truetype(font, size).getlength(c)
            out.append((c, f, x + w / 2, y + size * .6 + dr * x + r.uniform(-.03, .03) * size * jitter, r.uniform(-3.2, 2.6) * jitter, s)); x += w
        y += size * 1.34
    return out, y
_gc = {}
def glyph_img(c, f, s, rot, color, sw):
    k = (c, s, round(rot, 2), color, sw)
    if k not in _gc:
        z = int(s * SS * 1.7); g = Image.new('L', (z, z), 0); ImageDraw.Draw(g).text((z / 2, z / 2), c, font=f, fill=255, anchor='mm', stroke_width=int(sw * SS))
        a = np.asarray(g.rotate(rot, resample=Image.BICUBIC).resize((z // SS, z // SS), Image.LANCZOS), np.float32)
        h_, w_ = a.shape; n = noise(w_, h_, 5, np.random.RandomState(ord(c) % 997 + s)); a = a * np.clip(.80 + .5 * n, 0, 1)  # インクのむら
        o = Image.new('RGBA', (w_, h_), color + (0,)); o.putalpha(Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))); _gc[k] = o
    return _gc[k]
def write(fr, lines, size, cx, ty, prog, color, font, seed, sw=0, rot=0, jitter=1.0):
    G, _ = glyphs(lines, size, font, seed, jitter); n = len(G) * prog; rr = math.radians(rot)
    for i, (c, f, x, y, a, s) in enumerate(G):
        if i >= n: break
        g = glyph_img(c, f, s, a - rot, color, sw); X = cx + x * math.cos(rr) - y * math.sin(rr); Y = ty + y * math.cos(rr) + x * math.sin(rr)
        fr.paste(g, (int(X - g.width / 2), int(Y - g.height / 2)), g)

def stroke(fr, pts, prog, color, wid, seed):
    """手で引いた線：太さがゆれ、少しはみ出す"""
    L_ = sum(math.dist(a, b) for a, b in zip(pts, pts[1:])); k_ = max(1, math.ceil(L_ / len(pts) / max(1.5, wid * .22)))
    if k_ > 1: pts = [(a[0] + (b[0] - a[0]) * q / k_, a[1] + (b[1] - a[1]) * q / k_) for a, b in zip(pts, pts[1:]) for q in range(k_)] + [pts[-1]]
    n = max(2, int(len(pts) * prog)); r = np.random.RandomState(seed); P = pts[:n]
    xs = [p[0] for p in P]; ys = [p[1] for p in P]; m = int(wid * 2 + 8); x0, y0 = int(min(xs)) - m, int(min(ys)) - m; w, h = int(max(xs)) - x0 + m, int(max(ys)) - y0 + m
    L = Image.new('L', (w * SS, h * SS), 0); d = ImageDraw.Draw(L); wob = np.interp(np.arange(len(pts)), np.linspace(0, len(pts), 9), r.uniform(.72, 1.2, 9))
    for i, (x, y) in enumerate(P):
        q = wid * wob[i] * min(1, .45 + i / 7) * .5 * SS; X, Y = (x - x0) * SS, (y - y0) * SS; d.ellipse([X - q, Y - q, X + q, Y + q], fill=232)
    L = L.resize((w, h), Image.LANCZOS); o = Image.new('RGBA', (w, h), color + (0,)); o.putalpha(L); fr.paste(o, (x0, y0), o)
def lerp(a, b, n, r, bow=.05):
    dx, dy = b[0] - a[0], b[1] - a[1]; k = r.uniform(-bow, bow); pts = []
    for i in range(n):
        t = i / (n - 1); s = math.sin(t * math.pi) * k; pts.append((a[0] + dx * t - dy * s + r.uniform(-.8, .8), a[1] + dy * t + dx * s + r.uniform(-.8, .8)))
    return pts
def mark(fr, m, t, loc, boil, seed):
    dt = t - m.get('at', 0)
    if dt < 0: return
    pr = min(1, (dt + 1 / FPS) / m.get('dur', .35)) if m.get('dur', .35) else 1; col = m.get('color', RED); wd = m.get('wid', 11); r = random.Random(seed * 31 + boil)
    p = m.get('px') or loc(*m['p']); k = m['k']
    if k == 'circle':
        rx, ry = m.get('r', (90, 60)); a0 = m.get('a0', -2.2); q = random.Random(seed); kx = q.uniform(.9, 1.06); N = 150
        pts = [(p[0] + rx * (1 + .10 * math.sin(i / N * 5 + seed) + .20 * i / N) * kx * math.cos(a0 + 7.3 * i / N) + r.uniform(-.7, .7), p[1] + ry * (1 + .06 * math.cos(i / N * 4) + .22 * i / N) * math.sin(a0 + 7.3 * i / N) + r.uniform(-.7, .7)) for i in range(N)]
        stroke(fr, pts, pr, col, wd, seed)
    elif k in ('line', 'strike'):
        b = m.get('to'); b = loc(*b) if m.get('p') else b; q = random.Random(seed); pts = lerp(p, b, 90, q)
        if k == 'strike': pts += lerp(b, (p[0] + 12, p[1] + 20), 90, q)
        stroke(fr, pts, pr, col, wd, seed)
    elif k == 'arrow':
        b = m['to']; b = loc(*b) if m.get('top') else b; q = random.Random(seed); pts = lerp(p, b, 90, q, .22)
        a = math.atan2(pts[-1][1] - pts[-14][1], pts[-1][0] - pts[-14][0]); L = m.get('head', 52)
        for s in (2.55, -2.45): stroke(fr, lerp(b, (b[0] + L * math.cos(a + s), b[1] + L * math.sin(a + s)), 24, q), 1, col, wd, seed + 1) if pr >= 1 else None
        stroke(fr, pts, pr, col, wd, seed)
    elif k == 'cross':
        R = m.get('r', 200); q = random.Random(seed)
        stroke(fr, lerp((p[0] - R, p[1] - R * .9), (p[0] + R * 1.05, p[1] + R), 90, q), min(1, pr * 2), col, wd, seed)
        if pr > .5: stroke(fr, lerp((p[0] + R * .95, p[1] - R), (p[0] - R * 1.02, p[1] + R * .92), 90, q), min(1, pr * 2 - 1), col, wd, seed + 3)
    elif k == 'text':
        write(fr, m['t'], m.get('size', 64), p[0], p[1], pr, col, FP if m.get('pen', True) else FB, seed, m.get('sw', 2), m.get('rot', -3), .8)

def peel_maps(w, h, seed=3):
    """はがれる順番：細かいかけら（ボロノイ）ごとに時刻をずらす"""
    r = np.random.RandomState(seed); s = 4; gw, gh = w // s + 1, h // s + 1; n = 520; P = r.rand(n, 2) * [gw, gh]
    yy, xx = np.mgrid[0:gh, 0:gw]; wx = xx + (noise(gw, gh, 9, r) - .5) * 9; wy = yy + (noise(gw, gh, 9, r) - .5) * 9
    best = np.full((gh, gw), 1e9); idx = np.zeros((gh, gw), int)
    for i, (px, py) in enumerate(P):
        d = (wx - px) ** 2 + (wy - py) ** 2; m = d < best; best[m] = d[m]; idx[m] = i
    f = np.array([gw * .58, gh * .5]); T = np.hypot((P[:, 0] - f[0]) / gw, (P[:, 1] - f[1]) / gh); T = T / T.max() * .78 + r.rand(n) * .2
    return T, idx, P * s
def peeled(top, under, pr, maps, t):
    if pr <= 0: return top
    T, idx, P = maps; M = Image.fromarray(((T[idx] < pr) * 255).astype(np.uint8)).resize(top.size, Image.BICUBIC).filter(ImageFilter.GaussianBlur(1.2)).point(lambda v: 255 if v > 128 else 0)
    im = Image.composite(under, top, M)
    if pr < 1.05:
        e = ImageChops.subtract(M.filter(ImageFilter.MaxFilter(5)), M); sh = ImageChops.offset(M, 5, 7); sh = ImageChops.subtract(M, sh).filter(ImageFilter.GaussianBlur(3))
        im = Image.composite(Image.new('RGB', im.size, (30, 22, 12)), im, sh.point(lambda v: int(v * .6))); im = Image.composite(Image.new('RGB', im.size, (226, 212, 176)), im, e.point(lambda v: int(v * .7)))
        for i in np.where((T < pr) & (T > pr - .16))[0]:  # 落ちていくかけら
            q = (pr - T[i]) / .16; x, y = P[i]; z = int(34 + (i % 5) * 9); x0, y0 = int(x - z / 2), int(y - z / 2)
            if x0 < 0 or y0 < 0 or x0 + z > top.width or y0 + z > top.height: continue
            fl = top.crop((x0, y0, x0 + z, y0 + z)).convert('RGBA'); k = Image.new('L', (z, z), 0); rr = random.Random(int(i)); ImageDraw.Draw(k).polygon([(z / 2 + z * .48 * rr.uniform(.5, 1) * math.cos(a), z / 2 + z * .48 * rr.uniform(.5, 1) * math.sin(a)) for a in np.arange(0, 6.28, .9)], fill=255)
            fl.putalpha(k); fl = fl.rotate(q * (200 if i % 2 else -170), expand=True); sh2 = Image.new('RGBA', fl.size, (0, 0, 0, 0)); sh2.putalpha(fl.split()[3].point(lambda v: int(v * .4)))
            X, Y = int(x0 + (i % 7 - 3) * 14 * q), int(y0 + 420 * q * q); im.paste(sh2, (X + 7, Y + 10), sh2); im.paste(fl, (X, Y), fl)
    return im

shots = [s for s in C.SLIDES if not s.get('mock')]; DUR = list(C.DUR); starts = np.cumsum([0] + DUR); TOTAL = float(starts[-1]) + getattr(C, 'END', 0)
_pc = {}; _mp = {}
def frame(i, t):
    s = shots[i]; fi = int(round(t * FPS)); boil = fi // 2
    r = random.Random(i * 1000 + fi // 3); dk = s.get('desk', i); ox, oy = 40 + r.randint(-2, 2) + (dk * 17) % 23 - 11, 40 + r.randint(-2, 2) + (dk * 29) % 31 - 15
    fr = PAPER.crop((ox, oy, ox + W, oy + H)).copy(); loc0 = None
    for j, p in enumerate(s.get('prints', [])):
        if t < p.get('at', 0): continue
        pe = s.get('peel') if j == 0 else None; pr = max(0, (t - pe['at']) / pe['dur']) * 1.06 if pe else 0; key = (i, j, 'p' if not pe else round(pr, 3))
        if key not in _pc:
            art = crop(p['img'], p['crop']); w = p['w']; h = int(art.height * w / art.width); art = art.resize((w, h), Image.LANCZOS)
            if pe:
                if (i, j) not in _mp: _mp[(i, j)] = peel_maps(w, h)
                art = peeled(art, crop(pe['to'], p['crop']).resize((w, h), Image.LANCZOS), pr, _mp[(i, j)], t)
            _pc[key] = make_print(art, w, p.get('tape', True), s.get('desk', i) * 7 + j)
        P, b, w, h = _pc[key]; an = p.get('rot', 0) + r.uniform(-.10, .10); z = 1.0; cx, cy = p['c'][0] + r.uniform(-1.2, 1.2), p['c'][1] + r.uniform(-1.2, 1.2)
        q = t - p.get('at', 0)
        if p.get('slap') and q < .17: z = 1.10 - .10 * q / .17; an += 2.2 * (1 - q / .17)  # ぺたっと置く
        R = P.rotate(an, expand=True, resample=Image.BICUBIC)
        if z != 1: R = R.resize((int(R.width * z), int(R.height * z)), Image.BILINEAR)
        fr.paste(R, (int(cx - R.width / 2), int(cy - R.height / 2)), R)
        if j == 0 or p.get('loc'):
            ra = -math.radians(an)
            def loc0(u, v, cx=cx, cy=cy, w=w, h=h, ra=ra, z=z):
                x, y = (u - .5) * w * z, (v - .5) * h * z; return (cx + x * math.cos(ra) - y * math.sin(ra), cy + x * math.sin(ra) + y * math.cos(ra))
    if s.get('t'):
        wr = s.get('wr', .5); at = s.get('tat', 0)
        if t >= at: write(fr, s['t'], s.get('size', 110), s.get('tx', W / 2), s.get('ty', 260), 1 if not wr else min(1, (t - at + 1 / FPS) / wr), s.get('color', INK), FB, i + 11, s.get('sw', 2.4), s.get('rot', -1))
    for j, m in enumerate(s.get('marks', [])): mark(fr, m, t, loc0, boil, m.get('seed', i * 50 + j))
    return fr
def at(T):
    i = min(int(np.searchsorted(starts, T + 1e-6, side='right') - 1), len(shots) - 1); return frame(i, T - starts[i])

if 'still' in opt:
    a, b = opt['still'].split(':', 1); at(float(a)).save(b, quality=93); raise SystemExit
# 音：紙を置く音・ペンの音（自作。曲は投稿時に Instagram の音楽が付く）
sr = 44100; buf = np.zeros(int(TOTAL * sr) + sr, np.float32); ra = np.random.RandomState(5)
def add(T, a): o = int(T * sr); buf[o:o + len(a)] += a[:len(buf) - o]
def band(n, lo, hi):
    F = np.fft.rfft(ra.randn(n)); f = np.fft.rfftfreq(n, 1 / sr); F[(f < lo) | (f > hi)] = 0; x = np.fft.irfft(F, n); return (x / (np.abs(x).max() + 1e-9)).astype(np.float32)
for i, s in enumerate(shots):
    n = int(.16 * sr); e = np.exp(-np.arange(n) / sr * 34); add(starts[i], (band(n, 90, 900) * .8 + band(n, 1500, 5000) * .25) * e * (.75 if i == 0 else .42))
    ev = [(m.get('at', 0), m.get('dur', .35)) for m in s.get('marks', [])] + ([(s.get('tat', 0), s['wr'])] if s.get('wr', .5) and s.get('t') and 'wr' in s else [])
    for a, d_ in ev:
        if d_:
            n = int(d_ * sr); add(starts[i] + a, band(n, 1800, 7000) * .15 * (.55 + .45 * np.abs(np.sin(np.arange(n) / sr * 2 * np.pi * 6))) * np.minimum(1, np.arange(n)[::-1] / 900))
    if s.get('peel'):
        for _ in range(46): n = int(.03 * sr); add(starts[i] + s['peel']['at'] + ra.rand() * s['peel']['dur'], band(n, 900, 8000) * np.exp(-np.arange(n) / sr * 120) * (.1 + ra.rand() * .22))
wv = OUT + '.mix.wav'; w_ = wave.open(wv, 'wb'); w_.setnchannels(1); w_.setsampwidth(2); w_.setframerate(sr); w_.writeframes((np.clip(buf[:int(TOTAL * sr)], -1, 1) * 24000).astype(np.int16).tobytes()); w_.close()
ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', wv, '-shortest', '-r', '30', '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '128k', '-movflags', '+faststart', OUT], stdin=subprocess.PIPE)
for f in range(int(round(TOTAL * FPS))): ff.stdin.write(at(f / FPS).tobytes())
ff.stdin.close(); ff.wait(); print(OUT, round(TOTAL, 1), 's')
