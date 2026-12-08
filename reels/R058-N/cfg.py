# 自動制作（12/8）型 F32 隠れたもの探し（4巡目・物語型）（posts/07 ホーマー《メキシコ湾流》・メトロポリタン美術館）朝
# 部屋（rooms/07、作り直していない）→小舟の男の寄り→「この絵に助けの船がかくれています」→3秒さがして→マストもかじもない小舟→サメが取りかこむ→答え：左おくの水平線に帆船→見た人は笑い「笑うサメ」→画家は「男は助けられて家に帰る」→美術館が買った→教訓→トラブルをひとりでかかえこむとき→顔を上げて助けをさがす
IMAGES={'room':'../../rooms/07/room.jpg','d':'src.jpg','full':'full.jpg'}
CATEGORY='ひとりでかかえこむとき'
ENDCARD='トラブルをひとりでかかえている同期に、「この絵の船、見つけられる？」と送ってみてください。'
DUR=[1.0, 1.5, 3.0, 3.6, 3.0, 3.0, 3.0, 3.0, 3.0, 3.0, 3.0, 3.0]
END=1.8
XF=0.25
ZOOM=1.32
HSIZE=78
TSIZE=62
HOOK_Y=0.62
SLIDES=[
 {'img':'room','cam':(0.5,0.5,1.0),'t':['サメに囲まれた男の名画', 'ピンチのときは、遠くを見る'],'size':150,'en':'A famous painting of a man surrounded by sharks — in a crisis, look far.'},
 {'hook':True,'img':'d','cam':(0.58,0.5,0.4),'t':['サメに囲まれた男の名画', 'ピンチのときは、遠くを見る'],'size':130,'en':'A famous painting of a man surrounded by sharks — in a crisis, look far.'},
 {'img':'d','cam':(0.55,0.55,0.6),'t':['助けはどこにもないでしょうか？','いいえ、あります。'],'en':'Is there no help anywhere? Yes, there is.'},
 {'img':'full','cam':(0.5,0.5,1.0),'t':['助けの船がかくれています。','3秒でさがしてみてください。'],'en':'A rescue ship is hidden here. Can you find it in 3 seconds?'},
 {'img':'d','cam':(0.52,0.5,0.45),'t':['男の小さな舟は、','マストもかじもなくしています。'],'en':'The man\'s small boat has lost its mast and rudder.'},
 {'img':'d','cam':(0.45,0.68,0.42),'t':['そのまわりを、','サメが取りかこんでいます。'],'en':'Sharks are circling all around it.'},
 {'img':'d','cam':(0.25,0.22,0.22),'t':['答えは、左おくの水平線。','小さな帆船がいます。'],'en':'The answer: on the far-left horizon, there is a small sailing ship.'},
 {'img':'d','cam':(0.5,0.66,0.45),'t':['見た人の中には笑って、','「笑うサメ」とよぶ人もいました。'],'en':'Some viewers laughed and called them "laughing sharks."'},
 {'img':'d','cam':(0.6,0.45,0.3),'t':['画家は「男は助けられて、','家に帰る」と答えました。'],'en':'The painter said the man would be rescued and go home.'},
 {'img':'d','cam':(0.3,0.36,0.5),'t':['助けは、近くになくても、','遠くに見えていることがあります。'],'en':'Even when help is not close, it may be in sight far away.'},
 {'img':'room','cam':(0.5,0.5,1.0),'t':['仕事でトラブルが起きて、','ひとりでかかえこんでいるとき。'],'en':'When trouble hits at work and you are carrying it all alone,'},
 {'img':'d','cam':(0.45,0.47,0.6),'t':['サメばかり見ないで、','顔を上げて助けをさがしましょう。'],'en':'stop staring at the sharks — look up and search for help.'},
 {'img':'d','mock':True},
]
