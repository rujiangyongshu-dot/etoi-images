# 自動制作（12/7）型 F33 値段クイズ（数のクイズ・物語型）（posts/17 カイユボット《パリの通り、雨》）昼
# 部屋（rooms/17、作り直していない）→シルクハットの男の顔→「全部通らないと失敗？いいえ」→仲間の絵を買って支えた→死ぬとき67枚を国にあげる遺言→条件は全部かざること→クイズ（A67 B40 C0）→話し合いは長引き新聞にも→答えB→3年後に美術館で公開→今のオルセー美術館の土台→教訓→案が半分しか通らなかったとき→通った分から始める
IMAGES={'room':'../../rooms/17/room.jpg','d':'../../posts/17/src/master.jpg'}
CATEGORY='案が通らないとき'
ENDCARD='案が半分しか通らなかった同期に、「何枚だと思う？」と聞いてみてください。'
DUR=[1.0, 1.5, 3.0, 3.0, 3.0, 3.0, 4.8, 3.0, 3.0, 3.0, 3.0, 3.0]
END=1.8
XF=0.25
ZOOM=1.32
HSIZE=78
TSIZE=62
HOOK_Y=0.62
SLIDES=[
 {'img':'room','cam':(0.5,0.5,1.0),'t':['国がしぶった印象派67枚', '全部通らなくても前に進む'],'size':150,'en':'67 Impressionist works the state hesitated to take — keep moving even if not everything gets through.'},
 {'hook':True,'img':'d','cam':(0.6,0.45,0.35),'t':['国がしぶった印象派67枚', '全部通らなくても前に進む'],'size':130,'en':'67 Impressionist works the state hesitated to take — keep moving even if not everything gets through.'},
 {'img':'d','cam':(0.5,0.5,1.0),'t':['交渉は、全部通らないと','失敗でしょうか？'],'en':'Is a negotiation a failure unless you get everything?'},
 {'img':'d','cam':(0.62,0.42,0.5),'t':['画家カイユボットは、','仲間の絵を買って支えました。'],'en':'The painter Caillebotte supported his friends by buying their paintings.'},
 {'img':'d','cam':(0.35,0.4,0.6),'t':['死ぬとき、67枚の名画を','国にあげると遺言しました。'],'en':'When he died, his will left 67 masterpieces to the French state.'},
 {'img':'d','cam':(0.77,0.42,0.4),'t':['条件は「全部をかざること」。','国はどうしたでしょう？'],'en':'The condition: show them all. What do you think the state did?'},
 {'img':'d','cam':(0.5,0.5,1.0),'t':['国が受け取ったのは何枚？','A 67枚 B 40枚 C 0枚'],'en':'How many did the state accept? A: 67  B: 40  C: 0'},
 {'img':'d','cam':(0.6,0.45,0.4),'t':['答えはB。67枚のうち','40枚でした。'],'en':'The answer is B: 40 of the 67.'},
 {'img':'d','cam':(0.3,0.3,0.55),'t':['40枚はのちに、今のオルセー','美術館の大事な土台になりました。'],'en':'Those 40 later became the foundation of today\'s Musée d\'Orsay.'},
 {'img':'d','cam':(0.75,0.45,0.45),'t':['全部が通らなくても、','通った分が未来をつくりました。'],'en':'Not everything got through, but what did built the future.'},
 {'img':'room','cam':(0.5,0.5,1.0),'t':['会議で、自分の案が','半分しか通らなかったとき。'],'en':'When only half of your proposal gets through in a meeting,'},
 {'img':'d','cam':(0.6,0.45,0.5),'t':['通った半分から始めれば、','0よりずっと前に進めます。'],'en':'start with the half that passed — it takes you much further than zero.'},
 {'img':'d','mock':True},
]
