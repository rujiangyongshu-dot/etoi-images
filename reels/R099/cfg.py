# 自動制作（12/21）シリーズ #21・F40 値段当てクイズ（posts/106）朝
# 逆転：にせものとうたがわれ、4枚の絵と交換で手に入った絵 → 約33億円
IMAGES={'room': '../../rooms/106/room.jpg', 'd': '../../posts/106/src.jpg'}
CATEGORY='値段当てクイズ'
ENDCARD='この問題、結果を出したのに「まぐれ」と言われた後輩に、出してみてください。'
ENDCARD2='次は #22：「下品だ」と落とされた名画。フォローして一緒に。'
DUR=[1.0, 3.0, 3.0, 3.0, 3.0, 3.0, 3.0, 3.0, 3.0, 2.5, 3.0, 3.0, 3.0]
END=2.1
XF=0.25
ZOOM=1.32
HSIZE=78
TSIZE=62
HOOK_Y=0.62
SCRIM=0.6
SLIDES=[
 {'img': 'room', 'cam': (0.5, 0.5, 1.0), 't': ['にせものと、うたがわれた', 'この絵、いくら？'], 'size': 150, 'en': 'People suspected it was a fake. How much did it sell for?'},
 {'hook': True, 'img': 'd', 'cam': (0.58, 0.32, 0.5), 't': ['A 33万円\u3000B 3300万円', 'C 33億円'], 'size': 130, 'en': 'A: 330,000 yen / B: 33 million yen / C: 3.3 billion yen'},
 {'img': 'd', 'cam': (0.25, 0.5, 0.55), 't': ['ヒント。にせもの事件のあと、', '本物か、うたがわれました。'], 'en': 'Hint: after a famous forgery scandal, people doubted it was real.'},
 {'img': 'd', 'cam': (0.6, 0.6, 0.6), 't': ['ある男の人が、それを知って', '4枚の絵と交換しました。'], 'en': 'A man knew about the doubts, and still traded four of his paintings for it.'},
 {'img': 'd', 'cam': (0.4, 0.6, 0.7), 't': ['男の人がたのんだ調べ直しは、', '10年以上つづきました。'], 'en': 'He asked for a new study. It went on for more than ten years.'},
 {'hook': True, 'img': 'd', 'cam': (0.58, 0.32, 0.5), 't': ['答えは、C', '約33億円'], 'size': 118, 'en': 'The answer is C: about 3.3 billion yen (£16.2 million, 2004).'},
  {'img': 'd', 'cam': (0.55, 0.35, 0.65), 't': ['絵の具を調べて、多くの専門家が', '「本物だ」とみとめました。'], 'en': 'After studying the paints, many experts agreed: “It is a real Vermeer.”'},
 {'img': 'd', 'cam': (0.5, 0.5, 0.95), 't': ['4枚の絵と交換した絵が、', 'この値段で売れたのです。'], 'en': 'The painting he got in a trade for four pictures sold for this price.'},
 {'img': 'd', 'cam': (0.3, 0.55, 0.7), 't': ['でも、男の人は', 'その2年前に亡くなっていました。'], 'en': 'But the man had died two years before.'},
 {'hook': True, 'img': 'd', 'cam': (0.58, 0.32, 0.5), 't': ['うたがわれても、', 'あなたの力は本物です。'], 'size': 120, 'en': 'Even if they doubt you, your skill is real.'},
 {'img': 'd', 'cam': (0.5, 0.45, 0.9), 't': ['うたがいより、', '事実が残ります。'], 'en': 'Facts last longer than doubts.'},
 {'img': 'room', 'cam': (0.5, 0.5, 1.0), 't': ['結果を出したのに', '『まぐれ』と言われたとき。'], 'en': 'When you get good results and someone calls it “just luck,”'},
 {'img': 'd', 'cam': (0.58, 0.35, 0.7), 't': ['『証拠は、仕事に残る』と', '考えます。'], 'en': 'try thinking, “The proof stays in my work.”'},
 {'img':'d','mock':True},
]
