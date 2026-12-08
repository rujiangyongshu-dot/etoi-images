"""交互の実験（2026-12-08 オーナー決定）用：reels/RID（上＝教訓）を写して、上＝名前×事件・お金の版 reels/RID-N を作る。
python3 tools/make_name_top.py RID
投稿タスクが、日付と枠で RID（A：上＝教訓）か RID-N（B：上＝名前×事件）のどちらかを出す。"""
import sys, shutil, subprocess, json, re, ast
RID = sys.argv[1]; N = RID + '-N'
s = open(f'reels/{RID}/cfg.py').read()
l1, l2 = ast.literal_eval(re.search(r"'t':\s*(\[[^\]]*\])", s).group(1))
shutil.rmtree(f'reels/{N}', ignore_errors=True); shutil.copytree(f'reels/{RID}', f'reels/{N}'); shutil.copy(f'reels/{RID}.mp4', f'reels/{N}.mp4')
subprocess.run(['python3', 'tools/flip_hook.py', N], check=True)
m = json.load(open(f'reels/{N}/meta.json')); m['hook_order'] = 'B：上＝名前×事件・お金（2026-12-08 交互の実験）'; m['ab_pair'] = RID
json.dump(m, open(f'reels/{N}/meta.json', 'w'), ensure_ascii=False, indent=1)
m = json.load(open(f'reels/{RID}/meta.json')); m['hook_order'] = 'A：上＝教訓・悩み（2026-12-08 交互の実験）'; m['ab_pair'] = N
json.dump(m, open(f'reels/{RID}/meta.json', 'w'), ensure_ascii=False, indent=1)
print(N, '上:', l2, '／下:', l1)
