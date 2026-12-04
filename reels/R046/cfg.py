# 自動制作（12/4）型 F32 隠れたもの探し（posts/62 ホルバイン《大使たち》）朝
# 画像：skull.jpg・smear.jpg・full.jpg は posts/62/src.jpg から作った加工画像（full＝絵の全体を縦の画面に置いたもの、smear＝足もとの切り出し、skull＝斜めから見た形に近づけるため回転・横に約4.5分の1に圧縮）。rooms/ の画像は作り直していない。
# 構成：部屋→顔の寄りに「ドクロが隠れた名画／行きづまったら、横から見る」→「どこかにドクロ」→「見つけられますか？3秒」→答えは足もとの「しみ」→正面ではただのしみ→右に回ってななめから→ドクロ（skull.jpg：斜めから見た形に近づけるため絵を回転・圧縮した加工画像）→メメント・モリ→左上の十字架→教訓→会議の場面→相手の席から見直す
IMAGES={'room':'../../rooms/62/room.jpg','d':'../../posts/62/src.jpg','skull':'skull.jpg','smear':'smear.jpg','full':'full.jpg'}
CATEGORY='見方を変える'
ENDCARD='同期に「このドクロ、見つけられる？」と送ってみてください。'
DUR=[1.0,1.5,2.6,3.5,3.0,3.0,3.2,3.5,3.5,3.5,3.5,3.5,4.0]
END=1.8
XF=0.25
ZOOM=1.32
HSIZE=78
TSIZE=62
HOOK_Y=0.62
SCRIM=0.35
SLIDES=[
 {'img':'room','cam':(0.5,0.5,1.0),'t':['ドクロが隠れた名画','行きづまったら、横から見る'],'size':150,'en':'A skull hidden in a masterpiece — when you\'re stuck, look from the side.'},
 {'hook':True,'img':'d','cam':(0.25,0.17,0.3),'t':['ドクロが隠れた名画','行きづまったら、横から見る'],'size':130,'en':'A skull hidden in a masterpiece — when you\'re stuck, look from the side.'},
 {'img':'full','cam':(0.5,0.5,1.0),'t':['この絵に、ドクロが','かくれています。'],'en':'Somewhere in this painting, a skull is hidden.'},
 {'img':'full','cam':(0.5,0.5,1.0),'t':['見つけられますか？','3秒さがしてみてください。'],'en':'Can you find it? Take three seconds.'},
 {'img':'smear','cam':(0.5,0.5,1.0),'t':['答えは、足もとの','ななめの「しみ」です。'],'en':'The answer: the slanted "smudge" at their feet.'},
 {'img':'smear','cam':(0.5,0.45,0.85),'t':['正面からは、','ただのしみに見えます。'],'en':'From the front, it looks like just a smudge.'},
 {'img':'smear','cam':(0.62,0.42,0.75),'t':['でも、右に回って、','ななめから見ると、こうです。'],'en':'But walk to the right and look from an angle: this.'},
 {'img':'skull','cam':(0.5,0.5,1.0),'t':['大きなドクロが、','あらわれます。'],'en':'A large skull appears.'},
 {'img':'skull','cam':(0.5,0.45,0.9),'t':['ドクロは、「人はいつか死ぬ」と','思い出させる印です。'],'en':'The skull reminds us that everyone will die someday.'},
 {'img':'d','cam':(0.0,0.07,0.2),'t':['左上のカーテンのかげには、','十字架もかくれています。'],'en':'Behind the curtain at the top left, a crucifix is hidden too.'},
 {'img':'full','cam':(0.5,0.5,1.0),'t':['正面で見えないものも、','立つ場所を変えると見えます。'],'en':'What you can\'t see from the front appears when you change where you stand.'},
 {'img':'d','cam':(0.82,0.16,0.32),'t':['会議で、何度考えても','いい案が出ないとき。'],'en':'When no good idea comes in a meeting, however hard you think,'},
 {'img':'skull','cam':(0.5,0.42,0.8),'t':['お客さんの立場に回って、','見直してみましょう。'],'en':'move to your customer\'s side and look again.'},
 {'img':'d','mock':True},
]
