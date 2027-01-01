# ウェブ予約できる自治体（2026-10-30〜31 確認）

`python3 tools/guide/areas.py .` が地域記事と `tools/guide/booking.json` から作る一覧。手で直さない。
予約サイトの「形」は URL から分けたもので、同じ形なら空き枠の見張りを同じしくみで作れる見込み（運営会社は確かめていない）。
メール登録＝申し込みの前にメールアドレスの登録が要ると公式・予約サイトで確かめたもの（空欄は未確認）。

| 地域 | ウェブ予約 | 予約サイト | 形 | メール登録 | メモ |
|---|---|---|---|---|---|
| [我孫子市](/guide/abiko/) | ◯ だれでも | https://s-kantan.jp/toppage-chiba-t/top/municipalitySelection_initDisplay.action | 独自 |  |  |
| [足立区](/guide/adachi/) | ◯ だれでも | https://ecolife.e-tumo.jp/sodai-adachi-u/ | e-tumo.jp |  |  |
| [上尾市](/guide/ageo/) | ◯ だれでも | https://apply.e-tumo.jp/city-ageo-saitama-u/profile/userLogin_initDisplay?nextURL=CqTLFdO4voZHuPTdfqR%2B5N7dRrdLP0zYtUINsUzZVMu6FfqtX6L0xoUsjq5vuNFNDi5fGIqMAk9s%0D%0AKTyW032Ql8RiKGMscmvTIe1dD2WrZycU4pzKp4jJNA%3D%3D4LmoBSC2iOM%3D%0D%0A | e-tumo.jp |  | 1世帯月1回・3点まで |
| [会津若松市](/guide/aizuwakamatsu/) | ◯ だれでも | https://logoform.jp/form/hMVH/1657895 | logoform.jp（フォーム） |  | ネット申し込みは決まった品目だけ（収集日はあとでメールで知らせる・日の指定はできない）。一覧にない品目は電話で。1回3点まで |
| [明石市](/guide/akashi/) | ◯ だれでも | https://sodai.city.akashi.lg.jp/ | 独自 |  |  |
| [昭島市](/guide/akishima/) | ◯ だれでも | https://akishima.sodai.jp/ | 独自 |  |  |
| [秋田市](/guide/akita/) | △ 条件つき | https://sodai-sys.jp/akita/users/ | 独自 |  | 締め切りは収集希望日の5日前。一覧にない品目は電話 |
| [尼崎市](/guide/amagasaki/) | ◯ だれでも | https://www.ogatagomi-amagasaki.jp/eco/view/amagasaki/top.html | /eco/view/ 形式 |  |  |
| [安城市](/guide/anjo/) | ◯ だれでも | https://anjosodaigomi.com/ | 独自 |  |  |
| [青森市](/guide/aomori/) | × 電話など | — | — |  | 申し込みは電話だけ（ネット・ファクス・メールは不可） |
| [荒川区](/guide/arakawa/) | ◯ だれでも | https://www2.sodai-web.jp/arakawa/index.html | sodai-web.jp |  |  |
| [旭川市](/guide/asahikawa/) | ◯ だれでも | https://www.city.asahikawa.hokkaido.jp/kurashi/271/272/osirasegomi/d079727.html | 独自 |  | 締め切りは収集日の3日前（土日祝を除く）。1回10点まで |
| [朝霞市](/guide/asaka/) | ◯ だれでも | https://apply.e-tumo.jp/city-asaka-saitama-u/offer/offerList_detail?tempSeq=2113 | e-tumo.jp |  | 1回5点まで |
| [足利市](/guide/ashikaga/) | △ 条件つき | https://lgpos.task-asp.net/cu/092029/ea/residents/procedures/apply/1baa7a95-ace3-4d29-9130-ec74f38369fc/start | task-asp.net（フォーム） |  | オンライン申請システムの利用者登録が必要 |
| [芦屋市](/guide/ashiya/) | × 電話など | — | — |  | 申し込みは電話のみ（ファクスで仮申し込み） |
| [厚木市](/guide/atsugi/) | ◯ だれでも | https://www.sodai-atsugi.jp/eco/view/atsugi/top.html | /eco/view/ 形式 |  |  |
| [綾瀬市](/guide/ayase/) | ◯ だれでも | https://logoform.jp/form/joWK/235264 | logoform.jp（フォーム） |  |  |
| [別府市](/guide/beppu/) | ◯ だれでも | https://www.city.beppu.oita.jp/seikatu/kankyou_gomi/g_siwake/sodai.html | 独自 |  | 電子申請（申込フォームは市の粗大ごみのページから） |
| [文京区](/guide/bunkyo/) | ◯ だれでも | https://ecolife.e-tumo.jp/sodai-bunkyo-tokyo-u/ | e-tumo.jp |  |  |
| [千葉市](/guide/chiba/) | ◯ だれでも | https://www.sodai-web.jp/chiba/index.html | sodai-web.jp |  |  |
| [茅ヶ崎市](/guide/chigasaki/) | △ 条件つき | https://www.city.chigasaki.kanagawa.jp/kankyo/gomi/1067062.html | 独自 |  | 市公式LINEで申し込めるのは市民だけ・写真が必要・締め切りは収集日の5日前（土日を除く）。引越しで出た大型ごみは原則として持ち込み |
| [筑紫野市](/guide/chikushino/) | ◯ だれでも | https://www.city.chikushino.fukuoka.jp/site/gomi/45613.html | 独自 |  | ウェブのフォームはなく市公式LINEで申し込む（カードかPayPay・1回10個まで・写真の添付が要る）。粗大ごみシールで払うときは地区の担当収集業者へ電話 |
| [千代田区](/guide/chiyoda/) | ◯ だれでも | https://ecolife.e-tumo.jp/sodai.city.chiyoda-u/offer/offerList_initDisplay | e-tumo.jp |  |  |
| [調布市](/guide/chofu/) | ◯ だれでも | https://sodai.city.chofu.tokyo.jp/ | 独自 |  |  |
| [中央区](/guide/chuo/) | ◯ だれでも | https://ecolife.e-tumo.jp/kankyo-chuo-tokyo-u/ | e-tumo.jp |  |  |
| [大東市](/guide/daito/) | △ 条件つき | https://s-kantan.com/kankyo-daito-u/ | 独自 |  | 前に電話で申し込んだ人だけ |
| [江別市](/guide/ebetsu/) | × 電話など | — | — |  | 申し込みは大型ごみ受付センターの電話だけ（収集希望日の2週間前〜3日前・1回3点まで） |
| [海老名市](/guide/ebina/) | ◯ だれでも | https://nav.cx/bHjpcBr | 独自 |  | 市のLINEから |
| [江戸川区](/guide/edogawa/) | ◯ だれでも | https://ecolife.e-tumo.jp/edogawa.tokyo-u/offer/offerList_initDisplay | e-tumo.jp | 要 |  |
| [府中市](/guide/fuchu/) | ◯ だれでも | https://www.eg-resource.jp/sodai_fuchu/web/ | eg-resource.jp |  |  |
| [富士市](/guide/fuji/) | × 電話など | — | — |  | 申し込みの制度はありません。月1回の「不燃・粗大・危険ごみの日」に資源物集積所へ出します |
| [藤枝市](/guide/fujieda/) | × 電話など | — | — |  | 市が申し込みで集める収集はなし（持ち込み） |
| [富士見市](/guide/fujimi/) | ◯ だれでも | https://ecody.jp/fujimi | 独自 |  |  |
| [ふじみ野市](/guide/fujimino/) | × 電話など | — | — |  | 申し込み不要（シール券を貼って集積所へ） |
| [富士宮市](/guide/fujinomiya/) | × 電話など | — | — |  | 申し込み不要（年4回の粗大ごみの日） |
| [藤沢市](/guide/fujisawa/) | ◯ だれでも | https://sodai-sys.jp/fujisawa/users/ | 独自 |  |  |
| [深谷市](/guide/fukaya/) | × 電話など | — | — |  | 申し込みの記載なし（毎週火曜の収集日に出す） |
| [福井市](/guide/fukui/) | ◯ だれでも | https://shinsei.e-fukui.lg.jp/SksJuminWeb/EntryForm?id=b9Lkahm3 | 独自 | 要 | メールアドレスを入れると申請のしかたがメールで届きます（1人1件まで） |
| [福岡市](/guide/fukuoka/) | ◯ だれでも | https://sodaigomi-kankyo.city.fukuoka.lg.jp/<br>https://www.city.fukuoka.lg.jp/kankyo/kateigomi/hp/LINE-sodaigomi.html | 独自 |  |  |
| [福島市](/guide/fukushima/) | △ 条件つき | https://logoform.jp/form/PBtX/801001 | logoform.jp（フォーム） |  | フォームは仮受付。担当者からの電話で正式な申し込みになります |
| [福山市](/guide/fukuyama/) | × 電話など | — | — |  | 申し込みの制度は見当たりません。ステーション収集に出します |
| [船橋市](/guide/funabashi/) | ◯ だれでも | https://www.sodai-funabashi.jp/ | 独自 |  |  |
| [福生市](/guide/fussa/) | ◯ だれでも | https://logoform.jp/form/dHoV/528378<br>https://logoform.jp/form/dHoV/532674 | logoform.jp（フォーム） |  |  |
| [岐阜市](/guide/gifu/) | × 電話など | https://logoform.jp/form/BcLm/62949 | logoform.jp（フォーム） |  | 収集の予約は電話だけ。インターネット（オンライン受付）は持ち込み（直接搬入）の予約に使えます |
| [宜野湾市](/guide/ginowan/) | × 電話など | — | — |  |  |
| [羽曳野市](/guide/habikino/) | × 電話など | — | — |  | 申し込み不要。もえる大きなごみは奇数月、もえないごみは偶数月に地区ごとの日に「不用品」と貼り紙をして出す。引越しなどの多量ごみ・マットレスなどは協同組合へ（有料） |
| [八戸市](/guide/hachinohe/) | × 電話など | — | — |  | 2026年10月31日時点では電話だけ。ごみ収集アプリでの受付が2026年11月から始まる予定（市のページで確認） |
| [八王子市](/guide/hachioji/) | ◯ だれでも | https://sodai.city.hachioji.tokyo.jp/eco/view/hachioji/top.html | /eco/view/ 形式 |  |  |
| [秦野市](/guide/hadano/) | ◯ だれでも | https://dshinsei.e-kanagawa.lg.jp/142115-u/offer/offerList_initDisplay | 独自 |  | 先にID登録が必要。収集日の1週間前まで、1回5点まで |
| [函館市](/guide/hakodate/) | × 電話など | — | — |  | 申し込みは電話だけ（1回3点まで）。持ち込み先の予約はネットでもできます |
| [白山市](/guide/hakusan/) | × 電話など | — | — |  | 申し込みの制度はない。地区ごとに月1回の燃やす粗大ごみ・燃えないごみの日に集積所へ出す |
| [浜松市](/guide/hamamatsu/) | ◯ だれでも | https://www.city.hamamatsu.shizuoka.jp/ippai/gomi/dashikata/dashikata/renrakugomi_line.html<br>https://www.city.hamamatsu.shizuoka.jp/ippai/gomi/dashikata/dashikata/renrakugomi_in_nagare.html | 独自 |  |  |
| [半田市](/guide/handa/) | ◯ だれでも | https://logoform.jp/form/tY8C/524961<br>https://logoform.jp/form/tY8C/1379195 | logoform.jp（フォーム） |  | ネットの申込フォームは処理券払い版とカード・PayPay払い版の2つ。収集は毎週水曜、予約枠が埋まると締め切り |
| [廿日市市](/guide/hatsukaichi/) | × 電話など | — | — |  | 申し込みは要らない。長さで決まるシール（200〜600円）を貼って、地区の大型ごみの日（月1回）にごみ置き場へ。家の前まで取りに来てほしいときはシルバー人材センターの戸別収集（電話・有料） |
| [東広島市](/guide/higashihiroshima/) | × 電話など | — | — |  | 申し込み制度なし（地域の粗大ごみの日か持ち込み） |
| [東久留米市](/guide/higashikurume/) | ◯ だれでも | https://logoform.jp/form/985h/938947 | logoform.jp（フォーム） |  |  |
| [東村山市](/guide/higashimurayama/) | ◯ だれでも | https://sodai-sys.jp/higashimurayama/users/ | 独自 |  | 1か月に同じ世帯で3回まで、1回8点まで |
| [東近江市](/guide/higashiomi/) | △ 条件つき | https://www.city.higashiomi.shiga.jp/kurashi_tetsuzuki/gomi_recycle/1001636/1001692/1008564.html | 独自 |  | ウェブのフォームはなく市公式LINEで申し込み（回収希望日の前週金曜正午まで・カードかPayPay払い）。清掃センターへ運べない人向けの有料収集。電話は収集日の4日前まで |
| [東大阪市](/guide/higashiosaka/) | △ 条件つき | https://www.ogomi-higashiosaka.jp/eco/view/higashiosaka/top.html | /eco/view/ 形式 |  | インターネット受付は、前に電話で申し込んだことがあり住所・氏名が変わっていない人だけ。初めての人は電話で |
| [東大和市](/guide/higashiyamato/) | ◯ だれでも | https://sodai-sys.jp/higashiyamato/users/ | 独自 |  |  |
| [彦根市](/guide/hikone/) | ◯ だれでも | https://www.city.hikone.lg.jp/kakuka/seiso/center_osirase/25670.html | 独自 |  | 市のLINE公式アカウント |
| [姫路市](/guide/himeji/) | × 電話など | — | — |  | 申し込みの制度はありません。決まった日に粗大ごみステーションへ出します（旧姫路市域）。引越しで出るごみはステーションに出せません |
| [日野市](/guide/hino/) | △ 条件つき | https://logoform.jp/form/Z9UK/858763 | logoform.jp（フォーム） |  | 申請したあと受付から電話があり、収集日と金額を確かめます |
| [枚方市](/guide/hirakata/) | △ 条件つき | https://www.city.hirakata.osaka.jp/0000010721.html | 独自 |  | インターネット予約は、今までに電話で申し込んだことがある人だけ。初めての人・住所が変わった人は電話で |
| [平塚市](/guide/hiratsuka/) | × 電話など | — | — |  | 申し込みは電話。電話が難しい人は窓口・ファクス・市のフォームでも |
| [弘前市](/guide/hirosaki/) | × 電話など | — | — |  | 申し込み不要（月1回の収集日に出す） |
| [広島市](/guide/hiroshima/) | ◯ だれでも | https://ogatagomi.city.hiroshima.lg.jp/ | 独自 |  |  |
| [日立市](/guide/hitachi/) | × 電話など | — | — |  | 申し込みは電話のみ |
| [ひたちなか市](/guide/hitachinaka/) | △ 条件つき | https://apply.e-tumo.jp/city-hitachinaka-ibaraki-u/offer/offerList_detail?tempSeq=62159 | e-tumo.jp |  | 自分で運ぶのがむずかしい人向け |
| [防府市](/guide/hofu/) | × 電話など | — | — |  | 申し込みはクリーンセンターへの電話だけ。重さで料金が決まる。クリーンセンターへの持ち込みは無料 |
| [茨木市](/guide/ibaraki/) | × 電話など | — | — |  | 申し込みの制度はありません。月1回の収集日に1家庭3点まで。臨時ごみは電話で予約 |
| [市原市](/guide/ichihara/) | × 電話など | — | — |  | 申し込みは電話だけ |
| [市川市](/guide/ichikawa/) | ◯ だれでも | https://ichikawa-seiso.com/ichikawa/home/ | 独自 |  |  |
| [一宮市](/guide/ichinomiya/) | △ 条件つき | https://logoform.jp/form/Z3LR/325058 | logoform.jp（フォーム） |  | インターネットで申し込めるのは一部の品目だけ。一覧にない物は電話 |
| [一関市](/guide/ichinoseki/) | × 電話など | — | — |  | 市の粗大ごみ収集なし。地域ごとに決まった清掃センターへ持ち込むか許可業者へ |
| [飯塚市](/guide/iizuka/) | × 電話など | — | — |  | 申し込みは地区ごとの担当業者へ電話。飯塚地区の5つの業者は記事の表に |
| [池田市](/guide/ikeda/) | × 電話など | — | — |  | 申し込みが要るかは業務センターに確認 |
| [生駒市](/guide/ikoma/) | △ 条件つき | https://www.ogomi-ikoma.jp/eco/view/ikoma/top.html | /eco/view/ 形式 |  | インターネット受付は、初回に電話で登録した人だけ。初めての人・出す場所を変える人は電話で（大型ごみ受付センター） |
| [今治市](/guide/imabari/) | × 電話など | — | — |  | 申し込みは電話のみ（地区ごとの申込期間） |
| [稲城市](/guide/inagi/) | ◯ だれでも | https://www.sodai-inagi.jp/ | 独自 |  |  |
| [稲沢市](/guide/inazawa/) | ◯ だれでも | https://logoform.jp/form/GEKK/1205408 | logoform.jp（フォーム） |  |  |
| [印西市](/guide/inzai/) | × 電話など | — | — |  | 申し込みは電話のみ |
| [入間市](/guide/iruma/) | ◯ だれでも | https://lin.ee/CLMytWg | 独自 |  | 市の公式LINEから |
| [諫早市](/guide/isahaya/) | × 電話など | — | — |  | 申し込み不要（月1回の粗大ごみの日に出す） |
| [伊勢市](/guide/ise/) | ◯ だれでも | https://logoform.jp/form/EzfD/1183585 | logoform.jp（フォーム） |  | 有料収集は予約フォームか電話で、希望日の前日（平日）17時15分まで。立ち会いが要り、重さで料金が決まる |
| [伊勢原市](/guide/isehara/) | △ 条件つき | https://lin.ee/8BcnRAa | 独自 |  | 市公式LINEで申し込めるのは品目リストにある物だけ（1回5個まで）。リストにない物・品目の変更は清掃リサイクル課へ電話 |
| [伊勢崎市](/guide/isesaki/) | × 電話など | — | — |  | 申し込みの制度はありません。収集カレンダーの日に、名前を書いた紙を貼って集積所へ出します |
| [石巻市](/guide/ishinomaki/) | × 電話など | — | — |  | 申し込みは地区ごとの電話だけ（収集日の1週間前まで・1回3品） |
| [板橋区](/guide/itabashi/) | ◯ だれでも | https://ecolife.e-tumo.jp/itabashi_sodai-u/ | e-tumo.jp |  |  |
| [伊丹市](/guide/itami/) | ◯ だれでも | https://itami-sodai.jp | 独自 |  | ネットは先にキャッシュレスで払い、立ち会い不要。初めての人は先に受付センターに確かめるよう案内されています |
| [いわき市](/guide/iwaki/) | △ 条件つき | https://www.city.iwaki.lg.jp/www/contents/1722312210664/index.html | 独自 |  | 市公式LINEで1回3個まで。一覧にない品目と、枠がいっぱいのときは電話 |
| [岩国市](/guide/iwakuni/) | ◯ だれでも | https://shinsei.pref.yamaguchi.lg.jp/nM6HEQdS<br>https://shinsei.pref.yamaguchi.lg.jp/wDVEMGZ1<br>https://shinsei.pref.yamaguchi.lg.jp/Rp3aPRGL<br>https://shinsei.pref.yamaguchi.lg.jp/XC7ajMla<br>https://shinsei.pref.yamaguchi.lg.jp/H34tlK1P<br>https://shinsei.pref.yamaguchi.lg.jp/kVfVv2YU<br>https://shinsei.pref.yamaguchi.lg.jp/a4WzpnLw<br>https://shinsei.pref.yamaguchi.lg.jp/ge47eiid | 独自 |  | 山口県の電子申請（地域ごとのフォーム）か電話。収集日の7日前まで、1回10点まで |
| [磐田市](/guide/iwata/) | ◯ だれでも | https://www.city.iwata.shizuoka.jp/kurashi_tetsuzuki/gomi_recycle/gomi/1013066.html | 独自 |  | 市公式LINE（仮受付のあと本受付） |
| [和泉市](/guide/izumi/) | ◯ だれでも | — | — |  | 1回6点まで |
| [出雲市](/guide/izumo/) | × 電話など | — | — |  | 申し込みは電話のみ |
| [上越市](/guide/joetsu/) | × 電話など | — | — |  | 市の粗大ごみ収集なし（持ち込みか許可業者） |
| [門真市](/guide/kadoma/) | △ 条件つき | https://www.city.kadoma.osaka.jp/kurashi/gomi/9/5/22408.html | 独自 |  | インターネット受付は、2021年4月以降に電話で申し込んで収集してもらい、氏名・住所・電話番号が変わっていない人だけ。初めての人は電話で |
| [鹿児島市](/guide/kagoshima/) | ◯ だれでも | https://sodaigomi-city-kagoshima.jp/kagoshima/Web/login | 独自 |  | 初めての人・住所を変えた人は仮受付になり、市から確認の連絡が来ることがあります |
| [各務原市](/guide/kakamigahara/) | × 電話など | — | — |  | 申し込みは要らない。月1回の「分別して出すごみ」の日にステーションへ無料で出すか、北清掃センターへ持ち込む |
| [掛川市](/guide/kakegawa/) | × 電話など | — | — |  | 市の戸別収集なし（持ち込みか許可業者） |
| [加古川市](/guide/kakogawa/) | ◯ だれでも | https://s-kantan.com/sodai-kakogawa-u/ | 独自 | 要 |  |
| [鎌ケ谷市](/guide/kamagaya/) | × 電話など | — | — |  | 申し込みは電話のみ |
| [鎌倉市](/guide/kamakura/) | ◯ だれでも | https://sodai-sys.jp/kamakura/users/ | 独自 |  | 仮予約のあと、環境センターから本予約のメールが届きます |
| [亀岡市](/guide/kameoka/) | ◯ だれでも | https://logoform.jp/procedure/JbYC/270 | logoform.jp（フォーム） |  |  |
| [金沢市](/guide/kanazawa/) | ◯ だれでも | https://www4.city.kanazawa.lg.jp/soshikikarasagasu/gomigenryosuishinka/gyomuannai/1/3/gomidasi_benri/line_sodaigomi.html | 独自 |  | 金沢市LINE公式アカウントの「ごみ出しサポート」から。申し込み内容の変更は電話 |
| [可児市](/guide/kani/) | × 電話など | — | — |  | 申し込み不要。150×80×60cm以内・20kg程度までの物に520円の粗大ごみシールを貼り、月1回の日に不燃物集積場へ。超える物・引越しの多量ごみは市の許可業者に直接頼む（持ち込みはできない） |
| [鹿屋市](/guide/kanoya/) | × 電話など | — | — |  | 市の粗大ごみ収集はありません。肝属地区清掃センターへ自分で持ち込むか、市の許可業者に頼みます |
| [唐津市](/guide/karatsu/) | ◯ だれでも | https://logoform.jp/form/ktkc/930905 | logoform.jp（フォーム） |  | 予約が要るのは唐津・浜玉地区（オンラインフォームか電話）。ほかの地区は粗大ごみ収集日に指定のステーションへ |
| [刈谷市](/guide/kariya/) | ◯ だれでも | https://vein.bridgesany.com/kariya/index.html | 独自 |  | LINEアカウントが必要 |
| [橿原市](/guide/kashihara/) | × 電話など | — | — |  | 申し込みの案内なし（月1回の粗大ごみの日） |
| [柏市](/guide/kashiwa/) | △ 条件つき | https://kashiwa.sodai.jp/ | 独自 |  | インターネット予約は柏地域だけ。沼南地域はクリーンセンターしらさぎへ電話で |
| [春日市](/guide/kasuga/) | × 電話など | — | — |  | 申し込みは地区の担当業者へ電話 |
| [春日井市](/guide/kasugai/) | ◯ だれでも | https://ttzk.graffer.jp/city-kasugai/smart-apply/apply-procedure-alias/sadai | 独自 |  | 送ったあと市の担当者から電話があり、そこで収集日と料金が決まります（3営業日以内に折り返さないと取り下げになることがあります） |
| [春日部市](/guide/kasukabe/) | ◯ だれでも | — | — |  | 返事は次の開庁日以降。引越しなどの多量排出は電話だけ |
| [交野市](/guide/katano/) | △ 条件つき | https://sodai.city.katano.osaka.jp/eco/view/katano/top.html | /eco/view/ 形式 |  | インターネット受付は、2019年4月以降に電話で申し込んだことがある人だけ。初めての人・住所などが変わった人は電話で |
| [葛飾区](/guide/katsushika/) | ◯ だれでも | https://www2.sodai-web.jp/katsushika/index.html | sodai-web.jp |  |  |
| [河内長野市](/guide/kawachinagano/) | × 電話など | — | — |  | 粗大ごみは申し込み不要（地域ごとに月1回、粗大ごみシールを1点1枚貼ってステーションへ。無料分は月3枚、超えると1枚500円）。ネットのフォームは引越しなどの臨時ごみとスプリング入りマットレスの収集だけ |
| [川越市](/guide/kawagoe/) | × 電話など | — | — |  | 申し込みは電話 |
| [川口市](/guide/kawaguchi/) | ◯ だれでも | https://www.sodai-kawaguchi.jp/eco/view/kawaguchi/top.html | /eco/view/ 形式 |  |  |
| [川西市](/guide/kawanishi/) | ◯ だれでも | https://ecolife.e-tumo.jp/oogata-kawanishi-u/offer/offerList_initDisplay.action | e-tumo.jp |  |  |
| [川崎市](/guide/kawasaki/) | ◯ だれでも | https://www.sodai.city.kawasaki.jp/ | 独自 |  |  |
| [加須市](/guide/kazo/) | △ 条件つき | https://s-kantan.jp/city-kazo-saitama-u/profile/userLogin_initDisplay.action?nextURL=CqTLFdO4voYB3vHIqvg0wjQ9f2VYJzSnVtXuWY28Gc%2F7bfYpMzvSWHDfG11ku%2FMsY%2FAdqQjwTA9S%0D%0A3BiOotS2lNbFOp37SZMBEzwjgTIw8BxXJGvKbX6u5Q%3D%3DnKJlg8Jy0zo%3D%0D%0A | 独自 |  | ネット申込のあと確認の電話あり |
| [霧島市](/guide/kirishima/) | × 電話など | — | — |  | 申し込みの案内なし（地区の収集日に出す） |
| [桐生市](/guide/kiryu/) | × 電話など | — | — |  | 申し込みは電話のみ |
| [木更津市](/guide/kisarazu/) | × 電話など | — | — |  | 申し込みは電話のみ |
| [岸和田市](/guide/kishiwada/) | × 電話など | — | — |  | 申し込みは電話だけ |
| [北区](/guide/kita/) | ◯ だれでも | https://ecolife.e-tumo.jp/sodai-kita-tokyo-u/ | e-tumo.jp | 要 |  |
| [北九州市](/guide/kitakyushu/) | ◯ だれでも | https://www.sodai-kitakyushu.net/eco/view/kitakyushu/top.html | /eco/view/ 形式 |  |  |
| [北見市](/guide/kitami/) | × 電話など | — | — |  | 申し込みは電話だけ（北見自治区は粗大ごみ受付センター、端野・常呂・留辺蘂自治区は各総合支所） |
| [北名古屋市](/guide/kitanagoya/) | ◯ だれでも | https://logoform.jp/form/SkLd/512659 | logoform.jp（フォーム） |  |  |
| [清瀬市](/guide/kiyose/) | ◯ だれでも | https://sodai-sys.jp/kiyose/users/ | 独自 |  |  |
| [清須市](/guide/kiyosu/) | ◯ だれでも | https://kiyosu.sodai.jp/ | 独自 |  |  |
| [神戸市](/guide/kobe/) | ◯ だれでも | https://www.ogatagomi.city.kobe.lg.jp/eco/view/kobe/top.html | /eco/view/ 形式 |  |  |
| [高知市](/guide/kochi/) | × 電話など | — | — |  | 申し込みの制度は見当たりません。月1回のステーション収集に出します |
| [小平市](/guide/kodaira/) | ◯ だれでも | https://www.city.kodaira.tokyo.jp/kurashi/000/000313.html | 独自 |  |  |
| [甲府市](/guide/kofu/) | × 電話など | — | — |  | 申し込みの制度はありません。処理券を貼って燃えないごみの日に集積所へ出します |
| [古河市](/guide/koga/) | × 電話など | — | — |  | 有料の戸別収集は窓口で申し込む |
| [小金井市](/guide/koganei/) | △ 条件つき | https://logoform.jp/form/pCd3/1344660 | logoform.jp（フォーム） |  | オンラインフォームは試行中で、申し込みの多い約30品目だけ。ほかは電話か窓口 |
| [国分寺市](/guide/kokubunji/) | ◯ だれでも | https://www.city.kokubunji.tokyo.jp/kurashi/gomi/1012527/1016051.html | 独自 |  |  |
| [狛江市](/guide/komae/) | ◯ だれでも | https://logoform.jp/form/SuTL/924723 | logoform.jp（フォーム） |  |  |
| [小牧市](/guide/komaki/) | ◯ だれでも | https://vein.bridgesany.com/komaki/index.html#/top | 独自 |  |  |
| [小松市](/guide/komatsu/) | × 電話など | — | — |  | 申し込みはエコロジーパークへ電話（平日8:30〜17:00）。耳や言葉が不自由な人はファクスも |
| [鴻巣市](/guide/konosu/) | × 電話など | — | — |  | 申し込みは電話のみ |
| [郡山市](/guide/koriyama/) | △ 条件つき | https://lgpos.task-asp.net/cu/072036/ea/residents/procedures/apply/56d9cc8a-de9f-4db2-94b6-3399651ab386/start | task-asp.net（フォーム） |  | インターネットで申し込めるのは決められた品目だけ。ほかは電話 |
| [越谷市](/guide/koshigaya/) | ◯ だれでも | https://www.city.koshigaya.saitama.jp/net/shigenjunkansuishinka/tetsuzukiapp050.html | 独自 |  |  |
| [江東区](/guide/koto/) | ◯ だれでも | https://www2.sodai-web.jp/koto/index.html | sodai-web.jp | 要 |  |
| [久喜市](/guide/kuki/) | ◯ だれでも | https://www.crt-kuki.miyashiro.saitama.jp/people/trash/internet-reservation/ | 独自 |  |  |
| [熊谷市](/guide/kumagaya/) | ◯ だれでも | — | — |  | 運べない家具などの有料リクエスト収集の申し込み。小さい粗大ごみは申し込みなしで集積所へ |
| [熊本市](/guide/kumamoto/) | × 電話など | — | — |  | 申し込みは電話（ごみゼロコール）かファクス |
| [国立市](/guide/kunitachi/) | ◯ だれでも | https://logoform.jp/form/X6aB/837650 | logoform.jp（フォーム） |  |  |
| [倉敷市](/guide/kurashiki/) | △ 条件つき | https://kurashiki.eco-ryobi.net/eco/view/kurashiki/top.html | /eco/view/ 形式 |  | インターネットは前に戸別収集を使った人だけ。初めての人は電話 |
| [呉市](/guide/kure/) | × 電話など | — | — |  | 申し込みの制度はありません。シールを貼って月1回の粗大ごみの日に出します（一部の地区は予約） |
| [久留米市](/guide/kurume/) | △ 条件つき | https://kurume-sodaigomi.com/receipts/home/<br>https://page.line.me/905lgpyt?openQrModal=true | 独自 |  | Web・LINEで申し込めるのは受付品目だけ。ほかは電話。締め切りは収集日の前日から数えて1週間前の17時 |
| [草津市](/guide/kusatsu/) | ◯ だれでも | https://lin.ee/5gQPgRP | 独自 |  | ウェブの予約サイトはなく、市のLINEから。締め切りは収集日の7日前 |
| [釧路市](/guide/kushiro/) | △ 条件つき | https://www.city.kushiro.lg.jp/kurashi/gomi/1019376.html<br>https://www.city.kushiro.lg.jp/_res/projects/default_project/_page_/001/004/221/sodaidenshikanou1.pdf | 独自 |  | 釧路地域・申込可能リストの品物だけ。1回8点まで |
| [桑名市](/guide/kuwana/) | ◯ だれでも | https://sodai-sys.jp/kuwana/users/ | 独自 |  | ネット予約は品目一覧にある物だけ（収集日の10営業日前まで・カード払い・写真の添付が要る）。一覧にない物は電話で |
| [京田辺市](/guide/kyotanabe/) | × 電話など | — | — |  | 申し込みは電話のみ |
| [京都市](/guide/kyoto/) | ◯ だれでも | — | — |  | インターネット受付（年中無休）は、市の公式ページの案内から申し込みます |
| [町田市](/guide/machida/) | ◯ だれでも | https://www.m-ecokosha.or.jp/ | 独自 |  |  |
| [前橋市](/guide/maebashi/) | ◯ だれでも | https://ecolife.e-tumo.jp/kankyo-maebashi-u/ | e-tumo.jp |  | 1回3点まで |
| [丸亀市](/guide/marugame/) | × 電話など | — | — |  | 申し込みは粗大ごみ受付専用の電話だけ。クリントピア丸亀は2026年12月3日まで工事で家庭ごみの持ち込みを休止 |
| [松原市](/guide/matsubara/) | ◯ だれでも | https://www.city.matsubara.lg.jp/docs/page2804.html | 独自 |  |  |
| [松戸市](/guide/matsudo/) | ◯ だれでも | https://lgpos.task-asp.net/cu/122076/ea/residents/procedures/apply/13b97bdc-1bd6-483c-b05d-7bded6ed47d3/start | task-asp.net（フォーム） |  |  |
| [松江市](/guide/matsue/) | ◯ だれでも | https://f0e9e3ec.form.kintoneapp.com/public/sodaigomi-kaisyu-uketsuke | 独自 |  | 送ったあと粗大ごみ受付センターから電話で確認があります |
| [松本市](/guide/matsumoto/) | ◯ だれでも | https://logoform.jp/form/N7tm/697053 | logoform.jp（フォーム） |  | 軒先収集の対象は市が決めた11品目だけ |
| [松阪市](/guide/matsusaka/) | × 電話など | — | — |  | 市の申し込み収集なし（持ち込み） |
| [松山市](/guide/matsuyama/) | △ 条件つき | https://apply.e-tumo.jp/city-matsuyama-ehime-u/offer/offerList_detail?tempSeq=1889 | e-tumo.jp |  | えひめ電子申請システムへの利用者登録が必要。地区ごとの申込期間（年6回）だけ受け付け。電話では申し込めない |
| [目黒区](/guide/meguro/) | ◯ だれでも | https://www2.sodai-web.jp/meguro/index.html | sodai-web.jp |  |  |
| [港区](/guide/minato/) | ◯ だれでも | https://ecolife.e-tumo.jp/sodai-minato-tokyo-u/offer/offerList_initDisplay | e-tumo.jp |  |  |
| [箕面市](/guide/minoh/) | × 電話など | https://www.city.minoh.lg.jp/seibi/02_howto/09how_to_rinji.html | 独自 |  | 申し込みの制度はありません。月2回の大型ごみの日に1回1個まで。臨時収集は電話かフォームで1週間前まで |
| [三郷市](/guide/misato/) | × 電話など | — | — |  | 申し込みは電話だけ |
| [三島市](/guide/mishima/) | ◯ だれでも | https://logoform.jp/form/pqff/163029 | logoform.jp（フォーム） |  |  |
| [三鷹市](/guide/mitaka/) | ◯ だれでも | https://www2.sodai-web.jp/mitaka/index.html | sodai-web.jp |  |  |
| [水戸市](/guide/mito/) | ◯ だれでも | https://94fef734.form.kintoneapp.com/public/bulky-garbage | 独自 |  | 送信したあとコールセンターから連絡があり、そこで収集日が決まります |
| [都城市](/guide/miyakonojo/) | × 電話など | — | — |  | 申し込みは電話のみ（運ぶのがむずかしい人向け） |
| [宮崎市](/guide/miyazaki/) | △ 条件つき | https://logoform.jp/form/HxnK/10590 | logoform.jp（フォーム） |  | 受付フォームを送ったあと市から電話があり、そこで受付完了（数日かかることがあります） |
| [守口市](/guide/moriguchi/) | △ 条件つき | https://www.eg-resource.jp/moriguchi/web | eg-resource.jp |  | 先に一度コールセンターに電話で申し込み、出す場所を登録した人だけ |
| [盛岡市](/guide/morioka/) | × 電話など | — | — |  | 申し込みは電話だけ（1回3点まで） |
| [武蔵村山市](/guide/musashimurayama/) | ◯ だれでも | https://logoform.jp/form/tJJz/434159 | logoform.jp（フォーム） |  |  |
| [武蔵野市](/guide/musashino/) | ◯ だれでも | https://www2.sodai-web.jp/musashino/index.html | sodai-web.jp |  |  |
| [長浜市](/guide/nagahama/) | × 電話など | https://www.kohoku-kouiki.jp/shimin/sodai_tairyou.html | 独自 |  | 年2回の集積所収集は申し込み不要。戸別収集は電話 |
| [長野市](/guide/nagano/) | × 電話など | — | — |  | 申し込みの制度はありません。小さい物はシールを貼って集積所へ、大きい物は資源再生センターへ持ち込み |
| [長岡市](/guide/nagaoka/) | ◯ だれでも | https://ecolife.e-tumo.jp/sodai-nagaoka-u/ | e-tumo.jp |  | 1回5点まで |
| [流山市](/guide/nagareyama/) | ◯ だれでも | https://sodai-sys.jp/nagareyama/users/ | 独自 |  | 収集は、いちばん早くて申し込みの10日後 |
| [長崎市](/guide/nagasaki/) | △ 条件つき | https://sodai.city.nagasaki.lg.jp/eco/view/nagasaki/top.html | /eco/view/ 形式 |  | インターネットで申し込めるのは品目一覧にある物だけ。ほかは電話 |
| [名古屋市](/guide/nagoya/) | ◯ だれでも | https://www.nagoya-sodaigomi.jp/eco/view/nagoya/top.html | /eco/view/ 形式 |  |  |
| [那覇市](/guide/naha/) | ◯ だれでも | https://www.naha-sodaigomi.com/ | 独自 |  |  |
| [中野区](/guide/nakano/) | ◯ だれでも | https://www2.sodai-web.jp/nakano/index.html | sodai-web.jp |  |  |
| [奈良市](/guide/nara/) | ◯ だれでも | https://www.city.nara.lg.jp/site/gomi-syusyu/121812.html | 独自 |  | 2026年12月4日から初めての人もネットで申し込めます。初めての人などは収集日の10日前（土日・年末年始を除く）の15時まで |
| [習志野市](/guide/narashino/) | ◯ だれでも | https://s-kantan.jp/city-narashino-chiba-u/offer/offerList_detail.action?tempSeq=1335 | 独自 |  | 受付が済んだあとの変更・取り消しは電話 |
| [成田市](/guide/narita/) | × 電話など | — | — |  | 申し込みは電話のみ |
| [那須塩原市](/guide/nasushiobara/) | △ 条件つき | https://lgpos.task-asp.net/cu/092134/ea/residents/portal/home | task-asp.net（フォーム） |  | ネット申請（どこでも窓口）は、先に電話で収集日を仮予約してから。仮予約日の2営業日前までに申請、前日までにカード・PayPayで払う。窓口申請もできる |
| [練馬区](/guide/nerima/) | ◯ だれでも | https://www.sodai-nerima.jp/ | 独自 |  |  |
| [寝屋川市](/guide/neyagawa/) | × 電話など | — | — |  | 申し込みは電話だけ（臨時ごみ） |
| [新潟市](/guide/niigata/) | ◯ だれでも | https://www.sodai.city.niigata.jp/<br>https://www.city.niigata.lg.jp/kurashi/gomi/gomishigen/gomidasi/niigata/discard.html | 独自 | 要 |  |
| [新居浜市](/guide/niihama/) | △ 条件つき | https://www.city.niihama.lg.jp/soshiki/digital/densisinsei.html | 独自 |  | スマホ・パソコンの電子申請はマイナンバーカードが要る。ほかは大型ごみ受付の電話で（開庁日の9時〜14時）。引っ越し・空き家などのごみは戸別収集の対象外 |
| [新座市](/guide/niiza/) | ◯ だれでも | https://ecolife.e-tumo.jp/niizasodaiuketuke-u/offer/offerList_initDisplay.action | e-tumo.jp |  | 1回5点まで。回収が終わるまで次は申し込めません。収集まで1か月ほど |
| [西宮市](/guide/nishinomiya/) | ◯ だれでも | https://www.nishi.or.jp/kurashi/gomi/gominoshushu/seikatsugomi/moshikomi.html | 独自 |  | ウェブのフォームはなく、市の公式LINEで申し込みます（初回は仮受付） |
| [西尾市](/guide/nishio/) | × 電話など | — | — |  | 申し込みは電話か窓口 |
| [西東京市](/guide/nishitokyo/) | ◯ だれでも | https://logoform.jp/form/AAZE/199944 | logoform.jp（フォーム） |  |  |
| [日進市](/guide/nisshin/) | ◯ だれでも | https://vein.bridgesany.com/nissin/index.html | 独自 |  |  |
| [延岡市](/guide/nobeoka/) | × 電話など | — | — |  | 申し込みは要らない。粗大ごみシールを貼り、燃やさないごみの収集日にごみステーションへ。多量のときは臨時収集（電話で予約） |
| [野田市](/guide/noda/) | × 電話など | — | — |  | 申し込みは電話のみ |
| [沼津市](/guide/numazu/) | × 電話など | — | — |  | 申し込みの制度はありません。月1回の埋め立てごみの日に出すか、自分で持ち込みます |
| [帯広市](/guide/obihiro/) | ◯ だれでも | https://sodai-sys.jp/obihiro/users/ | 独自 |  |  |
| [小田原市](/guide/odawara/) | △ 条件つき | https://dshinsei.e-kanagawa.lg.jp/142069-u/offer/offerList_detail.action?tempSeq=34156 | 独自 |  | e-kanagawa の仮受付（先に利用者登録）。リサイクルセンターからの電話で予約が決まります |
| [大垣市](/guide/ogaki/) | ◯ だれでも | https://sodai-sys.jp/ogaki/users/ | 独自 |  |  |
| [大分市](/guide/oita/) | × 電話など | — | — |  | 申し込みは校区ごとの清掃事業所へ電話 |
| [岡山市](/guide/okayama/) | △ 条件つき | https://sodai.city.okayama.jp/ | 独自 |  | インターネット受付（戸別収集）は、前に電話で申し込んだことがある人が使えます。初めての人は電話で |
| [岡崎市](/guide/okazaki/) | ◯ だれでも | https://vein.bridgesany.com/okazaki/index.html | 独自 |  | 予約サイトの利用にLINEアカウントが必要 |
| [沖縄市](/guide/okinawashi/) | ◯ だれでも | https://logoform.jp/form/7EYC/812712 | logoform.jp（フォーム） |  |  |
| [青梅市](/guide/ome/) | ◯ だれでも | https://www.city.ome.tokyo.jp/soshiki/23/100846.html | 独自 |  | 青梅市LINE公式アカウントから。市が確かめてから予約が決まります |
| [大牟田市](/guide/omuta/) | × 電話など | — | — |  | 申し込みは電話かファクス |
| [大野城市](/guide/onojo/) | × 電話など | — | — |  | 申し込みは市コールセンターへ電話（年中無休 8:00〜21:00）か循環型社会推進課の窓口。毎月23日締め切りで翌月第1週に収集 |
| [尾道市](/guide/onomichi/) | × 電話など | — | — |  | 申し込みは電話だけ。引越しなどの多量の粗大ごみは個別収集では受け付けない |
| [大阪市](/guide/osaka/) | ◯ だれでも | https://ecolife.e-tumo.jp/kankyo-osaka-u/ | e-tumo.jp |  |  |
| [大崎市](/guide/osaki/) | × 電話など | — | — |  | 市が申し込みを受けて集める収集は地域ごとに違う。古川・三本木は古川三本木クリーンセンターに電話（処理券）、ほかの地域は総合支所に確認。処理施設へ持ち込むか許可業者へも |
| [奥州市](/guide/oshu/) | × 電話など | — | — |  | 市の計画では粗大ごみは地域ごとに年1回ほどの拠点回収。今年度の日程は市に確認。胆江地区衛生センターへ運ぶか許可業者へ |
| [大田区](/guide/ota/) | ◯ だれでも | https://www.ota-sodai.com | 独自 |  |  |
| [太田市](/guide/otagunma/) | × 電話など | — | — |  | 戸別収集は電話で予約。処理シールを貼ってごみステーションに出す方法は申し込み不要 |
| [小樽市](/guide/otaru/) | × 電話など | — | — |  | 市の粗大ごみ収集なし。市の収集運搬業許可業者に直接頼む（市の施設への持ち込みもできない） |
| [大津市](/guide/otsu/) | ◯ だれでも | https://www.eg-resource.jp/otsu/web | eg-resource.jp |  | 初めての人は仮受付のあと本受付。5点を超える立会収集・一覧にない品目は電話 |
| [小山市](/guide/oyama/) | ◯ だれでも | https://logoform.jp/form/9Doh/467450<br>https://logoform.jp/form/9Doh/266666 | logoform.jp（フォーム） |  |  |
| [佐賀市](/guide/saga/) | △ 条件つき | https://www.gomiyoyaku.city.saga.lg.jp/eco/view/saga/top.html | /eco/view/ 形式 |  | 一覧にない品目・前に買ったステッカーを使うとき・2件目の申し込みは電話 |
| [相模原市](/guide/sagamihara/) | ◯ だれでも | https://www.sagamiharasodai-web.jp/sagamihara/index.html | sodai-web.jp |  |  |
| [西条市](/guide/saijo/) | ◯ だれでも | https://www.sodai-saijo.jp/ | 独自 |  | 専用ホームページ（24時間）か専用電話。1回10点まで。収集日は申込者ごとに違い、時間指定はできない |
| [さいたま市](/guide/saitama/) | ◯ だれでも | https://www.sodai.city.saitama.jp/ | 独自 |  |  |
| [坂戸市](/guide/sakado/) | △ 条件つき | https://www.city.sakado.lg.jp/soshiki/65/56246.html | 独自 |  | アプリを入れて申し込む |
| [堺市](/guide/sakai/) | ◯ だれでも | https://www.eg-resource.jp/sakai/ | eg-resource.jp |  |  |
| [佐倉市](/guide/sakura/) | × 電話など | — | — |  | 申し込みは地区ごとの収集業者へ電話 |
| [三田市](/guide/sanda/) | × 電話など | — | — |  | 申し込みは電話のみ |
| [佐野市](/guide/sano/) | × 電話など | — | — |  | 申し込みは市民課・行政センター・クリーンセンターなどの窓口で（手数料は前払い）。引越しなどで一度に多量に出る物は戸別収集の対象外 |
| [札幌市](/guide/sapporo/) | ◯ だれでも | https://sapporo-oogatagomi.jp/receipts/home | 独自 | 要 |  |
| [佐世保市](/guide/sasebo/) | ◯ だれでも | https://sodai-sys.jp/sasebo/users/ | 独自 |  | 締め切りは収集日の10日前。追加・変更・取り消しは電話 |
| [狭山市](/guide/sayama/) | ◯ だれでも | https://logoform.jp/form/6LWm/403949 | logoform.jp（フォーム） |  | 利用者登録が必要。1回5点まで |
| [仙台市](/guide/sendai/) | ◯ だれでも | https://www.sendai-sodai.jp/eco/view/sendai/top.html | /eco/view/ 形式 |  |  |
| [世田谷区](/guide/setagaya/) | ◯ だれでも | https://www.sodai-setagaya.jp/ | /eco/view/ 形式 |  |  |
| [瀬戸市](/guide/seto/) | ◯ だれでも | https://www.setogomi.com/ | 独自 |  |  |
| [渋谷区](/guide/shibuya/) | ◯ だれでも | https://p1.govtech-express.com/webui/1496310592?survey=a0OIj000000M4WMMA0 | govtech-express.com（フォーム） |  |  |
| [四條畷市](/guide/shijonawate/) | △ 条件つき | https://www.sodai.city.shijonawate.lg.jp/ | 独自 |  | インターネット受付は、電話で申し込んだことがある人だけ。初めての人・住所や電話番号が変わった人は電話で |
| [志木市](/guide/shiki/) | ◯ だれでも | https://www.city.shiki.lg.jp/soshiki/16/1215.html | 独自 |  |  |
| [下関市](/guide/shimonoseki/) | ◯ だれでも | https://www.eco.city.shimonoseki.yamaguchi.jp/www2/pc/index.html | 独自 |  |  |
| [品川区](/guide/shinagawa/) | ◯ だれでも | https://shinagawa-sodai.com/items | 独自 |  |  |
| [新宿区](/guide/shinjuku/) | ◯ だれでも | https://www.shinjuku-sodai.com | 独自 | 要 |  |
| [静岡市](/guide/shizuoka/) | △ 条件つき | http://gomi.city.shizuoka.jp/gomi/ | 独自 |  | インターネット受付は2回目から。初めての人・住所が変わった人は電話で |
| [周南市](/guide/shunan/) | ◯ だれでも | https://sodai-sys.jp/shunan/users/ | 独自 |  |  |
| [草加市](/guide/soka/) | ◯ だれでも | https://www.sodai-soka.jp/ | 独自 |  |  |
| [杉並区](/guide/suginami/) | ◯ だれでも | https://ecolife.e-tumo.jp/kankyo-suginami-tokyo-u/ | e-tumo.jp |  |  |
| [吹田市](/guide/suita/) | × 電話など | — | — |  | 大型複雑ごみは申し込み不要（収集日に出す）。引越しごみは電話 |
| [墨田区](/guide/sumida/) | ◯ だれでも | https://www2.sodai-web.jp/sumida/index.html | sodai-web.jp |  |  |
| [鈴鹿市](/guide/suzuka/) | × 電話など | — | — |  | 申し込みは電話だけ |
| [立川市](/guide/tachikawa/) | ◯ だれでも | https://sodaigomi.city.tachikawa.lg.jp/Public | 独自 |  |  |
| [台東区](/guide/taito/) | ◯ だれでも | https://ecolife.e-tumo.jp/taitosodai-u/<br>https://www.city.taito.lg.jp/kurashi/gomi/wakekata/gomiinfo/sodaigomi/tyattotukaikata.html | e-tumo.jp |  |  |
| [多治見市](/guide/tajimi/) | × 電話など | — | — |  | 申し込みは要らない。粗大ごみシールを貼り、燃やすごみか破砕ごみの収集日にステーションへ（50kg以下・長さ1m以下）。大きい物は三の倉・大畑センターへ持ち込む |
| [高松市](/guide/takamatsu/) | △ 条件つき | https://logoform.jp/form/dV7M/107290 | logoform.jp（フォーム） |  | 1回3点まで。品目リストにない物と、市外へ引っ越す人は電話 |
| [高岡市](/guide/takaoka/) | × 電話など | — | — |  | ネット予約なし。戸別の収集（臨時収集）は環境政策課 0766-22-2144 へ電話（月〜金 8:30〜17:00）。または高岡市ストックヤードへ持ち込み |
| [宝塚市](/guide/takarazuka/) | △ 条件つき | https://www.sodai-takarazuka.jp/eco/view/takarazuka/top.html | /eco/view/ 形式 |  | 初めての人と、2014年4月から使っていない人は、先に電話で申し込みます。名前・住所が変わったときも電話 |
| [高崎市](/guide/takasaki/) | × 電話など | — | — |  | 申し込みは電話（市が案内する地域ごとの受付先） |
| [高槻市](/guide/takatsuki/) | × 電話など | — | — |  | 申し込みの制度はありません。月1回の収集日に出します。引越しの臨時ごみは電話 |
| [多摩市](/guide/tama/) | ◯ だれでも | https://logoform.jp/form/4N4o/tamasodai | logoform.jp（フォーム） |  | 申請から収集まで中3日ほど。1回3点まで（引越しする人は最後の週に6点まで） |
| [栃木市](/guide/tochigi/) | × 電話など | — | — |  | 申し込みは電話のみ |
| [戸田市](/guide/toda/) | ◯ だれでも | https://www.city.toda.saitama.jp/soshiki/154/joho-line-cashless.html | 独自 |  | ウェブの予約サイトはなく、市のLINEから（1回10点まで） |
| [東海市](/guide/tokai/) | △ 条件つき | https://logoform.jp/form/JAqd/580210 | logoform.jp（フォーム） |  | ネットの申込フォームは、引越しなどの多量ごみの有料収集（2トン車1台）だけ。家具などはシールを貼ってごみ集積場所に出す。たんす・ソファー・マットレスは前日までにリサイクルセンターへ電話 |
| [所沢市](/guide/tokorozawa/) | ◯ だれでも | https://apply.e-tumo.jp/city-tokorozawa-saitama-u/offer/offerList_detail?tempSeq=83938<br>https://apply.e-tumo.jp/city-tokorozawa-saitama-u/inquiry/inquiry_initDisplay | e-tumo.jp |  | 申し込んだあと照会ページで収集日と手数料を確かめて完了する二段階式（反映まで数日かかることがあります） |
| [徳島市](/guide/tokushima/) | ◯ だれでも | https://sodai.city.tokushima.lg.jp/eco/view/tokushima/top.html | /eco/view/ 形式 |  |  |
| [苫小牧市](/guide/tomakomai/) | × 電話など | — | — |  | 申し込みは電話のみ |
| [富田林市](/guide/tondabayashi/) | × 電話など | — | — |  | 粗大ごみは申し込み不要（地区ごとに月1回、粗大ごみシールを貼ってステーションへ）。ネットのフォームは引越しなどの臨時ごみ（有料・100kgまで2,540円）だけ |
| [取手市](/guide/toride/) | ◯ だれでも | https://www.city.toride.ibaraki.jp/kankyo/kurashi/gomi/kategomi/shurui/sodaigomi_line.html | 独自 |  | 取手市LINE（友だち登録が必要） |
| [豊島区](/guide/toshima/) | ◯ だれでも | https://ecolife.e-tumo.jp/toshima-sodai-u/ | e-tumo.jp |  |  |
| [鳥取市](/guide/tottori/) | ◯ だれでも | https://www.tottori-oogatagomi.com | 独自 |  |  |
| [富山市](/guide/toyama/) | × 電話など | — | — |  | 申し込みは電話だけ。品目ごとの申し込みはなく、多いときは予約制の戸別有料収集 |
| [豊橋市](/guide/toyohashi/) | △ 条件つき | https://gomi-yoyaku-toyohashi.jp/eco/view/toyohashi/top.html | /eco/view/ 形式 |  | インターネットは2回目から。初めての人は電話 |
| [豊川市](/guide/toyokawa/) | × 電話など | — | — |  | 申し込みは電話かファクス。粗大ごみ受付センターへ自分で運べば無料 |
| [豊中市](/guide/toyonaka/) | ◯ だれでも | https://www.eg-resource.jp/toyonaka | eg-resource.jp |  |  |
| [豊田市](/guide/toyota/) | ◯ だれでも | https://liff.line.me/1645278921-kWRPP32q/?accountId=toyotacity | LINE |  | ウェブのフォームはなく、豊田市LINE公式アカウントから（1回5個まで、6個以上は電話） |
| [津市](/guide/tsu/) | × 電話など | — | — |  | 申し込みの制度はありません。1m未満にして一時集積所に出すか、施設へ持ち込みます |
| [土浦市](/guide/tsuchiura/) | △ 条件つき | https://logoform.jp/form/gkP6/372733 | logoform.jp（フォーム） |  | 本人が申し込み、住所と出す場所が同じときだけ。1回5個まで |
| [つくば市](/guide/tsukuba/) | ◯ だれでも | https://eco.city.tsukuba.ibaraki.jp/eco/view/tsukuba/top.html | /eco/view/ 形式 |  | 送信した時点では仮の受付。確認メールで決まります。締め切りは収集日の5日前 |
| [鶴岡市](/guide/tsuruoka/) | × 電話など | — | — |  | 市の粗大ごみ収集なし。リサイクルプラザ「くるりん館」へ平日に持ち込み（予約不要）か許可業者へ。布団はごみ焼却施設へ |
| [宇部市](/guide/ube/) | △ 条件つき | https://www.city.ube.yamaguchi.jp/kurashi/gomi/dashikata/1001966/1001967/1026124.html | 独自 |  | LINEに載っていない品目は電話 |
| [上田市](/guide/ueda/) | × 電話など | — | — |  | 市の粗大ごみ収集なし。燃やせる粗大ごみは上田・丸子クリーンセンターへ平日に持ち込み。燃やせない粗大ごみは民間の処理業者へ |
| [宇治市](/guide/uji/) | × 電話など | — | — |  | 申し込みの制度はありません。大きい物は電話で臨時の有料収集 |
| [浦添市](/guide/urasoe/) | ◯ だれでも | https://logoform.jp/form/YmYw/1250932 | logoform.jp（フォーム） |  |  |
| [浦安市](/guide/urayasu/) | △ 条件つき | https://s-kantan.jp/city-urayasu-chiba-u/offer/offerList_detail.action?tempSeq=957 | 独自 |  | 先に電子申請の利用者登録が必要。収集日は選べません。料金表にない品目は電話 |
| [うるま市](/guide/uruma/) | ◯ だれでも | https://logoform.jp/form/3Qsu/1219273 | logoform.jp（フォーム） |  |  |
| [宇都宮市](/guide/utsunomiya/) | ◯ だれでも | https://lgpos.task-asp.net/cu/092011/ea/residents/portal/home | task-asp.net（フォーム） |  | 送った時点では仮の予約。受付センターからの完了メールで決まります |
| [和歌山市](/guide/wakayama/) | △ 条件つき | https://www.sodai-wakayama-city.jp/ | 独自 |  | インターネット受付は2回目から。初めての人・市内で引っ越した人は電話で |
| [和光市](/guide/wako/) | ◯ だれでも | https://apply.e-tumo.jp/city-wako-saitama-u/profile/userLogin_initDisplay | e-tumo.jp |  |  |
| [蕨市](/guide/warabi/) | ◯ だれでも | https://www.city.warabi.saitama.jp/kurashi/gomi/dashikata/1003925.html | 独自 |  |  |
| [八千代市](/guide/yachiyo/) | × 電話など | — | — |  | 申し込みは電話だけ |
| [焼津市](/guide/yaizu/) | × 電話など | — | — |  | 市が申し込みで集める収集はなし（持ち込み） |
| [山形市](/guide/yamagata/) | △ 条件つき | https://www.yamagata-sodai.com/ | 独自 | 要 | 1回3点まで。一覧にない品目は電話。メールアドレスの登録が必要 |
| [山口市](/guide/yamaguchi/) | ◯ だれでも | https://sodai-sys.jp/yamaguchi/users/ | 独自 |  | ネットはカードかPayPay払いのみ |
| [大和市](/guide/yamato/) | △ 条件つき | https://dshinsei.e-kanagawa.lg.jp/142131-u/offer/offerList_detail?tempSeq=101381<br>https://dshinsei.e-kanagawa.lg.jp/142131-u/offer/offerList_detail?tempSeq=133707 | 独自 |  | インターネット（神奈川県の電子申請）は、市の「電子申請対象品一覧」に載っている品目だけ。ほかは電話で |
| [八尾市](/guide/yao/) | △ 条件つき | https://yao.sodai-web.jp/yao/index.html | sodai-web.jp | 要 | メールアドレスが必要。大きい物・重い物・一覧にない品目は電話 |
| [八潮市](/guide/yashio/) | × 電話など | — | — |  |  |
| [八代市](/guide/yatsushiro/) | × 電話など | — | — |  | 市の粗大ごみ収集なし。エコエイトやつしろへ持ち込み（平日・土曜午前、予約不要）か許可業者へ |
| [四日市市](/guide/yokkaichi/) | × 電話など | — | — |  | 申し込みは電話だけ |
| [横浜市](/guide/yokohama/) | ◯ だれでも | https://www.sodai.city.yokohama.lg.jp/eco/view/yokohama/top.html | /eco/view/ 形式 |  |  |
| [横須賀市](/guide/yokosuka/) | ◯ だれでも | https://www.yokosuka-sodai.com/receipts/home | 独自 |  |  |
| [米子市](/guide/yonago/) | × 電話など | — | — |  | 申し込み制の粗大ごみ収集はなし。自転車など燃えない大きなごみは収集シールを貼ってカレンダーの日に出す。ソファーなど分けられない物は許可業者か持ち込み |
| [吉川市](/guide/yoshikawa/) | × 電話など | — | — |  |  |
| [座間市](/guide/zama/) | ◯ だれでも | https://page.line.me/810zmawg?openQrModal=true<br>https://www.city.zama.kanagawa.jp/shisei/koho/hashin/1005094.html | 独自 |  | 市のLINE公式アカウントから |

