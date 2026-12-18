# 自動制作（12/18）シリーズ #13・F40 値段当てクイズ（posts/92）朝
# 逆転：『ユダヤ人らしすぎる』と残された家族の肖像画 → 約367億円、オークションで売れた絵の歴代2位
IMAGES={'room':'../../rooms/92/room.jpg','d':'../../posts/92/src.jpg'}
CATEGORY='値段当てクイズ'
ENDCARD='この問題、昇進を見送られた同期に、出してみてください。'
ENDCARD2='次は #14。フォローして、次の名画へ一緒に。'
DUR=[1.0, 3.0, 3.0, 3.0, 3.0, 3.0, 3.0, 3.0, 3.0, 2.5, 3.0, 3.0, 3.0]
END=2.1
XF=0.25
ZOOM=1.32
HSIZE=78
TSIZE=62
HOOK_Y=0.62
SCRIM=0.6
SLIDES=[
 {'img':'room','cam':(0.5, 0.5, 1.0),'t':['この絵、いくら？'],'size':150,'en':'How much did this painting sell for?'},
 {'hook':True,'img':'d','cam':(0.475, 0.13, 0.3),'t':['A 3600万円　B 36億円', 'C 367億円'],'size':130,'en':'A: 36 million yen / B: 3.6 billion yen / C: 36.7 billion yen'},
 {'img':'d','cam':(0.5, 0.3, 0.55),'t':['ヒント1。有名な画家、', 'クリムトの絵です。'],'en':'Hint 1: it was painted by the famous Gustav Klimt.'},
 {'img':'d','cam':(0.85, 0.33, 0.42),'t':['ヒント2。ユダヤ人の一家は', 'ナチスに絵をうばわれます。'],'en':'Hint 2: the family was Jewish, and the Nazis took their art.'},
 {'img':'d','cam':(0.475, 0.16, 0.34),'t':['『ユダヤ人らしすぎる』と、', '家族の絵は残されました。'],'en':'The family portraits were left behind as “too Jewish.”'},
 {'hook':True,'img':'d','cam':(0.475, 0.13, 0.3),'t':['答えは、C', '約367億円'],'size':155,'en':'The answer is C: about 36.7 billion yen ($236.4 million).'},
 {'img':'d','cam':(0.5, 0.5, 0.95),'t':['オークション史上2番目の', '高い値段で売れました。'],'en':'In 2025 it became the second most expensive painting ever sold at auction.'},
 {'img':'d','cam':(0.475, 0.15, 0.32),'t':['命を守るため、絵の女性は', '『父はクリムト』と言いました。'],'en':'To save her life, the woman in it said, “Klimt is my father.”'},
 {'img':'d','cam':(0.48, 0.48, 0.45),'t':['ナチスが信じて、', '彼女は助かりました。'],'en':'The Nazis accepted her story, and she survived.'},
 {'hook':True,'img':'d','cam':(0.475, 0.13, 0.3),'t':['決めつけられても、', 'あなたのねうちは減らない。'],'size':120,'en':'Whatever label they put on you, your worth stays the same.'},
 {'img':'d','cam':(0.45, 0.75, 0.5),'t':['人の決めつけで、', 'ねうちは決まりません。'],'en':'Other people’s labels do not decide what you are worth.'},
 {'img':'room','cam':(0.5, 0.5, 1.0),'t':['『君には無理』と、', '昇進を見送られたとき。'],'en':'When you are passed over with “you can’t do it,”'},
 {'img':'d','cam':(0.475, 0.16, 0.36),'t':['『答えはこれから出る』と', '考えてみてください。'],'en':'try thinking, “The answer is still to come.”'},
 {'img':'d','mock':True},
]
