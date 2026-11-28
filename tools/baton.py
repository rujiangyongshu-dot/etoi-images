"""バトンパス作戦：自分のリールに案内コメントを1つだけ付ける（重複は付けない）。
使い方: python3 tools/baton.py tok <media_id> [<media_id>...]"""
import json, sys, os, urllib.request, urllib.parse
T = open(sys.argv[1]).read().strip(); G = 'https://graph.facebook.com/v23.0/'
TXT = json.load(open(os.path.join(os.path.dirname(__file__), 'baton.json')))['text']
def call(p, data=None, **q):
    q['access_token'] = T
    u = G + p + '?' + urllib.parse.urlencode(q)
    try:
        return json.load(urllib.request.urlopen(urllib.request.Request(u, data=urllib.parse.urlencode(data).encode() if data else None), timeout=60))
    except urllib.error.HTTPError as e: return json.load(e)
def baton(mid):
    have = call(mid + '/comments', fields='text,username', limit=50).get('data', [])
    if any('🖼 ETOI｜' in (c.get('text') or '') for c in have): return {'media_id': mid, 'status': 'already'}
    r = call(mid + '/comments', {'message': TXT})
    return {'media_id': mid, 'status': 'posted' if 'id' in r else 'failed', 'detail': r if 'id' not in r else r['id']}
if __name__ == '__main__':
    print(json.dumps([baton(m) for m in sys.argv[2:]], ensure_ascii=False))
