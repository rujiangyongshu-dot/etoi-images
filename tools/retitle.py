"""本番（RID）の冒頭の一言（部屋の画像と2コマ目）とキャプションの1行目を差し替え、書き出し直す（2026-11-30）。
python3 tools/retitle.py RID "1行目" "2行目" "English" "キャプション2行目（見る人にとっての得を一文で。省略可）"
2026-11-30 オーナー：タイトルと最初の3秒で「自分にメリットのある投稿か」が分かること。結論ファースト。"""
import sys, re, json, subprocess
RID, l1, l2, en = sys.argv[1:5]; lead = sys.argv[5] if len(sys.argv) > 5 else ''
d = f'reels/{RID}'; p = f'{d}/cfg.py'; L = open(p).read().split('\n'); n = 0
for i, l in enumerate(L):
    if "'t':" in l and n < 2:
        l = re.sub(r"'t':\s*\[[^\]]*\]", "'t':" + repr([l1, l2]), l, count=1)
        l = re.sub(r"'en':\s*(\"[^\"]*\"|'(?:[^'\\\\]|\\\\.)*')", "'en':" + repr(en), l, count=1)
        L[i] = l; n += 1
open(p, 'w').write('\n'.join(L))
m = json.load(open(f'{d}/meta.json')); cap = m['caption']; first, rest = (cap.split('\n', 1) + [''])[:2]
m['hook_before'] = m.get('hook'); m['hook'] = l1 + l2
m['caption'] = f'{l1} {l2}。' + (f'\n{lead}' if lead else '') + '\n' + rest
json.dump(m, open(f'{d}/meta.json', 'w'), ensure_ascii=False, indent=1)
subprocess.run(['python3', 'tools/reel2.py', p, f'reels/{RID}.mp4'], check=True)
room = re.search(r"'room':'\.\./\.\./(rooms/[^']+)'", open(p).read())
if room: subprocess.run(['python3', 'tools/cover.py', room.group(1), f'{d}/cover.jpg', l1, l2, en], check=True)
print(RID)
