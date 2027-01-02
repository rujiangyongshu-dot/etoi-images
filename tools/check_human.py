"""v5「人の手」の検査（2027-01-02 オーナー：AIっぽさを消して人間っぽさを入れる。できていないものは出さない）
usage: python3 tools/check_human.py reels/RID   （publish_reel3.py も公開前に同じ検査をする）。自己採点は使わない。数えられるものだけを見る。"""
import sys, json, re
BAN = ['あなたの道は', '終わっていない', '終わりません', 'そのままでいい', 'あなたの仕事は残', 'あなたのねうち', 'と考えます', 'かもしれません', '寄り添', '輝', '価値は消え', '一歩を', 'あなたへ。']
def check(ns, meta):
    P = []; S = [s for s in ns.get('SLIDES', []) if not s.get('mock')]; T = [s.get('t', []) for s in S]
    if not meta.get('v5'): return ['v5（人の手）の作りではない。tools/hand.py で作り直す']
    hook = T[0] if T else []
    if not 1 <= len(hook) <= 2: P.append('冒頭は1〜2行')
    for l in hook:
        if len(l) > 14: P.append(f'冒頭の行が14字を超える：{l}')
    h = ''.join(hook)
    if not re.search(r'(です|ます|ました|でした|ません)[。」]?$', h): P.append('冒頭が話し言葉の文になっていない（名詞の詰めこみは禁止）')
    if len(re.findall(r'[0-9０-９][0-9０-９,.万億]*', h)) > 1: P.append('冒頭の数字は1つまで')
    if len(T) > 1 and re.search(r'(年、|世紀|の作品です|の絵です。$|の大作)', ''.join(T[1])): P.append('2ショット目が紹介・年号になっている（1行目の場面を続ける）')
    allt = ' '.join(''.join(t) for t in T) + ' ' + meta.get('caption', '')
    for b in BAN:
        if b in allt: P.append(f'きれいごとの決まり文句：「{b}」')
    if any(s.get('cam') for s in S): P.append('ゆっくりズーム（cam）を使っている')
    if sum(1 for s in S if s.get('marks')) < 4: P.append('赤ペンなどの手の跡が4ショット未満')
    if len({p['w'] for s in S for p in s.get('prints', [])}) < 4: P.append('絵の大きさがどのコマも同じ（4種類以上に）')
    if len({(s.get('size'), s.get('ty')) for s in S}) < 5: P.append('文字の大きさ・位置がどのコマも同じ（5種類以上に）')
    if len({round(d, 1) for d in ns.get('DUR', [])}) < 4: P.append('コマの長さが均一（4種類以上に）')
    n = sum(1 for s in S for m in s.get('marks', []) if m['k'] == 'strike')
    if n != 1: P.append(f'書き直しの跡（strike）は1本に1か所だけ（今 {n}）')
    if not meta.get('human_fix'): P.append('meta.json の human_fix（どこを、なぜ書き直した跡にしたか）がない')
    if sum(ns.get('DUR', [])) > 36: P.append('36秒を超える')
    pc = meta.get('pdca_check') or {}
    if len(pc) < 3 or not all(pc.values()): P.append('meta.json の pdca_check（改善ログの直近の打ち手に○×）が3つ未満か、×がある')
    return P
if __name__ == '__main__':
    d = sys.argv[1].rstrip('/'); ns = {}; exec(compile(open(d + '/cfg.py').read(), 'cfg', 'exec'), ns)
    r = check(ns, json.load(open(d + '/meta.json'))); print(json.dumps({'ok': not r, 'problems': r}, ensure_ascii=False)); sys.exit(bool(r))
