# 自動制作（12/6）型 F32 隠れたもの探し（3巡目・天秤クイズ）（posts/53 フェルメール《天秤を持つ女》）昼
# 画像：full.jpg は posts/53/src.jpg を縦の画面に置いたもの（まわりはぼかし）。rooms/ の画像は作り直していない。
# 構成：部屋→顔の寄りに「フェルメールの天秤は空っぽ／うわさより、自分の目で見る」→天秤で何かを量っている→クイズ（A金 B真珠 C何もない）→机の真珠と金のくさり→長く「金を量る女」→約330年前のオークションでもこの名前で高い値→けんび鏡で皿は空→答えC・今の題→教訓→うわさで新しい同僚を決めつけそうなとき→自分の目で近くで見てから
IMAGES={'room':'../../rooms/53/room.jpg','d':'../../posts/53/src.jpg','full':'full.jpg'}
CATEGORY='決めつけそうなとき'
ENDCARD='同期に「この人、何を量ってると思う？」と聞いてみてください。'
DUR=[1.0,1.5,3.0,4.6,3.6,3.6,3.6,4.0,3.6,3.8,3.6,4.2]
END=1.8
XF=0.25
ZOOM=1.32
HSIZE=78
TSIZE=62
HOOK_Y=0.62
SLIDES=[
 {'img':'room','cam':(0.5,0.5,1.0),'t':['うわさより、自分の目で見る', 'フェルメールの天秤は空っぽ'],'size':150,'en':'Vermeer\'s scale is empty — trust your own eyes over what people say.'},
 {'hook':True,'img':'d','cam':(0.7,0.3,0.42),'t':['うわさより、自分の目で見る', 'フェルメールの天秤は空っぽ'],'size':130,'en':'Vermeer\'s scale is empty — trust your own eyes over what people say.'},
 {'img':'d','cam':(0.55,0.45,0.5),'t':['この女の人は、天秤で','何かを量っています。'],'en':'This woman is weighing something on a scale.'},
 {'img':'full','cam':(0.5,0.5,1.0),'t':['何を量っていると思いますか？','A 金　B 真珠　C 何もない'],'en':'What do you think she is weighing? A: gold   B: pearls   C: nothing'},
 {'img':'d','cam':(0.33,0.56,0.28),'t':['机の上には、真珠の首かざりと','金のくさりがあります。'],'en':'On the table are a pearl necklace and a gold chain.'},
 {'img':'d','cam':(0.6,0.42,0.7),'t':['だから長い間、「金を量る女」と','よばれてきました。'],'en':'So for a long time, it was called "Woman Weighing Gold."'},
 {'img':'d','cam':(0.72,0.32,0.5),'t':['約330年前のオークションでは、','この名前で高い値がつきました。'],'en':'About 330 years ago, it sold at auction under that name for a high price.'},
 {'img':'d','cam':(0.5,0.54,0.16),'t':['でも、けんび鏡で調べると、','皿は空っぽでした。'],'en':'But when studied under a microscope, the pans were empty.'},
 {'img':'d','cam':(0.52,0.5,0.32),'t':['答えはC。今は「天秤を','持つ女」とよばれています。'],'en':'The answer is C. Today it is called "Woman Holding a Balance."'},
 {'img':'d','cam':(0.72,0.28,0.32),'t':['みんなが信じていたことも、','近くで見るとちがいました。'],'en':'What everyone believed turned out to be wrong when someone looked closely.'},
 {'img':'full','cam':(0.5,0.5,1.0),'t':['うわさだけで、新しく来た','同僚を決めつけそうなとき。'],'en':'When you are about to judge a new coworker only by rumors,'},
 {'img':'d','cam':(0.55,0.47,0.4),'t':['まず自分の目で、近くで','見てから決めましょう。'],'en':'first look closely with your own eyes, then decide.'},
 {'img':'d','mock':True},
]
