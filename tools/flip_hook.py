"""冒頭の2行（表紙・部屋の画像・2コマ目）の上下を入れかえ、教訓（悩み・得）を上、絵の説明を下にする（2026-12-07 オーナー）。
人は上の行の左から読むので、先に絵の説明があると見ない人が増える。見る人の悩みや課題を指す一言を先に読ませる。
python3 tools/flip_hook.py RID ["English"]（English を省くと、今の英語を「 — 」で前後入れかえる）
表紙・動画・キャプション1行目・ストーリー画像（NEW REEL）を作り直す。"""
import sys, re, json, subprocess, ast
from PIL import Image
RID = sys.argv[1]; d = f'reels/{RID}'
s = open(f'{d}/cfg.py').read()
en = sys.argv[2] if len(sys.argv) > 2 else None
if not en:
    line = next(l for l in s.split('\n') if "'t':" in l).strip().rstrip(',')
    cur = ast.literal_eval(line)['en']
    a, b = (cur.split(' — ', 1) + [''])[:2]
    b = b.rstrip('.').strip(); en = (b[:1].upper() + b[1:] + ' — ' + a[:1].lower() + a[1:]).rstrip('.') + '.' if b else cur
l1, l2 = ast.literal_eval(re.search(r"'t':\s*(\[[^\]]*\])", s).group(1))
old = Image.open(f'{d}/story.jpg'); card = old.crop((120, 340, 960, 1460)); card.save('/tmp/_card.jpg', quality=95)
subprocess.run(['python3', 'tools/retitle.py', RID, l2, l1, en], check=True)
m = json.load(open(f'{d}/meta.json')); m['hook_order'] = '2026-12-07 上＝教訓・下＝絵の説明'
json.dump(m, open(f'{d}/meta.json', 'w'), ensure_ascii=False, indent=1)
open('/tmp/_cap.txt', 'w').write(m['caption'].split('\n')[0].rstrip('。') + '\n')
subprocess.run(['python3', 'tools/story.py', '/tmp/_card.jpg', '/tmp/_cap.txt', f'{d}/story.jpg', '--label=NEW REEL',
                '--cta=続きは、リールで。', '--btn=プロフィールの ▶ リールから'], check=True)
print(RID, '上:', l2, '／下:', l1)
