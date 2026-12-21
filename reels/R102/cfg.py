# 自動制作（12/21）シリーズ #24・F40 値段当てクイズ（posts/105）朝
# 逆転：「レンブラントのまねをした人の絵」予想約30万円 → 約5億2000万円・本物とみとめられる
IMAGES={'room':'../../rooms/105/room.jpg','d':'../../posts/105/src.jpg'}
CATEGORY='値段当てクイズ'
ENDCARD='この問題、「だれでもできる」と言われた後輩に、出してみてください。'
ENDCARD2='次は #25。フォローして、次の名画へ一緒に。'
DUR=[1.0, 3.0, 3.0, 3.0, 3.0, 3.0, 3.0, 3.0, 3.0, 3.0, 2.5, 3.0, 3.0, 3.0]
END=2.1
XF=0.25
ZOOM=1.32
HSIZE=78
TSIZE=62
HOOK_Y=0.62
SCRIM=0.6
SLIDES=[
 {'img':'room','cam':(0.5, 0.5, 1.0),'t':['「まねした人の絵」とされた', 'この絵、いくら？'],'size':150,'en':'It was listed as a copy by a follower. How much did it sell for?'},
 {'hook':True,'img':'d','cam':(0.42, 0.33, 0.5),'t':['A 30万円\u3000B 500万円', 'C 5億円'],'size':130,'en':'A: 300,000 yen / B: 5 million yen / C: 500 million yen'},
 {'img':'d','cam':(0.42, 0.33, 0.6),'t':['ヒント。「レンブラントのまねを', 'した人の絵」とされました。'],'en':'Hint: it was listed as the work of someone copying Rembrandt.'},
 {'img':'d','cam':(0.45, 0.6, 0.75),'t':['予想の値段は、', '約24万〜36万円でした。'],'en':'The estimate was about 240,000 to 360,000 yen.'},
 {'img':'d','cam':(0.6, 0.35, 0.7),'t':['「本物かも」と思った人が、', '値段を上げました。'],'en':'People who thought “it might be real” kept raising the price.'},
 {'hook':True,'img':'d','cam':(0.42, 0.33, 0.5),'t':['答えは、C', '約5億2000万円'],'size':118,'en':'The answer is C: about 520 million yen (£2.2 million, 2007).'},
 {'img':'d','cam':(0.5, 0.45, 0.9),'t':['予想の1000倍を', 'こえる値段でした。'],'en':'That was more than 1,000 times the estimate.'},
 {'img':'d','cam':(0.4, 0.55, 0.65),'t':['ぬれた絵の具で書いた', 'サインが見つかりました。'],'en':'Experts found a signature painted while the paint was still wet.'},
 {'img':'d','cam':(0.42, 0.33, 0.6),'t':['本人の絵だと', 'みとめられました。'],'en':'It was accepted as Rembrandt’s own work.'},
 {'img':'d','cam':(0.42, 0.33, 0.45),'t':['22歳ごろの自分の顔だと', '考えられています。'],'en':'It is thought to show his own face at about age 22.'},
 {'hook':True,'img':'d','cam':(0.42, 0.33, 0.5),'t':['安く見られても、', 'あなたのねうちは本物です。'],'size':120,'en':'Even if they price you low, your worth is real.'},
 {'img':'d','cam':(0.5, 0.5, 0.95),'t':['人の見積もりは、', 'まちがうことがあります。'],'en':'Other people’s estimates can be wrong.'},
 {'img':'room','cam':(0.5, 0.5, 1.0),'t':['仕事を「だれでもできる」と', '言われたとき。'],'en':'When someone says “anyone could do your job,”'},
 {'img':'d','cam':(0.42, 0.35, 0.7),'t':['『見る人が見れば分かる』と', '考えます。'],'en':'try thinking, “People who really look will see it.”'},
 {'img':'d','mock':True},
]