合計: ◯ だれでも 154、△ 条件つき 46、× 電話など 103

## 予約サイトの形ごと（ウェブ予約できる地域）

- 独自（101）：我孫子市・明石市・昭島市・秋田市・安城市・旭川市・別府市・茅ヶ崎市・筑紫野市・調布市・大東市・海老名市・富士見市・藤沢市・福井市・福岡市・船橋市・秦野市・浜松市・東村山市・東近江市・東大和市・彦根市・枚方市・広島市・市川市・稲城市・入間市・伊勢原市・伊丹市・いわき市・岩国市・磐田市・門真市・鹿児島市・加古川市・鎌倉市・金沢市・刈谷市・柏市・春日井市・川崎市・加須市・清瀬市・清須市・小平市・国分寺市・小牧市・越谷市・久喜市・久留米市・草津市・釧路市・桑名市・町田市・松原市・松江市・水戸市・流山市・那覇市・奈良市・習志野市・練馬区・新潟市・新居浜市・西宮市・日進市・帯広市・小田原市・大垣市・岡山市・岡崎市・青梅市・大田区・西条市・さいたま市・坂戸市・札幌市・佐世保市・瀬戸市・四條畷市・志木市・下関市・品川区・新宿区・静岡市・周南市・草加市・立川市・戸田市・取手市・鳥取市・宇部市・浦安市・和歌山市・蕨市・山形市・山口市・大和市・横須賀市・座間市
- logoform.jp（フォーム）（30）：会津若松市・綾瀬市・福島市・福生市・半田市・東久留米市・日野市・一宮市・稲沢市・伊勢市・亀岡市・唐津市・北名古屋市・小金井市・狛江市・国立市・松本市・三島市・宮崎市・武蔵村山市・西東京市・沖縄市・小山市・狭山市・高松市・多摩市・東海市・土浦市・浦添市・うるま市
- e-tumo.jp（22）：足立区・上尾市・朝霞市・文京区・千代田区・中央区・江戸川区・ひたちなか市・板橋区・川西市・北区・前橋市・松山市・港区・長岡市・新座市・大阪市・杉並区・台東区・所沢市・豊島区・和光市
- /eco/view/ 形式（20）：尼崎市・厚木市・八王子市・東大阪市・生駒市・交野市・川口市・北九州市・神戸市・倉敷市・長崎市・名古屋市・佐賀市・仙台市・世田谷区・宝塚市・徳島市・豊橋市・つくば市・横浜市
- sodai-web.jp（11）：荒川区・千葉市・葛飾区・江東区・目黒区・三鷹市・武蔵野市・中野区・相模原市・墨田区・八尾市
- task-asp.net（フォーム）（5）：足利市・郡山市・松戸市・那須塩原市・宇都宮市
- eg-resource.jp（5）：府中市・守口市・大津市・堺市・豊中市
- govtech-express.com（フォーム）（1）：渋谷区
