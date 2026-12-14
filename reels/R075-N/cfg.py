# 自動制作（12/14）型 F10 遅咲き・逆転（6巡目・二択クイズつき・使い回し：R025 F20 の勝ち筋）（posts/55 マネ《鉄道》／モデル ヴィクトリーヌ・ムーラン）朝
# 部屋の画像は rooms/55（作り直していない。ETOIの彼女の在庫が尽きたため古い部屋を使う）。
# 構成：部屋→彼女の顔の寄り「脇役でも、主役を追いこせる／マネに勝ったモデル」→モデルは脇役？→13年後にマネに勝った→名前→モデルの絵が非難→モデルで終わらず絵を学ぶ→二択クイズ（1876年、選ばれたのは？）→答えB→教訓→職場で手伝う人としか見られないとき→今は学ぶ時間
IMAGES={'room':'../../rooms/55/room.jpg','d':'../../posts/55/src.jpg'}
CATEGORY='立場'
ENDCARD='サポート役で悩んでいる同期に、このクイズを出してみてください。'
DUR=[1.0,1.5,3.0,3.4,3.2,3.8,3.8,4.6,4.0,3.6,3.6,4.0]
END=1.8
XF=0.25
ZOOM=1.32
HSIZE=78
TSIZE=62
HOOK_Y=0.62
SLIDES=[
 {'img':'room','cam':(0.5,0.52,1.0),'t':['マネに勝ったモデル', '脇役でも、主役を追いこせる'],'size':150,'en':'The model who beat Manet — even a supporting player can overtake the star.'},
 {'hook':True,'img':'d','cam':(0.24,0.335,0.22),'t':['マネに勝ったモデル', '脇役でも、主役を追いこせる'],'size':130,'en':'The model who beat Manet — even a supporting player can overtake the star.'},
 {'img':'d','cam':(0.26,0.34,0.36),'t':['絵のモデルは、ただの','脇役だと思いますか？'],'en':'Do you think a painter\'s model is just a side character?'},
 {'img':'d','cam':(0.24,0.36,0.42),'t':['この女性は、13年後に','あのマネに勝ちました。'],'en':'Thirteen years later, this woman beat the famous Manet.'},
 {'img':'d','cam':(0.22,0.30,0.30),'t':['彼女の名前はムーラン。','マネの絵のモデルでした。'],'en':'Her name was Victorine Meurent. She was Manet\'s model.'},
 {'img':'d','cam':(0.30,0.45,0.60),'t':['彼女がモデルをした絵は、','発表のとき、強く非難されました。'],'en':'A painting she posed for was harshly attacked when it was shown.'},
 {'img':'d','cam':(0.26,0.70,0.32),'t':['でも彼女はモデルで終わらず、','自分で絵を学び始めます。'],'en':'But she did not stop at being a model; she began studying painting herself.'},
 {'img':'d','cam':(0.62,0.42,0.55),'t':['1876年の大きな展覧会。','選ばれたのは？ A マネ B 彼女'],'en':'At the big 1876 exhibition, who was accepted? A: Manet  B: her'},
 {'img':'d','cam':(0.24,0.335,0.24),'t':['答えはB。彼女の絵が選ばれ、','マネの絵は落とされました。'],'en':'The answer is B. Her painting was accepted, and Manet\'s was rejected.'},
 {'img':'d','cam':(0.30,0.45,0.60),'t':['今の役で、あなたの','ねうちは決まりません。'],'en':'Your current role does not decide your worth.'},
 {'img':'d','cam':(0.26,0.34,0.36),'t':['職場で「手伝う人」としか','見てもらえないとき。'],'en':'When people at work only see you as the helper,'},
 {'img':'d','cam':(0.50,0.50,1.00),'t':['今は、次の役のために','学ぶ時間だと考えましょう。'],'en':'think of now as time to learn for your next role.'},
 {'img':'d','mock':True},
]
