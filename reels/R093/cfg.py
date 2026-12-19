# 自動制作（12/19）シリーズ #15・F40 値段当てクイズ（posts/93）朝
# 逆転：台所のコンロの上で、捨てられる寸前だった絵 → 約29億円、フランスの国の宝に
# 12/18の打ち手：1ショット目を2行（上＝ひどい目の一言、下＝この絵、いくら？）
IMAGES={'room': '../../rooms/93/room.jpg', 'd': '../../posts/93/src.jpg'}
CATEGORY='値段当てクイズ'
ENDCARD='この問題、仕事を軽く見られた同期に、出してみてください。'
ENDCARD2='次は #16：名画から消された生き物。フォローして一緒に。'
DUR=[1.0, 3.0, 3.0, 3.0, 3.0, 3.0, 3.0, 3.0, 2.5, 3.0, 3.0, 3.0]
END=2.1
XF=0.25
ZOOM=1.32
HSIZE=78
TSIZE=62
HOOK_Y=0.62
SCRIM=0.6
SLIDES=[
 {'img':'room', 'cam':(0.5, 0.5, 1.0), 't':['捨てられる寸前だった', 'この絵、いくら？'], 'size':150, 'en':'It was almost thrown away. How much did it sell for?'},
 {'hook':True, 'img':'d', 'cam':(0.47, 0.36, 0.42), 't':['A 3万円\u3000B 300万円', 'C 29億円'], 'size':130, 'en':'A: 30,000 yen / B: 3 million yen / C: 2.9 billion yen'},
 {'img':'d', 'cam':(0.3, 0.4, 0.4), 't':['ヒント1。90代の女性の家で', 'コンロの上にありました。'], 'en':'Hint 1: it hung above the hot plate in the kitchen of a woman in her 90s.'},
 {'img':'d', 'cam':(0.8, 0.45, 0.42), 't':['ヒント2。家族はみんな、', 'ねうちがないと思いました。'], 'en':'Hint 2: her family thought it was worth nothing.'},
 {'img':'d', 'cam':(0.5, 0.5, 0.85), 't':['引っこしのとき、あぶなく', '捨てられるところでした。'], 'en':'When she moved out, it was nearly thrown away.'},
 {'hook':True, 'img':'d', 'cam':(0.49, 0.36, 0.36), 't':['答えは、C', '約29億円'], 'size':155, 'en':'The answer is C: about 2.9 billion yen (24 million euros).'},
 {'img':'d', 'cam':(0.2, 0.4, 0.36), 't':['専門家が気づいて調べると、', '700年以上前の名画でした。'], 'en':'An expert noticed it: it was a masterpiece more than 700 years old.'},
 {'img':'d', 'cam':(0.85, 0.5, 0.4), 't':['今は『国の宝』として、', 'ルーヴル美術館にあります。'], 'en':'Now it is a French national treasure, kept in the Louvre.'},
 {'hook':True, 'img':'d', 'cam':(0.49, 0.36, 0.36), 't':['気づかれていないだけ。', 'あなたには、ねうちがある。'], 'size':120, 'en':'You just have not been noticed yet. You have worth.'},
 {'img':'d', 'cam':(0.5, 0.6, 0.6), 't':['気づかない人がいても、', 'ねうちはへりません。'], 'en':'Your worth does not shrink because someone fails to see it.'},
 {'img':'room', 'cam':(0.5, 0.5, 1.0), 't':['『だれでもできる仕事』と', '軽く言われたとき。'], 'en':'When someone says, “Anyone could do your job,”'},
 {'img':'d', 'cam':(0.49, 0.34, 0.5), 't':['『分かる人に、まだ会って', 'いないだけ』と考えましょう。'], 'en':'try thinking, “I just haven’t met the person who can see it yet.”'},
 {'img':'d','mock':True},
]
