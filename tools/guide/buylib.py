"""処理券（シール）を「どこで買えるか」を、地域記事の元データ（city/*.html）の文から取り出す（topics.py の /guide/shoriken/ 用）。
新しい事実は足さない。文の形が違って取り出せない市区だけ、記事に書いてある内容を BUY に書く。記事を直したら BUY も合わせる。"""
import html, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
PLACE = r"コンビニ|セブン|ファミリーマート|ローソン|ミニストップ|デイリーヤマザキ|スーパー|ドラッグ|ホームセンター|取扱(?:店|所)|販売(?:店|所)|市役所|区役所|支所|出張所|公民館|センター|郵便局|金融機関|窓口|売店"
CONV = r"コンビニ|セブン|ファミリーマート|ローソン|ミニストップ|ヤマザキ"
BUY = {
 "yokohama": "市内の指定金融機関、郵便局、コンビニ（セブン-イレブン、ファミリーマート、ローソン、ミニストップ、デイリーヤマザキなど）",
 "kawasaki": "コンビニ（セブン-イレブン、ファミリーマート、ローソン、ミニストップ、デイリーヤマザキなど）。郵便局での販売は2026年3月31日で終了",
 "saitama": "取扱店のステッカーがあるコンビニ（セブン-イレブン、ファミリーマート、ローソン、ミニストップ、デイリーヤマザキなど）や各区のくらし応援室など",
 "setagaya": "「有料粗大ごみ処理券取扱所」の表示があるスーパーやコンビニ",
 "sendai": "青いシールが目印のお店（セブン-イレブン、デイリーヤマザキ、ファミリーマート、ミニストップ、ローソンなど）",
 "hamamatsu": "コンビニなどの「連絡ごみ取扱所」や公共施設",
 "kobe": "コンビニなど",
 "fukuoka": "コンビニなど",
 "fujisawa": "市内のスーパー・コンビニ・各市民センター",
 "kanazawa": "郵便局、スーパー、コンビニ、市役所第二本庁舎など",
 "shimonoseki": "市内のスーパー・コンビニなど",
 "ichihara": "市の各支所か市役所クリーン推進課の窓口。福増クリーンセンターへ電話で申し込めば、コンビニ・金融機関・郵便局で払える",
 "wako": "シールの販売店か、全国のセブン-イレブンのマルチコピー機（納付券）",
 "yoshikawa": "",
 "yashio": "",
 "ayase": "",
 "shijonawate": "証紙の販売店（イオンモール四條畷、一部のコンビニ・スーパー・ドラッグストアなど）、市役所の生活環境課、田原支所",
 "iizuka": "ごみ袋を売っているスーパーやコンビニなどの販売店",
 "musashimurayama": "市の取扱店（武蔵村山市商工会のサイトに一覧）",
 "kiyosu": "西枇杷島・清洲・新川・春日の各地区にある市の取扱店（ウエルシア清洲店と酒ゃビック清須店を除く）",
 "fussa": "市の取扱店（先に申し込んで金額を聞く。カード・PayPayで払えば券はいらない）",
 "kiyose": "市内の取扱店か、市役所・地域市民センターなどの公共施設（800円の券は公共施設だけ）",
 "fujimino": "市役所環境課（本庁舎2階）、大井総合支所、出張所、環境学習館えこらぼ、一部のコンビニ・スーパー",
 "yokosuka": "市役所分館5階の廃棄物対策課、各行政センター、市内の郵便局、市内のセブン-イレブン（マルチコピー機）",
 "niiza": "「新座市粗大ごみシール取扱店」のステッカーがあるお店や出張所。市の外のセブン-イレブンでも買えるが、ほかのコンビニでは買えない",
 "nagoya": "スーパー・コンビニなどの指定販売店",
 "kawachinagano": "市役所1階の市民総合窓口や、市内のコンビニ・JA・郵便局など24か所の販売所（1世帯月3枚分は無料で配られる）",
 "ageo": "市の支所・出張所、上尾ふれあいの店（市役所本庁舎1階）、あげお お土産・観光センターなど。全国のセブン-イレブンのマルチコピー機でも買える（シールではないので強いテープで貼る）",
 "chigasaki": "証紙の販売店", "zama": "市内の証紙販売店", "ikoma": "指定ごみ袋と同じ店",
 "naha": "スーパーやコンビニ（スプリング入り製品は別の「適正処理困難物処理券」を市の販売店舗で買う）",
 "miyazaki": "市内の粗大ごみシール取扱店", "kagoshima": "市の処理手数料券取扱所",
 "hatsukaichi": "市に登録された取扱店（市内のスーパー・コンビニ・ドラッグストアなど）",
 "tajimi": "市役所環境課（市役所1階）、近くの地区事務所、コンビニ・スーパー・薬局・ホームセンターなどの取扱店",
 "niihama": "市内のスーパー・コンビニなどの「ごみ処理券取扱店」",
 "handa": "市内のファミリーマート各店、市役所の市民課・売店、リサイクルセンターの窓口など",
 "kameoka": "市の取扱店（桜塚クリーンセンターとエコトピア亀岡では売っていない）",
 "sasebo": "市の販売登録店舗", "chiba": "市の取扱店", "atsugi": "市内の取扱店", "fujimi": "市の取扱店", "koganei": "市の取扱店",
 "meguro": "区の処理券取扱所", "osaki": "地域の取扱店", "toyohashi": "市の取扱店", "tsuchiura": "市の取扱店", "gifu": "市の登録販売店",
 "akashi": "市の処理券の販売場所", "imabari": "今治市指定ごみ袋の販売店", "onojo": "市指定ごみ袋・粗大ごみシールの販売店", "hachioji": "市の販売店（原則現金）",
}
# 記事に「処理券（シール）は使わない・いらない」とはっきり書いてある市
NOKEN = ["fukushima", "koriyama", "matsuyama", "takatsuki", "matsumoto", "misato", "neyagawa", "ome", "soka", "habikino", "matsubara", "kawagoe", "sayama", "toyama", "itami",
         "ashikaga", "iruma", "mishima", "narita", "ube", "shunan", "takaoka", "tsuruoka", "ueda", "yatsushiro", "oita",
         "nasushiobara", "onomichi", "kakamigahara", "ise", "oshu", "higashihiroshima", "sano"]
