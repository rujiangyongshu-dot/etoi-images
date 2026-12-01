"""台本（字幕）とキャプションを丸ごと書き直して書き出し直す（2026-12-01 オーナー：「小学校の教科書」の言葉に）。
python3 tools/rescript.py RID spec.json
spec.json = {
  "hook": ["1行目", "2行目", "English"],          # 部屋の画像と2コマ目
  "shots": [["1行目", "2行目", "English"], ...],   # 3コマ目以降（最初の2本は 'hook':True になる）
  "caption": "キャプション全文",                    # 省略可
  "endcard": "送る相手の一言",                       # 省略可
  "benefit": "...", "scene": "..."                  # 省略可（meta.json に入る）
}
画像のカメラ位置は元の cfg.py のものを順に使い回す。各ショットの長さは reel2.py が読み切れる長さに自動で延ばす。"""
import sys, re, json, runpy, subprocess
RID, spec_path = sys.argv[1:3]
d = f'reels/{RID}'; p = f'{d}/cfg.py'
S = json.load(open(spec_path)); C = runpy.run_path(p)
src = open(p).read()
head = src[:src.index('SLIDES=')]
old = [s for s in C['SLIDES'] if not s.get('mock')]
mock = [s for s in C['SLIDES'] if s.get('mock')]
room, face = old[0], old[1]
cams = [s['cam'] for s in old[2:]] or [face['cam']]
l1, l2, en = S['hook']
sl = [dict(room, t=[l1, l2], en=en), dict(face, t=[l1, l2], en=en, hook=True)]
if S.get('hook_size'): sl[0]['size'] = sl[1]['size'] = S['hook_size']
elif max(len(l1), len(l2)) >= 12: sl[0]['size'] = sl[1]['size'] = min(sl[0].get('size', 150), 140)
for i, sh in enumerate(S['shots']):
    s = {'img': 'd', 'cam': tuple(sh[3]) if len(sh) > 3 else cams[i % len(cams)], 't': [sh[0], sh[1]], 'en': sh[2]}
    if i < 2: s['hook'] = True
    sl.append(s)
sl += mock or [{'img': 'd', 'mock': True}]
dur = [1.0, 1.5] + [3.0] * len(S['shots'])
head = re.sub(r'DUR=\[[^\]]*\]', 'DUR=' + repr(dur), head)
if 'endcard' in S: head = re.sub(r"ENDCARD=.*", 'ENDCARD=' + repr(S['endcard']), head)
head = head.replace('\n# ', '\n# 12/1 教科書の言葉に書き直し（tools/rescript.py）／旧：', 1)
body = 'SLIDES=[\n' + ''.join(' ' + repr(s) + ',\n' for s in sl) + ']\n'
open(p, 'w').write(head + body)
m = json.load(open(f'{d}/meta.json'))
m['hook_before'] = m.get('hook'); m['hook'] = l1 + l2
for k in ('caption', 'benefit', 'scene'):
    if k in S: m[k] = S[k]
m['rewritten'] = '2026-12-01 小学校の教科書の言葉・得と場面'
json.dump(m, open(f'{d}/meta.json', 'w'), ensure_ascii=False, indent=1)
subprocess.run(['python3', 'tools/reel2.py', p, f'reels/{RID}.mp4'], check=True)
rm = re.search(r"'room':'\.\./\.\./(rooms/[^']+)'", open(p).read())
if rm: subprocess.run(['python3', 'tools/cover.py', rm.group(1), f'{d}/cover.jpg', l1, l2, en], check=True)
print(RID, subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f'reels/{RID}.mp4'], capture_output=True, text=True).stdout.strip())
