# v3 自動制作（11/29）型 F28 穴埋めリスト（posts/71 《サルバトール・ムンディ》）昼・冒頭3案のトライアル
# 12/1 教科書の言葉に書き直し（tools/rescript.py）／旧：構成：0-1秒 部屋の画像＋「45ポンドの ダ・ヴィンチ」／導入3段：一言→「安い絵だと思った？ 違う。のちに史上最高の約680億円」（見せ場を先に）→「45ポンド → ？ → 680億円」の空欄と行方を埋めていく約束／1958 弟子の絵として45ポンド→2005 小さなオークションで発見→直してダ・ヴィンチ作に→空欄＝約190億円・ロシアの大富豪→4年後 約680億円→疑う専門家も→人前に出ず行方不明で回収／「安く見られても、価値までなくならない」で1ショット目へループ
IMAGES={'room':'../../rooms/71/room.jpg','d':'../../posts/71/src.jpg'}
CATEGORY='評価'
ENDCARD='会社で安く見られて、くやしい思いをしている人に送ってください。'
DUR=[1.0, 1.5, 3.0, 3.0, 3.0, 3.0, 3.0, 3.0, 3.0, 3.0, 3.0, 3.0]
END=1.8
XF=0.25
ZOOM=1.32
HSIZE=78
TSIZE=62
HOOK_Y=0.62
SLIDES=[
 {'img': 'room', 'cam': (0.5, 0.52, 1.0), 't':['わかる人がいないと', 'ダ・ヴィンチも45ポンド'], 'size': 160, 'en':'Without people who can see its value, even a Leonardo sells for £45.'},
 {'hook': True, 'img': 'd', 'cam': (0.49, 0.36, 0.26), 't':['わかる人がいないと', 'ダ・ヴィンチも45ポンド'], 'size': 160, 'en':'Without people who can see its value, even a Leonardo sells for £45.'},
 {'img': 'd', 'cam': (0.49, 0.5, 0.5), 't': ['45ポンドの絵が、', '約680億円で売れました。'], 'en': 'A painting once sold for £45 later sold for about $450 million.', 'hook': True},
 {'img': 'd', 'cam': (0.8, 0.8, 0.4), 't': ['なぜ、こんなに', '値段が変わったのでしょう。'], 'en': 'Why did the price change so much?', 'hook': True},
 {'img': 'd', 'cam': (0.12, 0.55, 0.4), 't': ['はじめは、弟子がかいた絵だと', '思われていました。'], 'en': 'At first, people thought a student painted it.'},
 {'img': 'd', 'cam': (0.5, 0.65, 0.5), 't': ['47年後、絵を売り買いする人が', 'この絵に目をとめました。'], 'en': '47 years later, an art dealer noticed it.'},
 {'img': 'd', 'cam': (0.49, 0.3, 0.4), 't': ['直してよく調べると、', 'ダ・ヴィンチの絵とされました。'], 'en': 'After it was repaired and studied, it was said to be by Leonardo.'},
 {'img': 'd', 'cam': (0.5, 0.75, 0.55), 't': ['12年後、約680億円で売れ、', 'いちばん高い絵になりました。'], 'en': '12 years later it sold for about $450 million — the most ever for a painting.'},
 {'img': 'd', 'cam': (0.49, 0.45, 0.85), 't': ['でも今、この絵がどこにあるのか、', 'だれも知りません。'], 'en': 'But now, no one knows where it is.'},
 {'img': 'd', 'cam': (0.8, 0.86, 0.35), 't': ['絵は変わっていません。', '変わったのは、見る人の目です。'], 'en': 'The painting never changed. Only the eyes looking at it did.'},
 {'img': 'd', 'cam': (0.49, 0.42, 0.7), 't': ['会社で安く見られて、', 'くやしいときはありませんか。'], 'en': 'Have you ever felt undervalued at work?'},
 {'img': 'd', 'cam': (0.49, 0.36, 0.34), 't': ['でも、あなたの中身は同じです。', 'わかる人に見せに行きましょう。'], 'en': 'Your value is the same. Go show it to people who can see it.'},
 {'img': 'd', 'mock': True},
]
