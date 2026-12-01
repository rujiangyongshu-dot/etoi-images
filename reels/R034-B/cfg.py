# v3 自動制作（11/30）型 F06 元画商のお金と戦略（2巡目・物語型）（posts/73 フェルメール《真珠の耳飾りの少女》）昼・冒頭3案トライアル
# 12/1 教科書の言葉に書き直し（tools/rescript.py）／旧：構成：0-1秒 部屋の画像＋「5,000円で売られた 真珠の耳飾りの少女」／導入3段：一言→「ただの安物？ 違う。見抜いた人がいた」→「彼の死後、秘密が明らかに」／見せ場（5,000円）を最初の1コマで／モデルはいない→約200年行方不明・汚れて売りに→2人の友人が気づく→競り合わない約束→約5,000円→21年後の死・秘密の遺言→美術館へで回収し「値札が安くても、中身は変わらない」で1ショット目へループ
IMAGES={'room':'../../rooms/73/room.jpg','d':'../../posts/73/src.jpg'}
CATEGORY='評価されない'
ENDCARD='人を見る目をみがきたい人に、送ってください。'
DUR=[1.0, 1.5, 3.0, 3.0, 3.0, 3.0, 3.0, 3.0, 3.0, 3.0, 3.0]
END=1.8
XF=0.25
ZOOM=1.32
HSIZE=78
TSIZE=62
HOOK_Y=0.62
SLIDES=[
 {'img': 'room', 'cam': (0.5, 0.52, 1.0), 't':['見る目がないと損をする', '5,000円で売られた名画'], 'size': 140, 'en':'Without a good eye, you lose out — a masterpiece once sold for about 30 euros.'},
 {'hook': True, 'img': 'd', 'cam': (0.4, 0.56, 0.36), 't':['見る目がないと損をする', '5,000円で売られた名画'], 'size': 140, 'en':'Without a good eye, you lose out — a masterpiece once sold for about 30 euros.'},
 {'img': 'd', 'cam': (0.42, 0.58, 0.55), 't': ['この名画は、むかし', '約5,000円で買われました。'], 'en': 'This masterpiece was once bought for about 30 euros.', 'hook': True},
 {'img': 'd', 'cam': (0.62, 0.4, 0.5), 't': ['約200年、行方がわからず、', 'よごれた姿で売りに出されました。'], 'en': 'Lost for about 200 years, it went up for sale covered in dirt.', 'hook': True},
 {'img': 'd', 'cam': (0.39, 0.53, 0.36), 't': ['だれの絵か、だれにもわかりません。', 'でも、2人の友だちが気づきました。'], 'en': 'No one knew who painted it. But two friends noticed.'},
 {'img': 'd', 'cam': (0.5, 0.5, 0.95), 't': ['「これは、フェルメールの絵だ」。', '2人は、取り合わないと決めました。'], 'en': '"This is a Vermeer." The two agreed not to bid against each other.'},
 {'img': 'd', 'cam': (0.62, 0.62, 0.45), 't': ['そして1人が、今のお金で', '約5,000円で買いました。'], 'en': "Then one of them bought it — for about 30 euros in today's money."},
 {'img': 'd', 'cam': (0.38, 0.4, 0.34), 't': ['21年後に彼が亡くなると、', '絵は美術館におくられていました。'], 'en': 'When he died 21 years later, his will gave the painting to a museum.'},
 {'img': 'd', 'cam': (0.62, 0.56, 0.22), 't': ['ねだんが安くても、', '中身のねうちは同じです。'], 'en': "A low price doesn't change what's inside."},
 {'img': 'd', 'cam': (0.5, 0.45, 0.7), 't': ['人を見るときも、肩書きや', '見た目で決めていませんか。'], 'en': 'When you judge people, do you go by titles and looks?'},
 {'img': 'd', 'cam': (0.4, 0.57, 0.36), 't': ['中身を見る人だけが、', '本当の宝を見つけられます。'], 'en': 'Only people who look inside find the real treasure.'},
 {'img': 'd', 'mock': True},
]