# コンビニは「払う」所で、券は売っていない市（一覧に入れない）
PAYONLY = {"ichihara"}
# 記事に1つのチェーンしか書かれていない市・一部の店だけの市。一覧の市名の後ろに出す
CHAIN = {"ageo": "セブン-イレブンのコピー機", "wako": "セブン-イレブンのコピー機", "yokosuka": "セブン-イレブンのコピー機",
         "niiza": "セブン-イレブンか取扱店", "takasaki": "セブン-イレブン", "kasukabe": "セブン-イレブン", "ishinomaki": "セブン-イレブン",
         "warabi": "セブン-イレブンなど", "higashiomi": "一部のセブン-イレブン", "handa": "ファミリーマート",
         "fujimino": "一部の店", "kitanagoya": "一部の店", "tottori": "一部の店", "okinawashi": "一部の店"}

def buy(k):
    """買える所の文（なければ ""）"""
    if k in BUY: return BUY[k]
    if k in NOKEN: return ""
    t = open(os.path.join(HERE, "city", k + ".html"), encoding="utf-8").read()
    m = re.search(r"<h2>[^<]*料金.*?</h2>(.*?)(?=<h2>|$)", t, re.S)
    if not m: return ""
    sec = re.sub(r"<table.*?</table>", "", m.group(1), flags=re.S)
    sec = re.sub(r"（(?:<a [^>]*>[^<]*(?:（[^<]*）)?</a>・?)+）", "", sec)   # 一覧へのリンクだけの括弧は外す
    out = []
    for x in re.split(r"。|</li>|</p>", sec):
        x = html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", x))).strip()
        if re.search(r"買え|買い(?:ます|、)|売って", x) and re.search(PLACE, x) and "確認" not in x and "払い戻し" not in x and "シールのない物" not in x and x.count("（") == x.count("）"): out.append(x)
    return "。".join(out)

def conv(k):
    """コンビニで買える（一部の店を含む）と記事に書いてあるか"""
    return k not in PAYONLY and bool(re.search(CONV, buy(k)))
