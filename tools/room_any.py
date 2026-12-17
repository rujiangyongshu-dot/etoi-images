# どの作品でも「ETOIの彼女」の部屋に1分で入れる（Flow 不要）。
# 既存の room_gpt.png（同じ彼女・同じ部屋・額の形だけ違う）から、作品の縦横比にいちばん近い額を選び、
# room_composite.py で本物の絵をはめる。切り落としが15%を超えるときは止める（絵をゆがめない・大きく切らない）。
# python3 tools/room_any.py posts/NN/src.jpg rooms/NN   → rooms/NN/room_gpt.png と room.jpg
import sys, os, shutil, subprocess
from PIL import Image
Q = {  # rooms/<n>/room_gpt.png の額の内側の4隅（左上,右上,右下,左下）
 '82': "345,128 630,124 630,482 347,483", '75': "289,180 699,176 699,488 289,489",
 '80': "351,132 642,130 642,494 351,495", '86': "282,180 705,177 705,495 280,498",
 '84': "351,130 639,127 639,493 351,494", '83': "278,212 705,197 705,476 278,477",
}
src, out = sys.argv[1], sys.argv[2].rstrip('/')
w, h = Image.open(src).size; a = w / h
def asp(q):
    p = [tuple(map(float, s.split(','))) for s in q.split()]
    return ((p[1][0]-p[0][0]) + (p[2][0]-p[3][0])) / ((p[3][1]-p[0][1]) + (p[2][1]-p[1][1]))
k = min(Q, key=lambda n: abs(asp(Q[n]) - a) / asp(Q[n]))
t = asp(Q[k]); loss = 1 - min(a, t) / max(a, t)
print(f'額: rooms/{k}（額の縦横比 {t:.2f}／作品 {a:.2f}／切り落とし {loss:.0%}）')
if loss > 0.15: sys.exit('切り落としが15%を超えるため止めた（Flow で額の形を合わせた部屋を作る）')
os.makedirs(out, exist_ok=True)
here = os.path.dirname(os.path.abspath(__file__)); root = os.path.dirname(here)
shutil.copy(os.path.join(root, 'rooms', k, 'room_gpt.png'), os.path.join(out, 'room_gpt.png'))
subprocess.run([sys.executable, os.path.join(here, 'room_composite.py'), os.path.join(out, 'room_gpt.png'), src, os.path.join(out, 'room.jpg'), Q[k]], check=True)
print('OK', os.path.join(out, 'room.jpg'))
