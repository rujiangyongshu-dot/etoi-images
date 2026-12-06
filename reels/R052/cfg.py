# 自動制作（12/6）型 F10 遅咲き・年齢（3巡目・年齢クイズ）（posts/05 セザンヌ《カード遊びをする人々》ほか）朝
# 画像：full.jpg は posts/05/src/cards.jpg を縦の画面に置いたもの（まわりはぼかし）。a・v は posts/05 で使った《リンゴの皿》《サント＝ヴィクトワール山》。rooms/ の画像は作り直していない。
# 構成：部屋→カードの男の寄りに「ピカソを動かした落選画家／芽が出ない時期の考え方」→「才能があればすぐ認められる？いいえ」→毎年のように落選→「絵がかけない」→50歳ごろの手紙→年齢クイズ（初めての個展は何歳？A25 B40 C56）→答えC→晩年の絵がピカソやマティスに影響→教訓→何年がんばっても結果が出ないとき→今はつみ重ねのとちゅう
IMAGES={'room':'../../rooms/05/room.jpg','c':'../../posts/05/src/cards.jpg','a':'../../posts/05/src/apples.jpg','v':'../../posts/05/src/victoire.jpg','full':'full.jpg'}
CATEGORY='結果が出ないとき'
ENDCARD='結果が出なくて悩んでいる友だちに、このクイズを出してみてください。'
DUR=[1.0,1.5,3.0,3.6,3.6,4.0,4.8,3.8,3.8,3.6,3.4,4.2]
END=1.8
XF=0.25
ZOOM=1.32
HSIZE=78
TSIZE=62
HOOK_Y=0.62
SLIDES=[
 {'img':'room','cam':(0.5,0.5,1.0),'t':['ピカソを動かした落選画家','芽が出ない時期の考え方'],'size':150,'en':'The rejected painter who moved Picasso — how to think when nothing is paying off yet.'},
 {'hook':True,'img':'c','cam':(0.55,0.47,0.4),'t':['ピカソを動かした落選画家','芽が出ない時期の考え方'],'size':130,'en':'The rejected painter who moved Picasso — how to think when nothing is paying off yet.'},
 {'img':'a','cam':(0.5,0.5,1.0),'t':['才能があれば、すぐに','認められる？ いいえ。'],'en':'If you have talent, do people notice right away? No.'},
 {'img':'a','cam':(0.83,0.76,0.55),'t':['セザンヌは、大きな展覧会に','毎年のように落とされました。'],'en':'Year after year, the big exhibition turned him down.'},
 {'img':'c','cam':(0.3,0.45,0.6),'t':['専門家には「絵がかけない」','とまで言われました。'],'en':'Critics even said he could not paint.'},
 {'img':'c','cam':(0.35,0.13,0.3),'t':['50歳ごろの手紙には','「よくない結果だけ」とあります。'],'en':'In a letter around age 50, he wrote that all he had gained were negative results.'},
 {'img':'full','cam':(0.5,0.5,1.0),'t':['初めての個展は、何歳？','A 25歳　B 40歳　C 56歳'],'en':'How old was he at his first solo show? A: 25   B: 40   C: 56'},
 {'img':'c','cam':(0.75,0.38,0.45),'t':['答えはC。56歳で、やっと','初めての個展が開かれました。'],'en':'The answer is C. At 56, he finally had his first solo show.'},
 {'img':'v','cam':(0.5,0.5,1.0),'t':['晩年の絵は、ピカソたち','次の画家を大きく動かしました。'],'en':'His late paintings deeply moved the next painters, such as Picasso.'},
 {'img':'v','cam':(0.4,0.35,0.75),'t':['芽が出るのがおそくても、','つみ重ねは消えません。'],'en':'Even if success comes late, what you build up is never wasted.'},
 {'img':'c','cam':(0.55,0.47,0.42),'t':['何年がんばっても、仕事で','結果が出ないとき。'],'en':'When years of hard work still bring no results,'},
 {'img':'v','cam':(0.5,0.5,1.0),'t':['今は、つみ重ねている','とちゅうだと考えましょう。'],'en':'think of now as the time you are still building up.'},
 {'img':'c','mock':True},
]
