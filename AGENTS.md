# AGENTS.md — 粗大ごみ手配ナビ（hinata.shiokonbu.com）

> どのAI（Claude・ChatGPT・Codex・Gemini・Muse）も、作業の前に `docs/ai/README.md` を読み、終わりに `docs/ai/handoff.md` へ1行残します。`GEMINI.md` もこのファイルを読み込みます。

このリポジトリで作業するすべてのAI（Claude・Codex・ほかのモデル）と人のための共通ルールです。`CLAUDE.md` はこのファイルを読み込むだけです。

オーナーは Nori さん（個人）。やりとりは日本語で、やさしく短く。編集・反映はAIが行います。

## サービスの説明

- 引越し日・お住まい・出したい物から、粗大ごみを品目ごとに「市区の回収／キャンセル待ち／買取／持込／家電リサイクル／新居で出す」のどれで出せるか診断する **無料** のツール（1枚の `index.html`、ブラウザ内だけで動く。入力や写真はどこにも送らない）。
- 対象：**全国の市区町村**（2026-11-01 Nori「全国版にして、横浜とか川崎とかじゃなくて」）。トップ・見出し・診断の初期表示で特定の市を前に出さない。診断の「お住まい」は全国の市区町村（`data/munis.js`）から入力で選ぶ。くわしさは3段階：7市区（横浜・川崎・世田谷・杉並・さいたま・千葉・佐倉）は `CITIES`/`INFO` の窓口つき、地域記事のある市区は記事のデータ（`data/areas.js`）、それ以外は出し方の選び方＋公式サイトと検索のリンクまで。
- 記事のない市区町村では、収集までの日数・料金を推定しない（「間に合う／間に合わない」を出さず、公式サイトで確かめてもらう）。同じ名前の市町村（府中市など）は勝手に決めず、県を選んでもらう。「全国に対応」とだけ書かず、記事のない地域は調べ方までと分かる書き方にする。
- 課金は未実装。方針案（2026-10-30・検討中）：診断は無料、空き枠の見張り（市の予約ページの空きを通知）を選んだ人だけ ¥500。決まるまで、決済・申し込みはできないままにし、「通知します」と言い切る文言は出さない。診断の「次にやること」（予約が間に合わないとき）には「空き枠の見張りを頼む（¥500・準備中）」ボタンを置き、押されたら準備中と伝えて回数だけ数える（GA4 イベント watch_interest、2026-11-01 Nori「課金ポイントのボタンいるんじゃない？」）。

## 文言・表示のルール（必ず守る）

- **料金・日数は目安**。目立つ形で「目安」と書き、自治体の公式ページへのリンクを添える。
- 自治体の数字は **公式サイトで確かめたものだけ** 書き、確認日をページに残す（今は 2026-10-30）。確かめていないものは「市の公式サイトで確認」とする。
- 提携していない個人店の名前・電話番号は載せない（チェーン名の例示はOK）。
- 診断の「費用をくらべる」の相場（軽トラック1台分＝ミツモア成約データ、家電リサイクル料金＝名古屋市のページ）は出どころのリンクを必ず添える。引越し代の増額は信頼できる相場がないので金額を出さない。
- 実績件数など根拠のない数字は書かない。実態と違うことは書かない。
- 家電4品目（冷蔵庫・冷凍庫／洗濯機・衣類乾燥機／テレビ／エアコン）は市区では回収しない、を崩さない。
- 遺品整理・生前整理の見積は **紹介料（アフィリエイト）を受け取る**（2026-11-30 Nori 決定）。置くのは /guide/ihin/ と地域記事の「遺品整理のとき」欄だけ。リンクには「PR」「広告」と見える形で書き（景品表示法のステマ規制）、/about/ の「紹介料を受け取っていません」を実態に合わせて書き換える。紹介先は、家のごみの運搬を一般廃棄物の許可業者が行うと確かめられるところに限る。実際のリンクが入るまでは /about/ を書き換えない（実態と違うことは書かない）。ASP の登録・案件の申し込みは Nori さんがする。
- 買取チェーンの口コミ（星・件数・本文）は `reviews.js` が `backend/reviews.gs`（Google Apps Script）経由で毎回取り寄せて、サイトの中で見せる（2026-10-30 Nori「サイトの外には飛ばさない」）。点数や本文を書き写したり保存したりしない（地図サービスの規約）。出どころは「Google Maps」と訳さずに出し、書いた人と元の口コミへのリンクも出す。キー（PLACES_API_KEY）は Apps Script のプロパティにだけ置く。記事に載せるときは `<div class="shops" data-city="yokohama"></div>` と `/reviews.js` の読み込みだけでよい。

