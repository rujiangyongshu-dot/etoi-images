"""リールの表紙（9:16）を部屋の画像から作る（制作基準 v3・2026-11-23）。動画には部屋の画像を入れず、表紙だけにする。
python3 tools/cover.py rooms/NN/room.jpg reels/RID/cover.jpg "1行目" "2行目" ["English line"]"""
import sys, os
from PIL import Image, ImageDraw, ImageFont
W, H = 1080, 1920
def _f(n):
    for d in ['/usr/share/fonts/opentype/noto/', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fonts/')]:
        if os.path.exists(d + n): return d + n
    raise SystemExit('font not found: ' + n)
args = sys.argv[1:]
series = next((a.split('=', 1)[1] for a in args if a.startswith('--series=')), None)  # 2026-12-16 シリーズ名（フォローの理由）
src, out, *txt = [a for a in args if not a.startswith('--series=')]
en = txt[2] if len(txt) > 2 else None
lines = [x for x in txt[:2] if x]
im = Image.open(src).convert('RGB'); s = max(W / im.width, H / im.height)
im = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)
im = im.crop(((im.width - W) // 2, (im.height - H) // 2, (im.width - W) // 2 + W, (im.height - H) // 2 + H)).convert('RGBA')
g = Image.new('L', (1, H))
for y in range(H): g.putpixel((0, y), int(200 * max(0, (y - H * .45) / (H * .55)) ** 1.2))
im = Image.alpha_composite(im, Image.merge('RGBA', [Image.new('L', (W, H), 0)] * 3 + [g.resize((W, H))]))
d = ImageDraw.Draw(im); size = 150 if len(lines) == 1 else (165 if max(len(x) for x in lines) <= 7 else 130)  # 1行なら大きく（11/23 オーナー：ドンと見せる）
bf = lambda z: ImageFont.truetype(_f('NotoSansCJK-Bold.ttc'), z, index=0)
f = bf(size)
while max(f.getlength(x) for x in lines) > 980: size -= 2; f = bf(size)
y0 = int(H * .64); lh = int(size * 1.35)
for i, ln in enumerate(lines):
    d.text((W / 2, y0 + i * lh), ln, font=f, fill='white', anchor='ma', stroke_width=3, stroke_fill=(0, 0, 0))
if en:  # 長い英語は幅に収まるように折り返す（2026-12-07）
    fe = ImageFont.truetype(_f('NotoSansCJK-Medium.ttc'), 30, index=0); rows = ['']
    for w in en.split():
        rows[-1] = (rows[-1] + ' ' + w).strip() if fe.getlength((rows[-1] + ' ' + w).strip()) <= 960 else rows.append(w) or rows[-1]
    for j, r in enumerate(rows):
        d.text((W / 2, y0 + len(lines) * lh + 30 + j * 42), r, font=fe, fill=(232, 226, 214), anchor='ma', stroke_width=2, stroke_fill=(0, 0, 0))
if series:
    fs = ImageFont.truetype(_f('NotoSansCJK-Bold.ttc'), 44, index=0); tw = fs.getlength(series)
    d.rounded_rectangle((W / 2 - tw / 2 - 34, y0 - 112, W / 2 + tw / 2 + 34, y0 - 34), radius=39, fill=(20, 20, 20, 170))
    d.text((W / 2, y0 - 73), series, font=fs, fill=(236, 220, 170), anchor='mm')
im.convert('RGB').save(out, quality=92)
