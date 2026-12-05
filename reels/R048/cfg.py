# 自動制作（12/5）型 F32 隠れたもの探し（2巡目）（posts/43 ラ・トゥール《女占い師》）夜
# 画像：full.jpg は posts/43/src.jpg を縦の画面に置いたもの（上下はぼかし）。rooms/ の画像は作り直していない。
# 構成：部屋→若者の顔に「ルーヴルが逃したスリの名画／うまい話ほど、手もとを見る」→「2つぬすまれている」→「3秒さがして」→答え1 さいふ（金の円）→答え2 メダル（金の円）→占い師が話す間、夢中で気づかない若者→約300年後に見つかる→ルーヴルが先をこされる→アメリカへ・フランスで大さわぎ→教訓→もうけ話・売りこみの場面→お金と条件を見る
IMAGES={'room':'../../rooms/43/room.jpg','d':'../../posts/43/src.jpg','full':'full.jpg'}
CATEGORY='だまされない'
ENDCARD='友だちに、クイズとして送ってみてください。'
DUR=[1.0,1.5,2.8,3.5,3.4,3.4,3.2,3.2,3.2,3.4,3.4,3.4,4.0]
END=1.8
XF=0.25
ZOOM=1.32
HSIZE=78
TSIZE=62
HOOK_Y=0.62
SCRIM=0.3
SLIDES=[
 {'img':'room','cam':(0.5,0.5,1.0),'t':['ルーヴルが逃したスリの名画','うまい話ほど、手もとを見る'],'size':150,'en':'The pickpocket painting the Louvre missed — the better the offer, the more you watch your hands.'},
 {'hook':True,'img':'d','cam':(0.4,0.2,0.5),'t':['ルーヴルが逃したスリの名画','うまい話ほど、手もとを見る'],'size':130,'en':'The pickpocket painting the Louvre missed — the better the offer, the more you watch your hands.'},
 {'img':'full','cam':(0.5,0.5,1.0),'t':['この絵で、2つの物が','ぬすまれています。'],'en':'In this painting, two things are being stolen.'},
 {'img':'full','cam':(0.5,0.5,1.0),'t':['見つけられますか？','3秒さがしてください。'],'en':'Can you find them? Take three seconds.'},
 {'img':'d','cam':(0.244,0.85,0.3),'ring':(0.244,0.826,120),'t':['1つ目は左。','若者のさいふです。'],'en':'One, on the left: the young man\'s purse.'},
 {'img':'d','cam':(0.585,0.81,0.3),'ring':(0.585,0.78,120),'t':['2つ目はまん中。','金のメダルを切っています。'],'en':'Two, in the middle: someone is cutting off his gold medal.'},
 {'img':'d','cam':(0.4,0.25,0.35),'t':['占い師が話す間、若者は','夢中で気づきません。'],'en':'While the fortune-teller talks, the young man, spellbound, notices nothing.'},
 {'img':'d','cam':(0.6,0.22,0.4),'t':['約300年後、この絵は','フランスで見つかります。'],'en':'About 300 years after it was painted, it was found in France.'},
 {'img':'d','cam':(0.15,0.3,0.45),'t':['ルーヴルは買えず、','画商のものになりました。'],'en':'The Louvre failed to buy it; an art dealer got it.'},
 {'img':'d','cam':(0.5,0.5,1.0),'t':['絵はアメリカへ行き、','フランスは大さわぎしました。'],'en':'It went to America, and France was in an uproar.'},
 {'img':'d','cam':(0.62,0.83,0.35),'t':['話に夢中になると、','大事なものを見落とします。'],'en':'When you\'re caught up in the talk, you miss what matters.'},
 {'img':'d','cam':(0.82,0.3,0.4),'t':['もうけ話や、強い売りこみを','聞いているとき。'],'en':'When you hear a get-rich offer or a hard sales pitch,'},
 {'img':'d','cam':(0.244,0.85,0.3),'t':['話す人より、自分のお金と','条件を見ましょう。'],'en':'watch your own money and the terms, not the speaker.'},
 {'img':'d','mock':True},
]
