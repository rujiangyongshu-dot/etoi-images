"""ETOI 読み解きリール（絵画深読み型, 2026-11-20）
細部へゆっくり寄るカメラ＋中央の字幕。音は付けない（無音トラック）。曲は投稿時に Instagram の音楽ライブラリから付ける。
usage: python3 reel2.py CONFIG.py OUT.mp4
  CONFIG.py は etoi_carousel の cfg（IMAGES / SLIDES の cam と t / CATEGORY）。画像パスは cfg の場所から読む。
"""
import sys, os, subprocess, importlib.util, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
Image.MAX_IMAGE_PIXELS = None
W, H, FPS = 1080, 1920, 30
HERE = os.path.dirname(os.path.abspath(__file__))
def _f(n):
    for d in ['/usr/share/fonts/opentype/noto/', HERE + '/fonts/', os.path.expanduser('~/etoi/fonts/')]:
        if os.path.exists(d + n): return d + n
    raise SystemExit('font not found ' + n)
serif = lambda s: ImageFont.truetype(_f('NotoSerifCJK-SemiBold.ttc'), s, index=0)
bold = lambda s: ImageFont.truetype(_f('NotoSerifCJK-Bold.ttc') if os.path.exists('/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc') else _f('NotoSerifCJK-SemiBold.ttc'), s, index=0)

spec = importlib.util.spec_from_file_location('cfg', sys.argv[1]); C = importlib.util.module_from_spec(spec); spec.loader.exec_module(C)
OUT = sys.argv[2]; CFGDIR = os.path.dirname(os.path.abspath(sys.argv[1]))
SRC = {}
for k, v in C.IMAGES.items():
    im = Image.open(os.path.join(CFGDIR, os.path.expanduser(v))).convert('RGB')
    s = 3600 / max(im.size)
    if s < 1: im = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)
    SRC[k] = im