## SEO

- 狙うキーワードと検索数は `docs/keywords.md`（キーワードプランナー 2026-10-31取得）。流入の本命は「市区名＋粗大ごみ（＋持ち込み・料金）」、次に品目別「〇〇 捨て方／処分」。トップと /guide/late/ は「引越し 不用品 処分」「引越し 家具 処分」「粗大ごみ 出し方」が主、「引越し 間に合わない」（月170）は副。タイトル28〜35字目安、description 80〜120字。
- 構造化データ：WebApplication と FAQPage（`index.html` の `ld+json`。FAQ本文と同じ内容にそろえる）。
- ページを足したら `sitemap.xml` に追加し lastmod を更新する。
- アクセス解析（GA4）は全ページの `<head>` で2つに送る（2026-11-03 Nori）：`G-ZYX17VBTWB`＝shiokonbu.com 総合（プロパティ 292677591、全サブドメイン共通。消さない）と `G-QMEKFM72CG`＝hinata 単体（SHIOKONBU アカウントの hinata.shiokonbu.com プロパティ、2026-11-03 作成。以前の G-WH8048D4E6 は持ち主不明のため置き換え）。新しいページも `index.html` と同じ2行の `gtag("config", …)` にする。
- クリックの計測は全ページ共通の `/track.js`（2026-12-01 Nori「計測入れて」）。`gtag("config", …)` の行のすぐ下で `<script src="/track.js" defer></script>` を読み込む。イベント：`outbound_click`（外部リンク・link_kind で種類）・`lead_click`（紹介・広告・見積・買取の店＝収益につながるリンク。キーイベント）・`tel_click`・`cta_click`（記事→診断）。診断は `use_tool`（使い始め）・`diag_done`（結果が出た。キーイベント）。紹介料のあるリンクには `rel="sponsored"` か `data-link="ad"`、遺品整理の見積は `data-link="ihin"` をつける（つければ lead_click になる）。送るのはリンク先のドメインと種類だけで、入力内容・品目は送らない。
- 広告は Google AdSense の自動広告（2026-12-23 Nori「広告出したい」）。全ページの `<head>` で `/track.js` の行のすぐ下に `adsbygoogle.js?client=ca-pub-7369460244267216` を読み込む（shiokonbu.com と同じアカウント）。新しいページも同じ行を入れる。ルートの `ads.txt` は消さない。/about/ の「広告の配信」に Cookie の説明がある。
- 変更したら `python3 tools/seo_check.py .` を実行し、NG を0にしてから PR を出す（PR ごとに GitHub Actions でも自動で走る）。
- SEOの改善は **批判役を立てて** 進める（2026-10-31 Nori）。案を別のエージェントに批判させ、残った案だけ実装し、実装後の差分ももう一度批判させてから PR。手順は `docs/seo-playbook.md`。
- 定期のSEO作業（週2回、Claude）の手順は `docs/seo-playbook.md`、記録は `docs/seo-log.md`。

## ファイル構成

