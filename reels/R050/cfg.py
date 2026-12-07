# 自動制作（12/5）型 F33 値段クイズ（新型・物語型）（posts/24 モネ《積みわら（夏の終わり）》）昼
# 画像：full.jpg は posts/24/src/master.jpg を縦の画面に置いたもの（上下はぼかし）。a・s は同じ連作の《秋の夕暮れ》《日没、雪の効果》（posts/24 で使用済み・シカゴ美術館）。rooms/ の画像は作り直していない。
# 構成：部屋→積みわらの寄りに「『絶望しそう』と書いたモネ／おそい日も、続ければ残る」→「天才はすらすら？ いいえ」→手紙「仕事がおそくなり、絶望しそうだ」→値段クイズ（画商が買った1か月後、値段は？ A半分 B同じ C約1.7倍）→同じ積みわらを約25枚→次の年15枚が画商の部屋に→答えC→教訓→同じ作業で自分のおそさに落ちこむとき→今日の分を最後まで
IMAGES={'room':'../../rooms/24/room.jpg','d':'../../posts/24/src/master.jpg','a':'../../posts/24/src/autumn.jpg','s':'../../posts/24/src/snow.jpg','full':'full.jpg'}
CATEGORY='仕事がおそいとき'
ENDCARD='同期に、この値段クイズを出してみてください。'
DUR=[1.0,1.5,2.8,3.4,3.4,3.5,3.2,3.4,3.4,3.4,3.4,4.0]
END=1.8
XF=0.25
ZOOM=1.32
HSIZE=78
TSIZE=62
HOOK_Y=0.62
SCRIM=0.45
SLIDES=[
 {'img':'room','cam':(0.5,0.5,1.0),'t':['おそい日も、続ければ残る', '「絶望しそう」と書いたモネ'],'size':150,'en':'Even slow work lasts if you keep going — Monet wrote he was "close to despair."'},
 {'hook':True,'img':'d','cam':(0.78,0.5,0.7),'t':['おそい日も、続ければ残る', '「絶望しそう」と書いたモネ'],'size':130,'en':'Even slow work lasts if you keep going — Monet wrote he was "close to despair."'},
 {'img':'a','cam':(0.5,0.5,1.0),'t':['天才はすらすらかける？','いいえ。'],'en':'Do geniuses paint with ease? No.'},
 {'img':'s','cam':(0.55,0.5,1.0),'t':['「仕事がどんどんおそくなり、','絶望しそうだ」と書いています。'],'en':'He wrote: "My work is getting slower and slower, and I\'m close to despair."'},
 {'img':'full','cam':(0.5,0.5,1.0),'t':['この絵は画商が買いました。','1か月後、値段はどうなった？'],'en':'An art dealer bought this painting. A month later, what happened to its price?'},
 {'img':'full','cam':(0.5,0.5,1.0),'t':['A 半分　B 同じ','C 約1.7倍'],'en':'A: half   B: the same   C: about 1.7 times'},
 {'img':'a','cam':(0.3,0.5,1.0),'t':['モネは同じ積みわらを','約25枚もかきました。'],'en':'Monet painted the same stacks of wheat about 25 times.'},
 {'img':'s','cam':(0.75,0.5,1.0),'t':['次の年、そのうち15枚が','画商の部屋にならびました。'],'en':'The next year, 15 of them hung together in a dealer\'s room.'},
 {'img':'d','cam':(0.4,0.55,1.0),'t':['答えはC。約1か月後、','約1.7倍で売れました。'],'en':'The answer is C. About a month later, it sold for about 1.7 times as much.'},
 {'img':'d','cam':(0.78,0.5,0.8),'t':['おそくても、続けた仕事は','ちゃんと残ります。'],'en':'Even if you\'re slow, the work you keep at will last.'},
 {'img':'a','cam':(0.7,0.5,1.0),'t':['同じ作業ばかりで、自分の','おそさに落ちこむとき。'],'en':'When repetitive work makes you feel slow and down,'},
 {'img':'d','cam':(0.6,0.5,1.0),'t':['モネもそうでした。今日の分を','最後まで仕上げましょう。'],'en':'remember Monet felt it too — finish today\'s part to the end.'},
 {'img':'d','mock':True},
]
