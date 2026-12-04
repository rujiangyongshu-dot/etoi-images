# 試作（2026-12-04 オーナー案）「◯◯なときに見たい名画5選」リール版。事実は posts/71・06・03・73・58 の caption.txt と sources.md だけ
IMAGES={'room':'../../rooms/58/room.jpg','a':'../../posts/71/src.jpg','b':'../../posts/06/src/master.jpg','c':'../../posts/03/src/master.jpg','d':'../../posts/73/src.jpg','e':'../../posts/58/src.jpg'}
CATEGORY='保存版'
ENDCARD='がんばっているのに報われない人に、送ってあげてください。'
DUR=[1.0,1.5]+[3.0]*12
END=1.8
XF=0.25
ZOOM=1.2
HSIZE=78
TSIZE=60
HOOK_Y=0.62
SLIDES=[
 {'img':'room','cam':(0.5,0.52,1.0),'t':['努力が報われないときに','見たい名画5選'],'size':118,'en':'5 masterpieces to look at when your hard work goes unrewarded'},
 {'hook':True,'img':'e','cam':(0.5,0.5,0.7),'t':['努力が報われないときに','見たい名画5選'],'size':118,'en':'5 masterpieces to look at when your hard work goes unrewarded'},
 {'hook':True,'img':'a','cam':(0.49,0.5,0.95),'t':['① ねうちは、見る人で変わる','《サルバトール・ムンディ》'],'size':76,'en':'1. Value depends on who is looking — Salvator Mundi'},
 {'img':'a','cam':(0.49,0.36,0.4),'t':['45ポンドで売られた絵が、','のちに約680億円で売れました。'],'en':'Sold for £45, it later sold for about $450 million.'},
 {'img':'b','cam':(0.5,0.5,0.95),'t':['② 誇れる仕事は、手放さない','《マダムX》'],'size':76,'en':'2. Keep the work you are proud of — Madame X'},
 {'img':'b','cam':(0.47,0.24,0.35),'t':['展覧会で笑われた絵を、画家は','30年以上、手元に置きました。'],'en':'Laughed at in Paris, the painter kept it for over 30 years.'},
 {'img':'c','cam':(0.42,0.45,0.9),'t':['③ 伸びるのは、これから','《神奈川沖浪裏》'],'size':76,'en':'3. Your best is still ahead — The Great Wave'},
 {'img':'c','cam':(0.45,0.3,0.42),'t':['北斎は、70歳までの自分の絵を','「大したことない」と書きました。'],'en':'Hokusai wrote that nothing he painted before 70 was worth much.'},
 {'img':'d','cam':(0.42,0.58,0.75),'t':['④ わかる人は、必ずいる','《真珠の耳飾りの少女》'],'size':76,'en':'4. Someone will see your worth — Girl with a Pearl Earring'},
 {'img':'d','cam':(0.4,0.56,0.36),'t':['よごれて売られていたこの絵を、','2人の友だちが見ぬきました。'],'en':'Two friends saw that this dirty painting was a Vermeer.'},
 {'img':'e','cam':(0.5,0.55,0.9),'t':['⑤ 笑われても、やめない','《赤道のジャングル》'],'size':76,'en':'5. Do not quit when people laugh — The Equatorial Jungle'},
 {'img':'e','cam':(0.41,0.8,0.42),'t':['笑われ続けた独学の画家の絵は、','のちに約70億円で売れました。'],'en':'The self-taught painter people mocked later had a painting sell for $43.5 million.'},
 {'img':'e','cam':(0.5,0.5,1.0),'t':['報われないのは、まだ','わかる人に会っていないだけです。'],'en':'You just have not met the people who can see your value yet.'},
 {'img':'e','mock':True},
]
