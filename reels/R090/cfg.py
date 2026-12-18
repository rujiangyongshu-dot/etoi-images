# 自動制作（12/18）シリーズ #12・F20 失敗作と呼ばれた名画（9巡目・新作品・逆転）（posts/81）朝
# 逆転：王妃にたのまれてかいたのに大さわぎになり、会員として初めての展覧会で絵を外された女性画家 → すぐにかき直し、同じ展覧会が終わる前に新しい絵をかざる
# 12/17の打ち手：代弁の一言を3ショット目にも出す
IMAGES={'room':'../../rooms/81/room.jpg','d':'src_crop.jpg','full':'full.jpg'}
CATEGORY='指示どおりで怒られたとき'
ENDCARD='この一言を、指示どおりにやって、怒られた後輩に送ってあげてください。'
ENDCARD2='次は #13。フォローして、次の名画へ一緒に。'
DUR=[1.0, 1.5, 2.5, 3.0, 3.0, 3.0, 3.0, 3.0, 3.0, 2.5, 3.0, 3.0, 3.0]
END=2.1
XF=0.25
ZOOM=1.32
HSIZE=78
TSIZE=62
HOOK_Y=0.62
SCRIM=0.6
SLIDES=[
 {'img':'room','cam':(0.5, 0.5, 1.0),'t':['指示通りで怒られても、勝てる', '炎上したマリー・アントワネット'],'size':150,'en':'Blamed for doing as you were told? You can still win — the Marie Antoinette portrait that caused a scandal.'},
 {'hook':True,'img':'d','cam':(0.5, 0.37, 0.62),'t':['指示通りで怒られても、勝てる', '炎上したマリー・アントワネット'],'size':130,'en':'Blamed for doing as you were told? You can still win — the Marie Antoinette portrait that caused a scandal.'},
 {'hook':True,'img':'d','cam':(0.5, 0.37, 0.62),'t':['怒られたのは、', 'あなたのせいじゃない。'],'size':120,'en':'Getting blamed was not your fault.'},
 {'img':'d','cam':(0.45, 0.6, 0.6),'t':['女性画家が、王妃にたのまれて', 'この絵をかきました。'],'en':'A woman painter made this portrait at the queen’s request.'},
 {'img':'d','cam':(0.45, 0.5, 0.45),'t':['でも『下着のような服だ』と', '大さわぎになります。'],'en':'But people cried, “That looks like underwear!”'},
 {'img':'d','cam':(0.5, 0.45, 0.95),'t':['たのまれてかいたのに、絵は', '展覧会から外されました。'],'en':'She had painted it on request, yet it was taken out of the show.'},
 {'img':'d','cam':(0.85, 0.47, 0.42),'t':['しかも、国の画家の会に入って', '初めての展覧会でした。'],'en':'And it was her first show as a member of the royal academy.'},
 {'img':'d','cam':(0.5, 0.35, 0.5),'t':['画家はすぐ、同じポーズで', '絹のドレスの王妃をかきます。'],'en':'But she quickly painted the queen again: same pose, now in a silk dress.'},
 {'img':'full','cam':(0.5, 0.5, 1.0),'t':['その新しい絵は、展覧会が', '終わる前にかざられました。'],'en':'The new portrait was on the wall before the show ended.'},
 {'hook':True,'img':'d','cam':(0.5, 0.37, 0.62),'t':['怒られたのは、', 'あなたのせいじゃない。'],'size':120,'en':'Getting blamed was not your fault.'},
 {'img':'d','cam':(0.5, 0.4, 0.8),'t':['怒られても、直してすぐ', '出せば、取り返せます。'],'en':'Even if you are blamed, you can fix it, show it again, and win it back.'},
 {'img':'room','cam':(0.5, 0.5, 1.0),'t':['上司の言う通りにしたのに、', '自分が怒られたとき。'],'en':'When you did what your boss said and still got blamed,'},
 {'img':'d','cam':(0.5, 0.37, 0.62),'t':['よかった所は残して、', '1か所だけ変えて出しましょう。'],'en':'keep what was good, change one thing, and show it again.'},
 {'img':'d','mock':True},
]
