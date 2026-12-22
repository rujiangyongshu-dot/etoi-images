# 自動制作（12/22）シリーズ #25・F41 ビフォー・アフター（posts/111）夜
# 逆転：いたみ・馬小屋・爆撃・ぬり直し → 女性の修復家が約20年かけてレオナルドの絵の具を取りもどした
IMAGES={'room': '../../rooms/111/room.jpg', 'd': '../../posts/111/src.jpg', 'b': '../../posts/111/before.jpg'}
CATEGORY='ビフォー・アフター'
ENDCARD='この変化、企画を勝手に直された同期に、見せてあげてください。'
ENDCARD2='次は #26：ゴッホが病院で描いた、あの花。フォローして一緒に。'
DUR=[1.0, 2.0, 3.0, 3.0, 3.0, 3.0, 3.0, 3.0, 3.0, 2.5, 3.0, 3.0, 3.0]
END=2.1
XF=0.25
ZOOM=1.32
HSIZE=78
TSIZE=62
HOOK_Y=0.62
SCRIM=0.6
SLIDES=[
 {'img': 'room', 'cam': (0.5, 0.5, 1.0), 't': ['ダ・ヴィンチの絵が、馬小屋に', '20年かけて、生き返った'], 'en': "Da Vinci's painting ended up in a horse stable. It took 20 years to bring it back.", 'size': 150},
 {'img': 'b', 'cam': (0.5, 0.5, 3.0), 't': ['修復の前は、', 'こんなにくすんでいました。'], 'en': 'Before the restoration, it looked this dull.', 'hook': True, 'size': 120},
 {'img': 'd', 'cam': (0.5, 0.5, 3.0), 't': ['よごれを取ると、', 'こうなりました。'], 'en': 'After the dirt was removed, it looked like this.', 'hook': True, 'size': 120},
 {'img': 'b', 'cam': (0.5, 0.45, 1.0), 't': ['完成から20年ほどで、', 'もういたみはじめました。'], 'en': 'Only about 20 years after it was finished, it began to fall apart.'},
 {'img': 'd', 'cam': (0.75, 0.5, 1.0), 't': ['のちに兵士たちが、この部屋を', '馬小屋に使ったと伝えられます。'], 'en': 'Later, soldiers are said to have used the room as a horse stable.'},
 {'img': 'b', 'cam': (0.5, 0.5, 3.0), 't': ['戦争の爆撃で、屋根と', 'かべがこわれました。'], 'en': 'War bombs destroyed the roof and walls.'},
 {'img': 'd', 'cam': (0.5, 0.45, 1.0), 't': ['でも、絵のかべは砂ぶくろで', '守られて、残りました。'], 'en': 'But the painted wall, protected by sandbags, survived.'},
 {'img': 'b', 'cam': (0.3, 0.5, 1.0), 't': ['いたむたびに、上から', 'ぬり直されてきました。'], 'en': 'Each time it was damaged, people painted over it.'},
 {'img': 'd', 'cam': (0.5, 0.45, 0.8), 't': ['1人の女性の修復家が、約20年', 'かけて、よごれを取りました。'], 'en': 'One woman restorer spent about 20 years removing the layers.'},
 {'img': 'd', 'cam': (0.5, 0.45, 0.7), 't': ['手を加えられても、', 'あなたの仕事は消えません。'], 'en': 'Even if others change it, your work does not disappear.', 'hook': True, 'size': 120},
 {'img': 'd', 'cam': (0.5, 0.5, 3.0), 't': ['人にぬり直されても、', '本物は下に残っています。'], 'en': 'Even when others paint over it, the real thing stays underneath.'},
 {'img': 'room', 'cam': (0.5, 0.5, 1.0), 't': ['自分の企画を、上の人に', '勝手に直されたとき。'], 'en': 'When your boss rewrites your plan without asking,'},
 {'img': 'd', 'cam': (0.5, 0.45, 1.0), 't': ['『もとの良さは、', '消えていない』と考えます。'], 'en': 'think, “The good part of my work is still there.”'},
 {'img':'d','mock':True},
]
