"""競合・参考アカウントのリールを、再生数で並べて冒頭の一言を集める（参考リール 2026-11-29：いいねではなく再生数で見る・フォロワーより再生が多い＝内容で伸びた投稿）。
使い方: python3 tools/research.py tok [件数=40]  → JSON（アカウントごとの上位5本：再生数・フォロワー比・1行目）"""
import json, sys, urllib.request, urllib.parse
T = open(sys.argv[1]).read().strip(); N = int(sys.argv[2]) if len(sys.argv) > 2 else 40
# 2026-12-20 オーナー指摘で入れ替え：比べる相手は「日本で伸びているアート・物語系」が先。海外の美術館は参考程度。
ACC = ['artart.jp', 'artart.today', 'nationalgallery', 'metmuseum', 'thegreatwomenartists']
out, errs = [], []
for u in ACC:
    q = {'fields': f'business_discovery.username({u}){{followers_count,media.limit({N}){{media_product_type,view_count,like_count,comments_count,caption,permalink,timestamp,thumbnail_url}}}}', 'access_token': T}
    try: d = json.load(urllib.request.urlopen('https://graph.facebook.com/v23.0/17841474297409504?' + urllib.parse.urlencode(q), timeout=60))['business_discovery']
    except Exception as e: errs.append(u); continue
    f = d.get('followers_count') or 1
    reels = [m for m in d.get('media', {}).get('data', []) if m.get('media_product_type') == 'REELS' and m.get('view_count')]
    reels.sort(key=lambda m: -m['view_count'])
    out.append({'account': u, 'followers': f, 'top': [{'views': m['view_count'], 'x_followers': round(m['view_count'] / f, 2),
        'hook': (m.get('caption') or '').strip().split('\n')[0][:60], 'caption': (m.get('caption') or '')[:300], 'thumb': m.get('thumbnail_url'), 'permalink': m.get('permalink'), 'date': m.get('timestamp', '')[:10]} for m in reels[:8]], 'median_views': sorted(m['view_count'] for m in reels)[len(reels)//2] if reels else 0})
print(json.dumps({'accounts': out, 'not_found': errs}, ensure_ascii=False, indent=1))
