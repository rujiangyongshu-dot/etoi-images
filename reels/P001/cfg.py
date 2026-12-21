# 試作（12/21）動く名画：部屋1秒 → Flow(Omni 1.2 Flash)で動かした8秒 → 実話（posts/102）
IMAGES={'room':'/home/claude/mm/room102/room.jpg','d':'../../posts/102/src.jpg'}
CATEGORY='動く名画'
ENDCARD='この話、「まねしてるだけ」と言われた同期に送ってあげてください。'
ENDCARD2='名画が動く。人生逆転ストーリーを毎日。'
DUR=[1.0, 3.0, 3.0, 3.0, 3.0, 3.0, 2.5, 3.0, 3.0]
END=2.0
XF=0.25
ZOOM=1.32
HSIZE=78
TSIZE=62
SLIDES=[
 {'img':'room','cam':(0.5,0.5,1.0),'t':['モナ・リザが、','こっちを見た。'],'size':150,'en':'The Mona Lisa just looked at you.'},
 {'img':'d','cam':(0.5,0.25,0.5),'t':['でもこれ、ルーヴルの','モナ・リザじゃありません。'],'en':'But this is not the Louvre Mona Lisa.'},
 {'img':'d','cam':(0.5,0.3,0.7),'t':['スペインの美術館にある、','うしろがまっ黒な「写し」。'],'en':'It was a copy in Spain, with a black background.'},
 {'img':'d','cam':(0.5,0.15,0.6),'t':['黒い絵の具の下から、','山と川の景色が出てきました。'],'en':'Under the black paint, a landscape appeared.'},
 {'img':'d','cam':(0.5,0.3,0.45),'t':['下描きの直し方が、','本物とまったく同じでした。'],'en':'The changes in the underdrawing matched the original.'},
 {'img':'d','cam':(0.5,0.25,0.5),'t':['ダ・ヴィンチのすぐ隣で、','弟子が同じ絵を描いていたのです。'],'en':'A pupil painted it right beside Leonardo.'},
 {'img':'d','hook':True,'cam':(0.5,0.22,0.35),'t':['まねから始めた仕事も、','本物になる。'],'size':120,'en':'Work that began as copying can become the real thing.'},
 {'img':'d','cam':(0.5,0.5,1.0),'t':['「先輩のまねだね」と','言われたとき。'],'en':'When someone says you are just copying your senior,'},
 {'img':'d','cam':(0.5,0.25,0.5),'t':['隣で本気で学んだことは、','あなたの力です。'],'en':'what you learned up close is your own skill.'},
 {'img':'d','mock':True},
]
