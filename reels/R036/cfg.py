# v3 自動制作（11/30）型 F10 遅咲き・年齢（2巡目・勝ち型）（posts/70 クリムト《アデーレ・ブロッホ＝バウアーの肖像I》）朝
# 12/1 教科書の言葉に書き直し（tools/rescript.py）／旧：構成：0-1秒 部屋の画像＋「90歳で取り返した 200億円のクリムト」／導入3段：一言→「年だから、もう遅い？ 違う。国を相手に戦った」→「最後に、買った人が言った一言がある」／見せ場（90歳・200億円）を最初の1コマで／砂糖王の妻の金色の絵→ナチスが奪う→オーストリアの美術館へ・取り返そうとした姪→国を相手の長い裁判→90歳で持ち主に→同じ年に約200億円・世界一→「我々のモナ・リザだ」で回収し「取り返したいものに、年齢は関係ない」で1ショット目へループ
IMAGES={'room':'../../rooms/70/room.jpg','d':'../../posts/70/src.jpg'}
CATEGORY='もう遅い？'
ENDCARD='「もう年だから」が口ぐせの人に、送ってください。'
DUR=[1.0, 1.5, 3.0, 3.0, 3.0, 3.0, 3.0, 3.0, 3.0, 3.0, 3.0, 3.0]
END=1.8
XF=0.25
ZOOM=1.32
HSIZE=78
TSIZE=62
HOOK_Y=0.62
SLIDES=[
 {'img': 'room', 'cam': (0.5, 0.52, 1.0), 't': ['「もう遅い」は思い込み', '90歳で200億円の絵を取り返した'], 'size': 140, 'en': '"Too late" is just a belief — at 90, she won back a $135 million painting.'},
 {'hook': True, 'img': 'd', 'cam': (0.61, 0.22, 0.28), 't': ['「もう遅い」は思い込み', '90歳で200億円の絵を取り返した'], 'size': 140, 'en': '"Too late" is just a belief — at 90, she won back a $135 million painting.'},
 {'img': 'd', 'cam': (0.6, 0.3, 0.45), 't': ['年だから、もう遅いと思いますか？', '90歳で、国に勝った人がいます。'], 'en': "Think you're too old? One woman beat a whole country at 90.", 'hook': True},
 {'img': 'd', 'cam': (0.63, 0.4, 0.4), 't': ['この金色の絵は、ウィーンの', 'お金持ちが妻をかかせた絵です。'], 'en': 'A rich man in Vienna had this golden portrait of his wife painted.', 'hook': True},
 {'img': 'd', 'cam': (0.3, 0.55, 0.6), 't': ['ところが、ナチスがこの絵を', '一家の家からうばいました。'], 'en': "But the Nazis took it from the family's home."},
 {'img': 'd', 'cam': (0.55, 0.5, 1.0), 't': ['そのあと絵は、オーストリアの', '美術館にかざられつづけました。'], 'en': 'After that, it hung in an Austrian museum for years.'},
 {'img': 'd', 'cam': (0.62, 0.62, 0.45), 't': ['アメリカに住む妻のめいが、', '国を相手に裁判をおこしました。'], 'en': "The wife's niece, living in America, took the country to court."},
 {'img': 'd', 'cam': (0.61, 0.25, 0.35), 't': ['長い裁判のすえ、持ち主だと', 'みとめられました。90歳でした。'], 'en': 'After a long fight, she was named the owner. She was 90.'},
 {'img': 'd', 'cam': (0.5, 0.55, 0.9), 't': ['同じ年、絵は約200億円で売れ、', '当時の世界一高い絵になりました。'], 'en': 'That year it sold for about $135 million — then the most expensive painting in the world.'},
 {'img': 'd', 'cam': (0.55, 0.45, 0.6), 't': ['取り返したいものに、', '年齢は関係ありません。'], 'en': "Age doesn't matter when you want something back."},
 {'img': 'd', 'cam': (0.61, 0.22, 0.3), 't': ['「もう年だから」と、', '何かをあきらめていませんか。'], 'en': "Are you giving something up because you think you're too old?"},
 {'img': 'd', 'cam': (0.6, 0.3, 0.45), 't': ['90歳でも、勝てました。', '今からでも、おそくありません。'], 'en': "She won at 90. It's not too late for you either."},
 {'img': 'd', 'mock': True},
]
