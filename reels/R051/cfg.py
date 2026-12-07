# 自動制作（12/6）型 F12 あなたならどっち（3巡目・消された手）（posts/61 ボス《死と守銭奴》）夜
# 画像：full.jpg は posts/61/src.jpg を縦の画面に置いたもの（まわりはぼかし）。rooms/ の画像は作り直していない。
# 構成：部屋→死神の寄りに「死神の絵から消された手／お金で迷っても、選び直せる」→死神が入ってくる→魔物がお金のふくろ→天使が窓の十字架の光をさす→「あなたならどっち？ Aお金のふくろ B窓の光」→手前の老人はお祈りしながらお金も箱へ→特別な光で下絵を見ると、男はふくろをつかんでいた→画家はその手を消し、答えを決めずに残した→教訓→給料だけで転職先を決めかけているとき→いちばん大事なものをもう一度見る
IMAGES={'room':'../../rooms/61/room.jpg','d':'../../posts/61/src.jpg','full':'full.jpg'}
CATEGORY='お金と心で迷うとき'
ENDCARD='迷っている友だちに「あなたならどっち？」と聞いてみてください。'
DUR=[1.0,1.5,3.2,3.6,3.6,4.6,3.8,3.8,3.6,3.6,3.6,4.2]
END=1.8
XF=0.25
ZOOM=1.32
HSIZE=78
TSIZE=62
HOOK_Y=0.62
SLIDES=[
 {'img':'room','cam':(0.5,0.5,1.0),'t':['お金で迷っても、選び直せる', '死神の絵から消された手'],'size':150,'en':'Even when money tempts you, you can choose again — the hand erased from a painting of Death.'},
 {'hook':True,'img':'d','cam':(0.15,0.36,0.2),'t':['お金で迷っても、選び直せる', '死神の絵から消された手'],'size':130,'en':'Even when money tempts you, you can choose again — the hand erased from a painting of Death.'},
 {'img':'d','cam':(0.3,0.38,0.42),'t':['死にかけた男の部屋に、','死神が入ってきました。'],'en':'Death steps into the room of a dying man.'},
 {'img':'d','cam':(0.52,0.43,0.2),'t':['カーテンのかげで、魔物が','お金のふくろを出しています。'],'en':'From behind the curtain, a demon holds out a bag of gold.'},
 {'img':'d','cam':(0.78,0.34,0.24),'t':['うしろでは天使が、窓の','十字架の光をさしています。'],'en':'Behind him, an angel points to the light of the crucifix in the window.'},
 {'img':'full','cam':(0.5,0.5,1.0),'t':['あなたなら、どっちを見る？','A お金のふくろ　B 窓の光'],'en':'Which would you look at? A: the bag of gold   B: the light in the window'},
 {'img':'d','cam':(0.6,0.58,0.26),'t':['手前の老人は、お祈りしながら','お金を箱に入れています。'],'en':'In front, an old man prays while also putting money into a chest.'},
 {'img':'d','cam':(0.62,0.41,0.17),'t':['特別な光で下絵を見ると、','男はふくろをつかんでいました。'],'en':'Special light revealed that, in the first drawing, the man was grabbing the bag.'},
 {'img':'d','cam':(0.6,0.41,0.24),'t':['でも画家はその手を消し、','男の答えを決めずに残しました。'],'en':'But the painter erased that hand, leaving the man\'s choice open.'},
 {'img':'d','cam':(0.15,0.2,0.2),'t':['一度お金に手をのばしても、','選び直せます。'],'en':'Even if you once reached for the money, you can still choose again.'},
 {'img':'full','cam':(0.5,0.5,1.0),'t':['給料だけを見て、転職先を','決めかけているとき。'],'en':'When you are about to pick a new job just for the pay,'},
 {'img':'d','cam':(0.72,0.37,0.24),'t':['決める前に、いちばん大事な','ものを、もう一度見ましょう。'],'en':'look once more at what matters most to you before you decide.'},
 {'img':'d','mock':True},
]
