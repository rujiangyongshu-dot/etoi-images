# 自動制作（12/9）型 F34 名画の事件簿（新型・クイズつき）（posts/20 ゴヤ《修道士ペドロ》6枚の連作・シカゴ美術館）昼
# 部屋（rooms/20、作り直していない）→6枚目の修道士の寄り→「強い相手には勝てない？いいえ」→本当の事件・盗賊が銃を向ける→クイズ（武器のない修道士が出したもの：Aお金 B靴 C十字架）→答えB・ふだんははだし→靴を差し出しながら銃をはらう→銃をうばう→にげる盗賊の足をうち縄でしばる→教訓→強い相手との交渉で→力でぶつからず、すきを1つさがす
IMAGES={'room':'../../rooms/20/room.jpg','g1':'g1.jpg','g2':'g2.jpg','g3':'g3.jpg','g4':'g4.jpg','g5':'g5.jpg','g6':'g6.jpg'}
CATEGORY='強い相手に負けそうなとき'
ENDCARD='交渉で弱気な同期に、「修道士は何を出した？」と送ってみてください。'
DUR=[1.0, 1.5, 3.0, 3.0, 3.6, 3.0, 3.0, 3.0, 3.0, 3.0, 3.0, 3.0]
END=1.8
XF=0.25
ZOOM=1.32
HSIZE=78
TSIZE=62
HOOK_Y=0.62
SLIDES=[
 {'img':'room','cam':(0.5,0.5,1.0),'t':['力で負けても、知恵で勝てる','素手で盗賊に勝つ ゴヤの6枚'],'size':150,'en':'Lose on strength, win with wits — Goya\'s six panels of an unarmed monk beating a bandit.'},
 {'hook':True,'img':'g6','cam':(0.36,0.5,0.62),'t':['力で負けても、知恵で勝てる','素手で盗賊に勝つ ゴヤの6枚'],'size':130,'en':'Lose on strength, win with wits — Goya\'s six panels of an unarmed monk beating a bandit.'},
 {'img':'g1','cam':(0.5,0.5,1.0),'t':['強い相手には、勝てない？','いいえ。ゴヤの6枚が答えです。'],'en':'Can\'t beat someone stronger? Wrong. Goya\'s six paintings give the answer.'},
 {'img':'g1','cam':(0.42,0.48,0.8),'t':['本当にあった事件です。','盗賊が、修道士に銃を向けました。'],'en':'This really happened in Spain. A bandit pointed a gun at a monk.'},
 {'img':'g2','cam':(0.5,0.5,1.0),'t':['武器のない修道士が出したのは？','A お金　B 靴　C 十字架'],'en':'The unarmed monk held something out. What was it? A: money B: shoes C: a cross'},
 {'img':'g2','cam':(0.6,0.52,0.5),'t':['答えはB、靴です。','ふだんは、はだしの修道士でした。'],'en':'The answer is B: shoes. He was a monk who usually went barefoot.'},
 {'img':'g2','cam':(0.42,0.45,0.55),'t':['靴を出しながら、','銃をはらいのけようとしました。'],'en':'Holding out the shoes, he tried to push the gun aside.'},
 {'img':'g3','cam':(0.6,0.45,0.75),'t':['次の絵で、','修道士は銃をうばいとります。'],'en':'In the next panel, the monk wrenches the gun away.'},
 {'img':'g5','cam':(0.45,0.5,0.9),'t':['にげる盗賊の足をうち、','縄でしばりあげました。'],'en':'He shot the fleeing bandit in the leg and tied him up with rope.'},
 {'img':'g3','cam':(0.62,0.42,0.6),'t':['力で負けていても、あわてずに','すきを見つければ勝てます。'],'en':'Even if you are weaker, stay calm, find an opening, and you can turn it around.'},
 {'img':'room','cam':(0.5,0.5,1.0),'t':['強い相手との交渉で、','力の差にあきらめそうなとき。'],'en':'When you are about to give up against a stronger side in a negotiation,'},
 {'img':'g2','cam':(0.55,0.47,0.6),'t':['力でぶつからずに、','相手のすきを1つさがしましょう。'],'en':'don\'t push back with force. Look for one opening.'},
 {'img':'g6','mock':True},
]
