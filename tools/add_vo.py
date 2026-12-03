"""リールに声のナレーション（Open JTalk・無料）を付けて書き出し直す（2026-12-03 オーナー決定：リールの半分で試す）。
python3 tools/add_vo.py RID
- 2コマ目（絵の寄り・冒頭の一言）から最後の言葉のコマまで、各コマの字幕（日本語）をそのまま読む。部屋の画像（1コマ目・約1秒）は読まない。
- 尺は reel2.py が声の長さに合わせて自動で延ばす。meta.json に "narration": true（投稿時に曲の音量を70に下げる）。
- 必要なもの：pip install --break-system-packages pyopenjtalk-plus
"""
import sys, re, json, runpy, subprocess
RID = sys.argv[1]; d = f'reels/{RID}'; p = f'{d}/cfg.py'
src = open(p).read(); C = runpy.run_path(p)
head = src[:src.index('SLIDES=')]
sl = []
for i, s in enumerate(C['SLIDES']):
    s = dict(s)
    if i >= 1 and s.get('t') and not s.get('mock'):
        t = s['t'] if isinstance(s['t'], list) else [s['t']]
        txt = ''.join(t).replace('／', '、').replace('“', '「').replace('”', '」')
        s['vo'] = txt
    sl.append(s)
if 'VO_SPEED' not in head: head += 'VO_SPEED=1.25\nVO_GAP=0.35\n'
open(p, 'w').write(head + 'SLIDES=[\n' + ''.join(' ' + repr(s) + ',\n' for s in sl) + ']\n')
m = json.load(open(f'{d}/meta.json')); m['narration'] = True; m['narration_voice'] = 'Open JTalk（mei）'
json.dump(m, open(f'{d}/meta.json', 'w'), ensure_ascii=False, indent=1)
subprocess.run(['python3', 'tools/reel2.py', p, f'reels/{RID}.mp4'], check=True)
print(RID, subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f'reels/{RID}.mp4'], capture_output=True, text=True).stdout.strip())