def view(k, cx, cy, h):
    im = SRC[k]; iw, ih = im.size; vh = h * ih; vw = vh * W / H
    if vw > iw: vw = iw; vh = vw * H / W
    if vh > ih:  # 画面に収まらない → ぼかし背景＋全体
        s = W / iw; fg = im.resize((W, int(ih * s)), Image.BILINEAR)
        k2 = H / ih * 1.1; bg = im.resize((int(iw * k2), int(ih * k2)), Image.BILINEAR)
        bg = bg.crop(((bg.width - W) // 2, (bg.height - H) // 2, (bg.width - W) // 2 + W, (bg.height - H) // 2 + H)).filter(ImageFilter.GaussianBlur(40))
        bg = Image.eval(bg, lambda v: int(v * .4)); bg.paste(fg, (0, (H - fg.height) // 2)); return bg
    px = min(max(cx * iw, vw / 2), iw - vw / 2); py = min(max(cy * ih, vh / 2), ih - vh / 2)
    return im.resize((W, H), Image.BILINEAR, box=(px - vw / 2, py - vh / 2, px + vw / 2, py + vh / 2))

def caption(lines, size=54, y=None, font=serif):
    f = font(size)
    while max(f.getlength(x) for x in lines) > 940: size -= 2; f = font(size)
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); lh = int(size * 1.55)
    blk = len(lines) * lh - (lh - size); y0 = int((y or H * .5) - blk / 2)
    for i, ln in enumerate(lines): d.text((W / 2, y0 + i * lh), ln, font=f, fill=(255, 255, 255, 255), anchor='ma')
    a = lay.split()[3].filter(ImageFilter.GaussianBlur(9))
    sh = Image.fromarray(np.clip(np.asarray(a, dtype=np.float32) * 2.6, 0, 210).astype(np.uint8))
    out = Image.new('RGBA', (W, H), (0, 0, 0, 0)); out.putalpha(sh); return Image.alpha_composite(out, lay)

def endcard(k):
    im = Image.new('RGB', (W, H), (20, 18, 16)); src = SRC[k]
    s = min(820 / src.width, 1000 / src.height); art = src.resize((int(src.width * s), int(src.height * s)), Image.LANCZOS)
    fw, fh = art.width + 48, art.height + 48; x = (W - fw) // 2; y = 420 + (1000 - art.height) // 2 - 24
    d = ImageDraw.Draw(im); d.rectangle([x, y, x + fw, y + fh], fill=(150, 122, 70)); d.rectangle([x + 12, y + 12, x + fw - 12, y + fh - 12], fill=(240, 236, 226)); im.paste(art, (x + 24, y + 24))
    d.text((W / 2, 250), 'ETOI｜名画の読み方', font=serif(44), fill=(236, 231, 220), anchor='ma')
    end1 = getattr(C, 'ENDCARD', '全10枚の解説は、プロフィールの投稿で')
    fe1 = serif(40); rows = [end1]  # 長い一言は画面幅（940px）に収まるよう句読点で折り返す（11/24 はみ出し修正）
    while max(fe1.getlength(r) for r in rows) > 940 and len(rows) < 3:
        r = rows.pop(); cut = [i + 1 for i, ch in enumerate(r) if ch in '。、' and 0 < i + 1 < len(r)]
        k = min(cut, key=lambda i: abs(i - len(r) / 2)) if cut else len(r) // 2
        rows += [r[:k], r[k:]]
    for k, r in enumerate(rows): d.text((W / 2, y + fh + 80 + k * 56), r, font=fe1, fill=(236, 231, 220), anchor='ma')
    d.text((W / 2, y + fh + 150 + (len(rows) - 1) * 56), getattr(C, 'ENDCARD2', '答えのない世界で、自分の答えを描く。'), font=serif(getattr(C, 'ENDCARD2_SIZE', 30)), fill=(236, 220, 170) if hasattr(C, 'ENDCARD2') else (180, 172, 160), anchor='ma')
    return im

shots = [s for s in C.SLIDES if not s.get('mock')]
mock = next((s for s in C.SLIDES if s.get('mock')), shots[0])
DUR = list(getattr(C, 'DUR', None) or ([3.4] + [3.6] * (len(shots) - 2) + [4.2]))
# 2026-11-28 オーナー決定：参考リールに合わせてテンポ1.1倍（2コマ目以降の尺を約1割短く。1コマ目の部屋の画像はそのまま）
# 2026-11-30 オーナー決定：速すぎて意味が分からないまま次へ進まれるのを防ぐ。1.1倍はやめ（PACE=1.0）、
# 各ショットは「読み切れる長さ」を下限にする（日本語 READ_CPS=6.5字/秒＋1.0秒）。最後の言葉のショットは余韻 +1.5秒。
PACE = getattr(C, 'PACE', 1.0); DUR = [d if i == 0 else round(d * PACE, 2) for i, d in enumerate(DUR)]
_cps = getattr(C, 'READ_CPS', 6.5)
_last = max([i for i, s in enumerate(shots) if s.get('t') and not s.get('mock')] or [0])
for i, s in enumerate(shots):
    if i == 0 or not s.get('t') or i >= len(DUR): continue
    _n = sum(len(x) for x in (s['t'] if isinstance(s['t'], list) else [s['t']]))
    _need = 1.0 + _n / _cps + (1.5 if i == _last else 0)
    if s.get('hook'): _need = max(1.6, min(_need, 2.4))
    DUR[i] = round(max(DUR[i], _need), 2)
XF = getattr(C, 'XF', 0.5); END = getattr(C, 'END', 3.0); ZOOM = getattr(C, 'ZOOM', 1.18)
ease = lambda t: t * t * (3 - 2 * t)
layers = []
for i, s in enumerate(shots):
    if i == 0 or s.get('hook'):  # 'hook':True＝1ショット目と同じ見せ方（部屋の画像の次に同じフックを続ける）
        cat = getattr(C, 'CATEGORY', '')
        L = caption(s['t'], size=s.get('size', getattr(C, 'HSIZE', 68)), y=H * getattr(C, 'HOOK_Y', .5), font=bold)
        if cat:
            _hs = s.get('size', getattr(C, 'HSIZE', 68)); _hb = H * getattr(C, 'HOOK_Y', .5) + (len(s['t']) * int(_hs * 1.55) - (int(_hs * 1.55) - _hs)) / 2
            dd = ImageDraw.Draw(L); dd.text((W / 2, max(H * getattr(C, 'HOOK_Y', .5) + 190, _hb + 45)), 'ETOI ｜ ' + cat, font=serif(32), fill=(236, 231, 220, 230), anchor='ma')
    else:
        L = caption(s['t'], size=s.get('size', getattr(C, 'TSIZE', 54)), y=(H * .5) if s.get('mid') else ((H * .66) if s.get('en') else (H * .5)))
    en = s.get('en')
    if en:  # 英語の小さな字幕（2026-11-20）。日本語の下、リールの操作ボタンにかからない高さ
        dd = ImageDraw.Draw(L); fe = ImageFont.truetype(_f('NotoSansCJK-Medium.ttc'), 30, index=0)
        words = en.split(' '); rows = ['']
        for w in words:
            t = (rows[-1] + ' ' + w).strip()
            if dd.textlength(t, font=fe) <= 900: rows[-1] = t
            else: rows.append(w)
        _hs = s.get('size', getattr(C, 'HSIZE', 68)); _hb = H * getattr(C, 'HOOK_Y', .5) + (len(s['t']) * int(_hs * 1.55) - (int(_hs * 1.55) - _hs)) / 2
        ey = max(H * getattr(C, 'HOOK_Y', .5) + 260, _hb + 115) if (i == 0 or s.get('hook')) else ((H * .5 + 135) if s.get('mid') else (H * .66 + 135))
        for k, r in enumerate(rows[:2]):
            dd.text((W / 2, ey + k * 42), r, font=fe, fill=(232, 226, 214, 225), anchor='ma', stroke_width=2, stroke_fill=(0, 0, 0, 120))
    layers.append(L)

def ring_xy(k, cx, cy, h, rx, ry):  # 画像上の点 (rx,ry) が画面のどこに来るか（view と同じ計算）
    im = SRC[k]; iw, ih = im.size; vh = h * ih; vw = vh * W / H
    if vw > iw: vw = iw; vh = vw * H / W
    px = min(max(cx * iw, vw / 2), iw - vw / 2); py = min(max(cy * ih, vh / 2), ih - vh / 2)
    return ((rx * iw - (px - vw / 2)) / vw * W, (ry * ih - (py - vh / 2)) / vh * H)

def shot_frame(i, t):  # t: 0..1 within shot
    s = shots[i]; cx, cy, h = s['cam']
    # ゆっくり寄る（1.18倍→1.0倍）、少し横に流す
    z = ZOOM - (ZOOM - 1.0) * ease(t); dx = (0.012 if i % 2 else -0.012) * (1 - ease(t))
    fr = Image.new('RGB', (W, H), (14, 13, 12)) if s.get('img') is None else view(s['img'], cx + dx, cy, min(h * z, 1.0))
    a = 1.0 if (i == 0 or s.get('hook')) else min(1, t * DUR[i] / 0.3)  # 1枚目は最初のコマから文字を出す
    L = layers[i] if a >= 1 else Image.fromarray((np.asarray(layers[i]) * np.array([1, 1, 1, a])).astype(np.uint8))
    fr = fr.convert('RGBA')
    if getattr(C, 'SCRIM', 0) and s.get('img') and s.get('t'):  # 明るい絵で字幕を読みやすくする暗い帯（cfg に SCRIM=0.0〜1.0 と書いたときだけ。2026-12-03）
        global _SCRIM
        if '_SCRIM' not in globals():
            g = np.zeros((H, W), np.float32); ys = np.arange(H) / H
            band = np.clip(1 - np.abs(ys - 0.69) / 0.2, 0, 1) ** 0.8
            g[:] = (band * 255 * float(C.SCRIM))[:, None]
            _SCRIM = Image.merge('RGBA', [Image.new('L', (W, H), 0)] * 3 + [Image.fromarray(g.astype(np.uint8))])
        fr = Image.alpha_composite(fr, _SCRIM)
    if s.get('ring') and s.get('img'):  # 'ring':(x,y,半径px) 絵の中の一点を金の円で示す（v4）
        rx, ry, rr = s['ring']; X, Y = ring_xy(s['img'], cx + dx, cy, min(h * z, 1.0), rx, ry)
        ra = max(0.0, min(1.0, (t * DUR[i] - 0.35) / 0.35))
        if ra > 0:
            R = Image.new('RGBA', (W, H), (0, 0, 0, 0)); rd = ImageDraw.Draw(R)
            rd.ellipse([X - rr, Y - rr, X + rr, Y + rr], outline=(232, 196, 110, int(235 * ra)), width=7)
            fr = Image.alpha_composite(fr, R)
    return Image.alpha_composite(fr, L).convert('RGB')

VO = None
if any(x.get('vo') for x in shots):  # ナレーション（v4・2026-11-24）：各ショットの 'vo' を読み上げ、その長さに合わせて尺を延ばす
    import wave
    SPEED = getattr(C, 'VO_SPEED', 1.05); clips = []
    VD = os.path.join(CFGDIR, 'vo') if os.path.isdir(os.path.join(CFGDIR, 'vo')) else None  # VOICEVOX 青山龍星の音声（vo/00.wav…）があれば優先
    for k2, x in enumerate(shots):
        if x.get('vo'):
            if VD and os.path.exists(os.path.join(VD, '%02d.wav' % k2)):
                w_ = wave.open(os.path.join(VD, '%02d.wav' % k2)); sr_ = w_.getframerate(); a_ = np.frombuffer(w_.readframes(w_.getnframes()), np.int16).astype(np.float32)
                if w_.getnchannels() == 2: a_ = a_.reshape(-1, 2).mean(1)
            else:
                import pyopenjtalk; a_, sr_ = pyopenjtalk.tts(x['vo'], speed=SPEED); a_ = a_.astype(np.float32)
            if not x.get('vo_free'): DUR[k2] = max(DUR[k2], len(a_) / sr_ + getattr(C, 'VO_GAP', 0.55))  # 'vo_free'：尺を延ばさず次のショットにまたがって読む（部屋の画像は約1秒のまま）
            clips.append((k2, a_, sr_))
    st_ = np.cumsum([0] + DUR); tot_ = sum(DUR) + END; sr_ = clips[0][2]
    buf = np.zeros(int(tot_ * sr_) + sr_, np.float32)
    for k2, a_, _ in clips:
        o = int((st_[k2] + 0.2) * sr_); buf[o:o + len(a_)] += a_
    buf = np.clip(buf / (np.abs(buf).max() + 1) * 26000, -32768, 32767).astype(np.int16)
    VO = OUT + '.vo.wav'; w_ = wave.open(VO, 'wb'); w_.setnchannels(1); w_.setsampwidth(2); w_.setframerate(sr_); w_.writeframes(buf.tobytes()); w_.close()
total = sum(DUR) + END
if getattr(C, 'IMPACT', True):  # 2026-11-28 オーナー：最初の0.5〜1秒で音で手を止める。品のある低い一音（自作の合成音・権利フリー）を冒頭に入れる
    import wave
    sri = 44100; n = int(total * sri) + sri; buf2 = np.zeros(n, np.float32)
    if VO:
        w_ = wave.open(VO); sv = w_.getframerate(); v = np.frombuffer(w_.readframes(w_.getnframes()), np.int16).astype(np.float32)
        v = np.interp(np.arange(0, len(v) * sri / sv) * sv / sri, np.arange(len(v)), v); buf2[:min(n, len(v))] += v[:n]
    t = np.arange(int(1.6 * sri)) / sri
    hit = (np.sin(2 * np.pi * 49 * t) * np.exp(-2.6 * t) + 0.55 * np.sin(2 * np.pi * 98 * t) * np.exp(-3.5 * t)
           + 0.22 * (np.sin(2 * np.pi * 392 * t) + 0.45 * np.sin(2 * np.pi * 784 * t) + 0.2 * np.sin(2 * np.pi * 1176 * t)) * np.exp(-2.2 * t))
    hit *= np.minimum(1, t / 0.008)
    buf2[:len(hit)] += hit / np.abs(hit).max() * 15000
    buf2 = np.clip(buf2, -32768, 32767).astype(np.int16)
    VO = OUT + '.mix.wav'; w_ = wave.open(VO, 'wb'); w_.setnchannels(1); w_.setsampwidth(2); w_.setframerate(sri); w_.writeframes(buf2.tobytes()); w_.close()
ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                       *(['-i', VO] if VO else ['-f', 'lavfi', '-i', 'anullsrc=r=44100:cl=stereo']), '-shortest', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20',
                       '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '64k', '-movflags', '+faststart', OUT], stdin=subprocess.PIPE)
starts = np.cumsum([0] + DUR)
ec = endcard(mock['img'])
n = int(total * FPS)
for f in range(n):
    T = f / FPS
    i = int(np.searchsorted(starts, T, side='right') - 1)
    if i >= len(shots):
        a = min(1, (T - starts[-1]) / 0.6)
        fr = Image.blend(shot_frame(len(shots) - 1, 1.0), ec, a) if a < 1 else ec
    else:
        t = (T - starts[i]) / DUR[i]; fr = shot_frame(i, t)
        if i + 1 < len(shots) and T > starts[i + 1] - XF:
            b = (T - (starts[i + 1] - XF)) / XF; fr = Image.blend(fr, shot_frame(i + 1, 0.0), ease(b))
    ff.stdin.write(fr.tobytes())
ff.stdin.close(); ff.wait()
print(OUT, round(total, 1), 's')
