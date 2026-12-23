# AIどうしの引き継ぎメモ

どのAI（Claude・ChatGPT・Codex・Gemini・Muse）も、作業の終わりにいちばん上へ1行足します。新しいものが上。
形：`日付 / AI / やったこと / PR / 残り・次の人へ`

- 2026-12-23 / Claude / テコ入れ③：地域記事の共通の定型文を減らす（gencity.py）。千葉市の見積導線を gencity.py に移したので、生成し直しても消えない / 本PR / 次は検索の多い上位20記事の照合（エリア担当の手順）
- 2026-12-23 / Claude / テコ入れ②：/guide/mochikomi/ に年末年始の節と158市区の表（topics.py が地域記事から集める） / 本PR / 次は地域記事の定型文を減らす（gencity.py。千葉市の見積導線 #99 は生成物にだけあるので移す）
- 2026-12-23 / Claude / 全ページに Google AdSense 自動広告（ca-pub-7369460244267216）と ads.txt を追加、/about/ に広告の配信と Cookie の説明 / 本PR / アドセンス管理画面で hinata.shiokonbu.com を追加・審査（Nori のログインが必要）
- 2026-12-23 / Claude / コアアップデート後のテコ入れ①：#96（申し込みの見出し）を main に載せ直し / 本PR / 地域記事の生成物に手で入れた欄（千葉市の見積導線 #99、あわせて読みたいの /guide/ihin/ カード #100）が gencity.py に無いので、生成し直すと消える。次の定型文PRで gencity.py に移す
- 2026-12-01 / Claude / 全ページに /track.js（外部リンク・収益リンク lead_click・電話・記事→診断のクリック計測）を追加 / 本PR / GA4 で lead_click と diag_done をキーイベントにする（Nori）。アフィリのリンクには rel="sponsored" か data-link="ihin" をつける

- 2026-11-30 / Claude / 習志野市の切れたリンク（hikkoshi.html）を市のFAQ clean9_1.html に替え、本文をFAQの言い方に合わせた。/guide/ihin/ の表に習志野市を戻した / このPR / —
- 2026-11-30 / Claude / 遺品整理・生前整理の入口 /guide/ihin/ を追加（批判役2回）。市区の表は手書きなので地域記事を直したら合わせる。習志野市の hikkoshi.html は404（/guide/narashino/ も要修正） / このPR / 見積の受け皿（紹介料の有無）は Nori さんの決定待ち
- 2026-11-30 / ChatGPT / 千葉市記事1本で市が案内する外部見積もりへの導線を検証。個人情報・支払い・独自受付を扱わず、hinata_chiba_quote_click だけ記録 / このPR / 14日後に表示とクリックを確認。提携・成約・報酬は未確認
- 2026-11-22 / Claude / どのAIでも同じ作業ができるように docs/ai/ と GEMINI.md を用意 / このPR / —
