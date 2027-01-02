"""Builds old.html (the baby-bag era report, kept under the Old tab) from hand-written sections
plus the two earlier research reports. Run: python3 build.py"""
import sys as _sys
_sys.exit("Arşiv: bu betiğin sayfası old/ altında donduruldu. Yeni rapor: python3 marka_build.py")
import re, html, pathlib
R = pathlib.Path(__file__).resolve().parent
RES = R / "kaynak"
E = html.escape

def body_from(path, start_marker):
    s = (RES / path).read_text()
    s = s[s.index(start_marker):]
    s = s[:s.rindex("</div>\n</body>")]
    s = re.sub(r"<h2([^>]*)>\d+\. ", r"<h2\1>", s)          # drop old numbering
    s = s.replace("<h2", "<h3 class=\"sub\"").replace("</h2>", "</h3>") if False else s
    return s

cost = body_from("pazar-maliyet-raporu.html", "<h2>1. Özet</h2>")
# keep the cost report from its market map onwards (its summary is merged into ours)
cost = cost[cost.index("<h2>Pazar haritası"):]
cost = cost.replace("<li><b>Luna, Luna Lux, Nova, Vega:</b> ölçü bilinmiyor <span class=\"tag\">varsayım</span>. Bebek bakım sırt çantası için yaygın ölçü ~40 × 28 × 18 cm alındı.", "<li><b>Luna, Luna Lux, Nova, Vega:</b> hesapta ~40 × 28 × 18 cm varsayıldı; 2022 kataloğundaki gerçek ölçüler buna yakın (Luna 35 × 30 × 16, Nova 42 × 28 × 15, Vega 30 × 42 × 17 cm). Vega'nın setindeki alt açma pedi ve iki küçük çanta hesaba henüz eklenmedi.")
cost = cost.replace("<li>Luna ve Luna Lux'un gerçek ölçüleri. Sarfiyat ve desi buna göre değişir.</li>", "<li>Vega setinin (alt açma pedi, mini el çantası, kirli çantası) malzeme ve işçilik maliyeti.</li>")
sup = body_from("rakip-uretici-raporu.html", '<h2 id="ureticiler">')

SALES = (R / "sales2022.html").read_text()
BRAND = (R / "brand.html").read_text()
TOP = (R / "top.html").read_text()
PLAN = (R / "plan.html").read_text()
PREMIUM = (R / "premium.html").read_text()
PETS = (R / "pets.html").read_text()
CSS = (R / "style.css").read_text()

page = f"""<!DOCTYPE html>
<html lang="tr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<meta name="claude:search" content="Türkçe iç rapor: bir anne-bebek çantası markasının bütün çalışmaları tek sayfada; marka, ürünler, 2022 satış analizi, pazar ve rakipler, maliyet, üreticiler, teknik dosya ve iş planı. Sade keten tonlarında uzun bir rapor sayfası.">
<title>Spacehugo · Old (bebek çantası dönemi)</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@500;600&family=Jost:wght@400;500;600&display=swap">
<style>{CSS}
.oldnote{{background:var(--oat);font-size:14px;padding:10px 20px;text-align:center}}</style>
</head>
<body>
<nav class="toc" aria-label="Bölümler"><a href="./">← Spacehugo Pets</a><a href="#ozet">Özet</a><a href="#premium">Premium v2</a><a href="#neden-biz">Neden biz</a><a href="#pets">Pets (eski taslak)</a><a href="#marka">Marka</a><a href="#urunler">Ürünler</a><a href="#satis2022">2022 satışları</a><a href="#pazar">Pazar ve rakipler</a><a href="#maliyet">Maliyet</a><a href="#ureticiler">Üreticiler</a><a href="#teknik">Teknik dosya</a><a href="kalip/">Kalıplar</a><a href="uretici-gorusme.html">Üretici görüşmesi</a><a href="#plan">Plan</a><a href="#acik">Açık konular</a></nav>
<div class="oldnote">Old: bebek çantası dönemindeki bütün çalışmalar (27 Aralık 2026'ya kadar). Spacehugo artık yalnızca pets markası; güncel sayfalar <a href="./">Spacehugo Pets</a> sekmesinde.</div>
<div class="wrap">
{TOP}
{PREMIUM}
{PETS}
{BRAND}
{SALES}
<section id="pazar-maliyet">
<div id="pazar"></div>
{cost.replace('<h2>Üretim maliyeti tahmini</h2>', '<h2 id="maliyet">Üretim maliyeti tahmini</h2>')}
</section>
<section id="tedarik">
{sup}
</section>
{PLAN}
</div>
</body>
</html>
"""
(R / "old.html").write_text(page)
print("ok", len(page))
