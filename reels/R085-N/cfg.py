# 自動制作（12/17）シリーズ #7・型 F10 遅咲き・逆転（9巡目・新作品）（posts/89）昼
# 逆転：展覧会で落とされ「女性に絵はかけない」と言われた画家 → 絵の前に警官が立つほど人が集まり、ヴィクトリア女王のものになる
IMAGES={'room':'../../rooms/89/room.jpg','d':'../../posts/89/src.jpg','full':'full.jpg'}
CATEGORY='案がボツになったとき'
ENDCARD='この一言を、会議で案をボツにされた後輩に、送ってあげてください。'
ENDCARD2='次は #8：父の絵とうたがわれた画家。フォローして一緒に。'
DUR=[1.0, 1.5, 3.0, 3.0, 3.0, 3.0, 3.0, 3.0, 3.0, 2.5, 3.0, 3.0, 3.0]
END=3.0
XF=0.25
ZOOM=1.32
HSIZE=78
TSIZE=62
HOOK_Y=0.62
SCRIM=0.4
SLIDES=[
 {'img':'room','cam':(0.5, 0.5, 1),'t':['落選画家の絵を、女王が買った', 'ボツにされても、出していい'],'size':150,'en':"A queen bought the turned-down painter's work — rejected? Send in the next one."},
 {'hook':True,'img':'d','cam':(0.36, 0.6, 0.75),'t':['落選画家の絵を、女王が買った', 'ボツにされても、出していい'],'size':130,'en':"A queen bought the turned-down painter's work — rejected? Send in the next one."},
 {'img':'d','cam':(0.57, 0.6, 0.8),'t':['イギリスの女性画家の絵は、', '展覧会で落とされました。'],'en':"An English woman's paintings were turned down by the big exhibition."},
 {'img':'d','cam':(0.14, 0.5, 0.95),'t':['有名な評論家は『女性に', '絵はかけない』と言いました。'],'en':'A famous critic said that women could not paint.'},
 {'img':'d','cam':(0.74, 0.62, 0.75),'t':['それでも彼女は、', '絵を出し続けました。'],'en':'Still, she kept sending in her work.'},
 {'img':'d','cam':(0.62, 0.75, 0.6),'t':['かいたのは、勝つ場面でなく', 'つかれきった兵隊です。'],'en':'She painted not a victory, but worn-out soldiers.'},
 {'img':'full','cam':(0.5, 0.5, 1),'t':['すると人がおしよせ、絵の', '前に警官が立ちました。'],'en':'Crowds rushed in, and a policeman had to stand by the picture.'},
 {'img':'room','cam':(0.5, 0.5, 1),'t':['ヴィクトリア女王もほしがり、', '買い手がゆずりました。'],'en':'Queen Victoria wanted it too, so the man who ordered it gave it up.'},
 {'img':'d','cam':(0.36, 0.6, 0.7),'t':['『かけない』と言った人も、', 'まちがいをみとめました。'],'en':'Even the critic admitted that he had been wrong.'},
 {'hook':True,'img':'d','cam':(0.16, 0.45, 0.8),'t':['あなたが、', 'だめなんじゃない。'],'size':112,'en':'It does not mean that you are not good enough.'},
 {'img':'d','cam':(0.57, 0.6, 0.8),'t':['一度の『だめ』で、', 'あなたの力は決まりません。'],'en':'One "no" does not decide what you can do.'},
 {'img':'room','cam':(0.5, 0.5, 1),'t':['会議で、あなたの案が', 'ボツになったとき。'],'en':'When the idea you worked hard on is rejected at a meeting,'},
 {'img':'full','cam':(0.5, 0.5, 1),'t':['終わりにせず、', '次の案を出しましょう。'],'en':'do not stop there. Bring your next idea.'},
 {'img':'d','mock':True},
]
