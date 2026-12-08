# 自動制作（12/8）型 F33 クイズ（枚数クイズ・物語型）（posts/12 ゴッホ《寝室》2枚目・シカゴ美術館）夜
# 部屋（rooms/12、作り直していない）→ベッドの寄り→「だめになったらおしまい？いいえ」→クイズ（A1 B2 C3）→ゴッホが病院にいる間に川があふれ1枚目が傷む→弟のすすめで同じ絵をもう一度→「あの絵はまちがいなく最高の一枚」→母と妹へ小さな3枚目→答えC→教訓→作った資料が消えたとき→大事な仕事ならもう一度作る
IMAGES={'room':'../../rooms/12/room.jpg','d':'../../posts/12/src/master.jpg'}
CATEGORY='作ったものが消えたとき'
ENDCARD='資料やデータが消えて落ちこんでいる同期に、「何枚だと思う？」と聞いてみてください。'
DUR=[1.0, 1.5, 3.0, 3.6, 3.0, 3.0, 3.0, 3.0, 3.0, 3.0, 3.0]
END=1.8
XF=0.25
ZOOM=1.32
HSIZE=78
TSIZE=62
HOOK_Y=0.62
SCRIM=0.55
SLIDES=[
 {'img':'room','cam':(0.5,0.5,1.0),'t':['台なしでも、作り直せる','洪水で傷んだゴッホの寝室'],'size':150,'en':'Ruined is not the end — Van Gogh\'s Bedroom, damaged by a flood.'},
 {'hook':True,'img':'d','cam':(0.62,0.5,0.45),'t':['台なしでも、作り直せる','洪水で傷んだゴッホの寝室'],'size':130,'en':'Ruined is not the end — Van Gogh\'s Bedroom, damaged by a flood.'},
 {'img':'d','cam':(0.5,0.5,1.0),'t':['作ったものがだめになったら、','もうおしまいでしょうか？'],'en':'If something you made gets ruined, is that the end?'},
 {'img':'d','cam':(0.5,0.5,1.0),'t':['ゴッホの寝室の絵は何枚？','A 1枚　B 2枚　C 3枚'],'en':'How many Bedroom paintings did Van Gogh make? A: 1  B: 2  C: 3'},
 {'img':'d','cam':(0.72,0.55,0.55),'t':['ところが、ゴッホの入院中に、','川があふれて絵が傷みました。'],'en':'But while Van Gogh was in the hospital, a river flooded and damaged the painting.'},
 {'img':'d','cam':(0.27,0.4,0.5),'t':['ゴッホは弟のすすめで、','同じ絵をもう一度かきました。'],'en':'On his brother\'s advice, he painted the same picture again.'},
 {'img':'d','cam':(0.62,0.08,0.3),'t':['手紙には「あの絵はまちがいなく','最高の一枚だ」と書いています。'],'en':'He wrote that the first one was "certainly the best."'},
 {'img':'d','cam':(0.1,0.65,0.45),'t':['答えはC。母と妹へのおくり物に、','小さな3枚目もかきました。'],'en':'The answer is C: he also painted a small third one as a gift for his mother and sister.'},
 {'img':'d','cam':(0.5,0.5,1.0),'t':['だめになっても、作り直せば、','大事なものは残せます。'],'en':'Even when something is ruined, you can keep what matters by making it again.'},
 {'img':'room','cam':(0.5,0.5,1.0),'t':['パソコンが止まって、作った','資料が消えてしまったとき。'],'en':'When your computer crashes and the document you made is gone,'},
 {'img':'d','cam':(0.62,0.5,0.6),'t':['大事な仕事なら、','もう一度作る価値があります。'],'en':'if the work matters, it is worth making again.'},
 {'img':'d','mock':True},
]
