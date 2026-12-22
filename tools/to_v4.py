"""v4（2026-12-22 オーナー決定）に作り直す：冒頭の部屋の画像をやめる・英語字幕を外す。
python3 tools/to_v4.py RID
- cfg：img が 'room' のショットを消し（DUR も合わせて消す）、全ショットの 'en' を外し、1ショット目を hook にする
- キャプション：「🌐 English」のかたまりを消す
- 表紙：絵（IMAGES['d']）から作る（シリーズ名つき）。書き出し直す。"""
import sys, re, json, ast, subprocess
RID = sys.argv[1]; d = f'reels/{RID}'; p = f'{d}/cfg.py'; src = open(p).read()
m = re.search(r'^SLIDES\s*=\s*\[', src, re.M); head, body = src[:m.start()], src[m.start():]
ns = {}; exec(compile(src, p, 'exec'), {}, ns); S = ns['SLIDES']; DUR = ns.get('DUR')
keep = [i for i, s in enumerate(S) if s.get('img') != 'room']
shots = [i for i, s in enumerate(S) if not s.get('mock')]
S2 = []
for i in keep:
    s = dict(S[i]); s.pop('en', None); S2.append(s)
if S2 and not S2[0].get('mock'):
    S2[0]['hook'] = True; S2[0]['size'] = max(S2[0].get('size', 130), 130)
if DUR:
    D2 = [DUR[shots.index(i)] for i in keep if i in shots and shots.index(i) < len(DUR)]
    D2[0] = max(D2[0], 2.0)
    head = re.sub(r'^DUR\s*=.*$', 'DUR=' + repr(D2), head, flags=re.M)
head = re.sub(r"IMAGES\s*=\s*\{[^}]*\}", lambda x: re.sub(r"'room'\s*:\s*'[^']*',\s*", '', x.group(0)), head)
out = head + 'SLIDES=[\n' + ''.join(' ' + repr(s) + ',\n' for s in S2) + ']\n'
open(p, 'w').write('# v4（12/22）：部屋の画像と英語字幕を外した\n' + out)
mt = json.load(open(f'{d}/meta.json')); cap = mt['caption']
cap = re.sub(r'\n🌐 English\n.*?(?=\n\n|\n▶|\Z)', '', cap, flags=re.S)
mt['caption'] = re.sub(r'\n{3,}', '\n\n', cap); mt['v4'] = True
json.dump(mt, open(f'{d}/meta.json', 'w'), ensure_ascii=False, indent=1)
subprocess.run(['python3', 'tools/reel2.py', p, f'{d}.mp4'], check=True)
img = re.search(r"'d'\s*:\s*'\.\./\.\./([^']+)'", head).group(1)
t = S2[0]['t']; n = mt.get('series_no')
subprocess.run(['python3', 'tools/cover.py', img, f'{d}/cover.jpg', t[0], t[1] if len(t) > 1 else ''] + ([f'--series=ETOIの彼女が見た名画 #{n}'] if n else []), check=True)
print(RID, 'v4')