| 場所 | 中身 |
|---|---|
| `index.html` | 診断ツール＋読み物＋FAQ（市区のデータは `CITIES` にまとまっている） |
| `404.html` `robots.txt` `sitemap.xml` | 手書き |
| `favicon.svg` `apple-touch-icon.png` `og.png` | アイコン・OGP画像 |
| `docs/ai-backup.md` `.github/workflows/ai-backup.yml` | Issue にラベル「ai」で動く予備のAI |
| `data/munis.js` `tools/guide/munis.py` | 全国の市区町村の一覧（国土地理院の市区町村コード＋Wikidata の公式サイトのうち自治体のドメインで開けたもの＋地域記事のキー）。診断の入力候補。地域記事を足したら areas.py のあとに実行（記事のキーが付く）。キーだけ付け直すなら `python3 tools/guide/munis.py . --keys-only`（ネットに出ない） |
| `data/areas.js` `tools/guide/areas.py` | 診断で使う地域データ（品目ごとの料金・新居の自治体の情報）。地域記事の元データから自動生成。記事を直したら `python3 tools/guide/areas.py .` を実行し直す |
| `tools/guide/booking.json` `docs/web-booking.md` | 地域ごとのウェブ予約の状態（だれでも／条件つき／停止中／電話など）。予約サイトのリンクと電話は記事の「申し込み方法」から areas.py が取り出し、診断の受付欄に出す。一覧は areas.py が docs/web-booking.md に書き出す |
| `tools/guide/buylib.py` | 処理券をどこで買えるか（コンビニで買える市区・券を使わない市）を地域記事から取り出す。topics.py が使う。文の形が違う市区だけ手書き |
| `tools/guide/topics.py` | 持ち込み・処理券・大きさの基準（/guide/size/）・品目別（布団・ソファ・自転車・マットレス・ベッド）のまとめページを地域記事の元データから作る。地域記事を直したら areas.py のあとに実行 |
| `reviews.js` `backend/reviews.gs` `tools/guide/reviews_areas.py` | 買取チェーンの近くの店と Google マップの口コミ。対象の市区（AREAS）は地域記事の市区から reviews_areas.py で作る。地域を足したら実行する。市区を足しただけなら Apps Script への貼り直しは要らない（area_ がサイトの reviews.js を読む。2026-12-25 の版を貼ったあとから）。reviews.gs の動きを変えたときだけ「hinata 口コミ」に貼り直して同じデプロイの新しいバージョンを出す（月300回の上限に達するとその月は地図へのリンクだけ） |
| `backend/reviews.gs` の `slot_` | 千葉市だけ、診断で区を選ぶとその時点の最短収集日を千葉市の予約サイト（sodai-web.jp の公開ページ）から取って出す（2026-10-31 Nori「千葉市で入れる」）。区ごとに30分キャッシュ・1日300回まで。ほかの市（e-tumo は規約で禁止、横浜などは申込途中でしか見えない）には広げない。reviews.gs を直したら Apps Script に貼り直して新しいバージョンを出す |
| `tools/form_check.js` `docs/form-review.md` `.claude/agents/form-reviewer.md` | 診断フォームの点検（判定・使いやすさ・競合比較）。フォームや判定を直したら `node tools/form_check.js .` で NG 0 にする |
| `tools/seo_check.py` `.github/workflows/seo-check.yml` | SEOの自動チェック（PRごと＋週1回は外部リンクも） |
| `tools/article_review/` `.claude/agents/article-*.md` `.github/workflows/article-review.yml` | 記事チェックエージェント（7つの観点：正確さ・リンク・SEO・ありきたり・困ったときの情報・画像・最新か）。手順は `tools/article_review/AGENT.md`、サイト別の設定は `sites/*.json`（shiokonbu.com・pet.shiokonbu.com でも使える）。結果は `docs/article-review/`。記事をまとめて直すときはこれを使う |
| `docs/seo-playbook.md` `docs/seo-log.md` | 定期のSEO作業の手順と記録 |
| `tools/indexnow.py` `.github/workflows/indexnow.yml` `<鍵>.txt` | main に入った変更ページを IndexNow（Bing など）に知らせる。ルートの32桁の .txt は IndexNow の鍵（公開してよい値）なので消さない。全ページを送り直すときは Actions の IndexNow を手動実行し「all」をオン |
| `tools/area_agents/` `.claude/agents/area-*.md` `docs/area-agents/` | エリア担当Agent（7担当）。地域記事を検索の見込み（キーワードプランナー＋GSC）が大きい順に担当ごとに育てる。手順は `tools/area_agents/AGENT.md`、割り振りは `docs/area-agents/assignments.md`、だれがいつ見たかは `docs/area-agents/ledger.json`。地域記事を照合・手直ししたら ledger の `fact`/`seo` を書く。新しい地域記事を足したら `python3 tools/area_agents/allocate.py .` |

`CNAME`・`.nojekyll` は GitHub Pages 用なので消さない。

## 変更のしかた

1. 変更はブランチを作って **PR** で出す。`main` にマージすると GitHub Pages ですぐ本番に出る。**SEO check が緑なら、AI が Nori さんの確認を待たずにマージしてよい**（Nori さん 2026-10-30「マージは私の許可なく常時進めて」）。マージしたら何を出したかを短く報告する。
2. リポジトリは **公開**。トークン・APIキー・個人のメールアドレスを入れない。
3. 外部への送信・決済の追加など元に戻せないことは Nori さんの「やって」を待つ。

## オーナーの名前を出さない(2027-01-02)

- オーナーの名前や GitHub のユーザー名を、サイトに出るもの(HTML・JS・CSS・JSON・画像・コード内のコメント)に書かない・写さない。だれが決めたかを残すときは「運営者」と書く。リポジトリ(GitHub)へのリンクもサイトに貼らない。
