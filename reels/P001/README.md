# P001 試作：動く名画（2026-12-21・未投稿・オーナー判断待ち）
- 動く部分：Flow（Omni 1.2 Flash・無料枠24クレジット）で posts/102 の絵を8秒動かした。Mac: ETOI-エトワ-/制作/動く名画/monalisa_prado_motion.mp4
- 作り方：reel2.py で cfg.py を書き出し（still.mp4）→ ffmpeg で「still 0〜1秒（部屋）＋動画8秒（ov_hook.png を0.6秒から重ねる・音なし）＋still 1秒〜最後」を concat。完成：Mac の 試作_動く名画_モナリザ.mp4（46.5秒）
- 部屋：tools/room_any.py posts/102/src.jpg（cfg の IMAGES は試作用の絶対パス。正式化するときは rooms/102 に作る）
- Flow の注意：肌の出た絵（ヴァラドン「青い部屋」）は性的内容の判定で生成できない。動画の取り出しはページ内 fetch が CORS で失敗→ Flow の編集画面のダウンロード（720p）を使う
