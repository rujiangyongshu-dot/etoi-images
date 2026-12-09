# 自動制作（12/9）型 F12 あなたならどっち（二択・5巡目・物語型）（posts/11 ダヴィッド《ソクラテスの死》・メトロポリタン美術館）夜
# 部屋（rooms/11、作り直していない）→ソクラテスの顔→「反対されたら、だまる？いいえ」→裁判で罪→二択（A 考えを取り消す／B 毒の杯）→Aなら助かったのにBを選んだ→左手は天・最後まで話した→背を向けるプラトンはその日いなかったのに本に書いた→教訓→会議で案を反対されたとき→一度で捨てず、理由をそえてもう一度
IMAGES={'room':'../../rooms/11/room.jpg','d':'src.jpg'}
CATEGORY='会議で反対されたとき'
ENDCARD='会議で意見を引っこめそうな同期に、「あなたなら、どっち？」と送ってみてください。'
DUR=[1.0, 1.5, 3.0, 3.0, 3.6, 3.0, 3.0, 3.0, 3.0, 3.0, 3.0]
END=1.8
XF=0.25
ZOOM=1.32
HSIZE=78
TSIZE=62
HOOK_Y=0.62
SLIDES=[
 {'img':'room','cam':(0.5,0.5,1.0),'t':['毒の杯を選んだソクラテス', '意見を、すぐに引っこめない'],'size':150,'en':"Socrates, who chose the cup of poison — don't drop your opinion so fast."},
 {'hook':True,'img':'d','cam':(0.63,0.42,0.36),'t':['毒の杯を選んだソクラテス', '意見を、すぐに引っこめない'],'size':130,'en':"Socrates, who chose the cup of poison — don't drop your opinion so fast."},
 {'img':'d','cam':(0.58,0.5,1.0),'t':['反対されたら、だまる？','この人は、ちがいました。'],'en':'Go quiet when people disagree? Not this man.'},
 {'img':'d','cam':(0.63,0.4,0.45),'t':['昔のギリシャの裁判で、','ソクラテスは罪とされました。'],'en':'In ancient Greece, Socrates was found guilty at a trial.'},
 {'img':'d','cam':(0.52,0.47,0.55),'t':['あなたなら、どっちを選ぶ？','A 考えを取り消す　B 毒の杯を飲む'],'en':'Which would you choose? A: Take back your ideas. B: Drink the cup of poison.'},
 {'img':'d','cam':(0.53,0.45,0.26),'t':['Aなら助かったのに、','ソクラテスはBを選びました。'],'en':'A would have saved his life, but Socrates chose B.'},
 {'img':'d','cam':(0.66,0.36,0.32),'t':['左手は、天を指しています。','最後まで考えを話したそうです。'],'en':'His left hand points to the sky. He is said to have spoken his mind to the end.'},
 {'img':'d','cam':(0.3,0.55,0.6),'t':['背を向ける弟子のプラトンは、','この日いなかったのに、本に書きました。'],'en':'His student Plato, turned away here, was not there that day, yet he wrote it down in a book.'},
 {'img':'d','cam':(0.55,0.5,0.95),'t':['反対されても、','考えは消えずに残ります。'],'en':'Even when people oppose it, an idea does not disappear.'},
 {'img':'room','cam':(0.5,0.5,1.0),'t':['会議で、上の人や大勢に','自分の案を反対されたとき。'],'en':'When your boss or the whole room rejects your idea in a meeting,'},
 {'img':'d','cam':(0.62,0.42,0.5),'t':['一度で捨てずに、','理由をそえてもう一度話しましょう。'],'en':'don\'t throw it away after one no. Add your reasons and speak up again.'},
 {'img':'d','mock':True},
]
