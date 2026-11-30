# v3 自動制作（11/30）型 F22 暗い寄りの問いから（2巡目・物語型）（posts/66 レンブラント《夜警》）夜
# 構成：0-1秒 部屋の画像＋「12か所切られた レンブラント」／導入3段：一言→「傷ついて終わり？ 違う。もっと前に切られていた」→「約300年後、失われた部分が思わぬ方法で戻る」／見せ場（パン切りナイフで12か所）を10秒以内に／ほかにも酸→最初に切ったのは犯人じゃない→扉の間に入れるため4辺を切断→左が最大・今も見つからない→夜の場面でもない→約300年後にAIで復元して展示で回収し「欠けた部分は、あとから取り戻せる」で1ショット目へループ
IMAGES={'room':'../../rooms/66/room.jpg','d':'../../posts/66/src.jpg'}
CATEGORY='傷ついた日に'
ENDCARD='仕事で何かを削られて落ち込んでいる人に、送ってあげてください。'
DUR=[1.0,1.5,2.6,2.7,3.0,3.0,3.2,3.1,3.0,3.2,3.6]
END=1.8
XF=0.25
ZOOM=1.32
HSIZE=78
TSIZE=62
HOOK_Y=0.62
SLIDES=[
 {'img':'room','cam':(0.5,0.52,1.0),'t':['12か所切られた','レンブラント'],'size':160,'en':'Rembrandt’s masterpiece, slashed 12 times.'},
 {'hook':True,'img':'d','cam':(0.50,0.56,0.30),'t':['12か所切られた','レンブラント'],'size':150,'en':'Rembrandt’s masterpiece, slashed 12 times.'},
 {'hook':True,'img':'d','cam':(0.62,0.58,0.36),'t':['傷ついて終わり？ 違う。','この絵、もっと前に切られていた。'],'en':'Is that the end? No. It had been cut long before.'},
 {'hook':True,'img':'d','cam':(0.30,0.70,0.40),'t':['そして約300年後、','失われた部分が、思わぬ形で戻る。'],'en':'And about 300 years later, the lost parts return in an unexpected way.'},
 {'img':'d','cam':(0.52,0.62,0.55),'t':['ある日、男がパン切りナイフで','12か所を切り裂いた。'],'en':'One day, a man slashed it 12 times with a bread knife.'},
 {'img':'d','cam':(0.50,0.50,1.0),'t':['でも、最初にこの絵を切ったのは、','犯人じゃない。'],'en':'But the first to cut it wasn’t a criminal.'},
 {'img':'d','cam':(0.50,0.50,1.0),'t':['市役所の扉の間に入れるため、','4つの辺が切り落とされた。'],'en':'To fit it between two doors in the city hall, all four sides were cut off.'},
 {'img':'d','cam':(0.10,0.50,0.60),'t':['いちばん大きく切られたのは左。','その布は、今も見つかっていない。'],'en':'The left side lost the most. Those pieces have never been found.'},
 {'img':'d','cam':(0.55,0.35,0.55),'t':['実は、夜の場面でもない。','ニスが黒ずんで、夜に見えただけ。'],'en':'It isn’t even a night scene. The varnish darkened and made it look like night.'},
 {'img':'d','cam':(0.28,0.66,0.40),'t':['約300年後、美術館はAIで','切られた部分をよみがえらせた。'],'en':'About 300 years later, the museum used AI to bring the missing parts back.'},
 {'img':'d','cam':(0.50,0.56,0.32),'t':['切られても、終わりじゃない。','欠けた分は、あとで取り戻せる。'],'en':'Being cut down isn’t the end. What you lose can be won back.'},
 {'img':'d','mock':True},
]
