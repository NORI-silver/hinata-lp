/* 計測（全ページ共通）：どの種類のリンク・ボタンが押されたかだけを GA4 に送る。
   入力した内容・品目・写真は送らない。送るのはリンク先のドメイン・リンクの種類・置き場所だけ。
   イベント
     outbound_click … 外のサイトへのリンク（link_domain・link_kind・link_place）
     lead_click     … 収益につながるリンク（紹介・広告・見積・買取の店）。GA4 でキーイベントにする
     tel_click      … 電話番号のリンク
     cta_click      … 記事から診断ツールへのボタン（cta=diag）や data-cta をつけたボタン
   リンクの種類は data-link="ihin" のように書けば、それが優先される。
   紹介料のあるリンクは rel="sponsored"（または data-link="ad"）をつければ lead_click になる。 */
(function () {
  if (window.hinataTrack) return;
  function send(n, p) { try { if (window.gtag) window.gtag("event", n, p || {}); } catch (e) {} }
  window.hinataTrack = send;

  var OFFICIAL = /(\.lg\.jp|\.go\.jp|metro\.tokyo\.jp)$|^(www\.)?(city|town|vill|pref)\./;
  var RESERVE = /(sodai|gomi|logoform\.jp|e-tumo\.jp|s-kantan\.|task-asp\.net|line\.me|lin\.ee|bridgesany\.com|eg-resource\.jp)/;
  var QUOTE = /(dustalk\.com)$/;
  var LEAD = { ad: 1, ihin: 1, quote: 1, kaitori: 1 };

  function kind(a, host) {
    var d = a.getAttribute("data-link");
    if (d) return d;
    if (/(^|\s)sponsored(\s|$)/.test(a.rel || "")) return "ad";
    if (a.closest(".shops")) return "kaitori";
    if (QUOTE.test(host)) return "quote";
    if (host === "www.aeha-kadenrecycle.com") return "kaden";
    if (RESERVE.test(host)) return "reserve";
    if (OFFICIAL.test(host)) return "official";
    if (/(^|\.)google\.[a-z.]+$/.test(host)) return /\/maps/.test(a.pathname) ? "map" : "search";
    return "other";
  }
  function place(a) {
    var p = a.closest("[data-place]");
    if (p) return p.getAttribute("data-place");
    if (a.closest("#out")) return "diag";
    if (a.closest("header,.top,nav")) return "header";
    if (a.closest("footer")) return "footer";
    var s = a.closest("section[id],div[id],aside[id]");
    return s ? s.id.slice(0, 40) : "body";
  }
  function pageType() {
    var p = location.pathname;
    if (p === "/" || p === "/index.html") return "top";
    if (/^\/guide\/[^/]+\/$/.test(p)) return "guide";
    return p.split("/")[1] || "other";
  }

  document.addEventListener("click", function (e) {
    var a = e.target && e.target.closest ? e.target.closest("a[href]") : null;
    if (!a) return;
    var href = a.getAttribute("href") || "";
    if (/^tel:/i.test(href)) { send("tel_click", { link_place: place(a), page_type: pageType() }); return; }
    var cta = a.getAttribute("data-cta");
    if (/^https?:/i.test(a.href) && a.hostname && a.hostname !== location.hostname) {
      var host = a.hostname.toLowerCase(), k = kind(a, host), pl = place(a);
      send("outbound_click", { link_domain: host, link_kind: k, link_place: pl, page_type: pageType() });
      if (LEAD[k]) send("lead_click", { link_domain: host, link_kind: k, link_place: pl, page_type: pageType() });
      return;
    }
    if (cta) { send("cta_click", { cta: cta, link_place: place(a), page_type: pageType() }); return; }
    // 記事から診断ツール（トップ）へのボタン。ロゴのリンクは数えない
    if (pageType() !== "top" && a.pathname === "/" && !a.closest(".brand") && !a.classList.contains("brand")) {
      send("cta_click", { cta: "diag", link_place: place(a), page_type: pageType() });
    }
  }, true);
})();
