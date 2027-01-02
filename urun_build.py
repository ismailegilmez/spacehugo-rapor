"""Builds satis-tahmini.html, yeni-canta.html, carrier-sade.html and urun-{yemek,ilac,bebek}.html.
Numbers are read from the research notes in ../research_notes and ../reports; photos from ../photos/v3/<bag>/out.
Run again when new photos arrive: python3 urun_build.py"""
import html, json, re
from pathlib import Path
from PIL import Image

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
NOTES = ROOT / "research_notes"
SALES = NOTES / "Beş çanta satış tahmini"
YI = (SALES / "yemek_ilac.md").read_text()
BK = (SALES / "bebek_kopek.md").read_text()
MK = (ROOT / "reports/Seyahat makyaj çantası pazarı.md").read_text()
AD = (NOTES / "Makyaj yerine yeni çanta/adaylar.md").read_text()
SD = (NOTES / "carrier-sadelestirme/sadelestirme.md").read_text()
PLAN = json.loads((ROOT / "photos/v3/plan.json").read_text())


# ---------- markdown helpers ----------
def inline(s):
    """Markdown inline -> HTML. Web links stay links; local file links become plain text."""
    s = re.sub(r"\[\[\d+\]\]\([^)]*\)", "", s)
    out, pos = [], 0
    for m in re.finditer(r"\[([^\]]+)\]\(((?:[^()\s]|\([^()]*\))+)\)", s):
        out.append(html.escape(s[pos:m.start()], quote=False))
        text, url = html.escape(m[1], quote=False), m[2]
        out.append(f'<a href="{html.escape(url)}" target="_blank" rel="noopener">{text}</a>' if url.startswith("http") else text)
        pos = m.end()
    out.append(html.escape(s[pos:], quote=False))
    s = "".join(out)
    return re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s).replace("\\*", "*")


def tables(md):
    """All pipe tables, in order, as (header, rows)."""
    found, block = [], []
    for line in md.splitlines() + [""]:
        if line.startswith("|"):
            block.append([c.strip() for c in line.strip().strip("|").split("|")])
        elif block:
            found.append((block[0], block[2:]))
            block = []
    return found


def section(md, start, stop=None):
    a = md.index(start) + len(start)
    return md[a:md.index(stop, a) if stop else len(md)]


def bullets(md):
    return [l[2:].strip() for l in md.splitlines() if l.startswith("- ")]


def ul(items):
    return "<ul>" + "".join(f"<li>{inline(i)}</li>" for i in items) + "</ul>"


NUMERIC = re.compile(r"^[~≈<>≥≤−+]?\$?[\d.,]+( ?(TL|%))?$")


def table(head, rows, us=None):
    def cell(c):
        cls = ' class="n"' if NUMERIC.match(c.replace("**", "")) else ""
        return f"<td{cls}>{inline(c)}</td>"
    body = "".join(f'<tr{" class=us" if us and us(r) else ""}>' + "".join(map(cell, r)) + "</tr>" for r in rows)
    thead = f'<thead><tr>{"".join(f"<th>{inline(h)}</th>" for h in head)}</tr></thead>' if head else ""
    return f'<div class="tbl"><table>{thead}<tbody>{body}</tbody></table></div>'


def kv(rows):
    return table(None, rows)


def pick(t, cols):
    head, rows = t
    return [head[i] for i in cols], [[r[i] for i in cols] for r in rows]


def thousands(n):
    return f"{n:,}".replace(",", ".")


# ---------- page skeleton (same as konum.html) ----------
NAV = [("./", "Spacehugo Pets"), ("konum.html", "Konumlandırma ve taşıma çantası"), ("koleksiyon.html", "5 çanta"),
       ("urun-yemek.html", "Yemek"), ("urun-ilac.html", "İlaç"), ("urun-bebek.html", "Bebek"),
       ("satis-tahmini.html", "Satış tahmini"), ("yeni-canta.html", "5. çanta adayları"), ("carrier-sade.html", "Carrier sade"),
       ("kalip-tasima.html", "Basit kalıp"), ("tedarikciler.html", "Tedarikçiler"), ("paketleme.html", "Paketleme"),
       ("pazar.html", "Pazar araştırması"), ("hesap.html", "Satış hesaplayıcı")]
STYLE = """.wrap{max-width:1100px}
td.n{text-align:right;font-variant-numeric:tabular-nums;white-space:nowrap}
tr.us td{background:var(--oat);font-weight:600}
.gal figure{margin:0}
.gal img{width:100%;height:auto;display:block;background:#fff;border:1px solid var(--stone)}
figcaption{font-size:13px;color:var(--muted);margin-top:6px}
.gal{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:12px;margin-top:18px}
.toc a[aria-current]{color:var(--ink);font-weight:500}.toc .site{margin-left:auto;color:var(--ink)}"""


def page(file, title, body):
    links = "".join(f'<a href="{h}"{" aria-current=" + chr(34) + "page" + chr(34) if h == file else ""}>{t}</a>' for h, t in NAV)
    (HERE / file).write_text(f"""<!DOCTYPE html>
<html lang="tr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>Spacehugo · {title}</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@500;600&family=Jost:wght@400;500;600&display=swap">
<link rel="stylesheet" href="style.css">
<style>
{STYLE}
</style>
</head>
<body>
<nav class="toc" aria-label="Bölümler">{links}<a class="site" href="https://ismailegilmez.github.io/spacehugo/" target="_blank" rel="noopener">Website ↗</a><a href="old.html">Old</a></nav>

<div class="wrap">
{body}
</div>
</body>
</html>
""")


# ---------- shared data ----------
yi_t, bk_t, mk_t, ad_t = tables(YI), tables(BK), tables(MK), tables(AD)


def find(ts, *heads, nth=0):
    return [t for t in ts if all(any(h in c for c in t[0]) for h in heads)][nth]


# Recommended entry prices (our choice from the scenario tables) and mid-scenario year.
REC = {  # name: (price, units per year mid, revenue text, why)
    "Termal yemek çantası": (1490, 420, "~0,63 milyon TL", "1.490 TL: deri görünümlü 635–807 TL ilanların üstünde, Peppythings'in (2.000–2.500 TL) altında."),
    "Ev ilaç çantası": (1490, 175, "~0,26 milyon TL", "1.490 TL: talep kanıtlanmadı; yemek çantasıyla aynı fiyat, küçük test partisi."),
    "Anne bebek çantası": (4500, 310, "~1,41 milyon TL", "4.500 TL: orta senaryoda ciro 3.500 TL ile neredeyse aynı, stok 100 adet daha az."),
    "The Hugo Carrier": (5990, 140, "~0,84 milyon TL", "5.990 TL (1 Ocak 2027 kararı: 5-6 bin TL, sade sürüm). Adet, 5.500 TL (150) ve 6.500 TL (130) satırlarının ortası, tahmin."),
    "Seyahat makyaj çantası": (499, 630, "~0,31 milyon TL", "499 TL (varsayım): orta-üst bant; ilk yorumlar için 399 TL kampanya."),
}

# ---------- 1. sales forecast ----------
MK_URLS = {"Deftion büyük": 10, "Deftion çift bölmeli": 11, "Helen's Home bölmeli": 12, "KIKO Mini Pochette": 13,
           "Queviliy sökülebilir (1)": 14, "NS çift katlı (449)": 15, "Shylyn pembe": 9}
mk_src = {int(m[1]): m[2] for m in re.finditer(r"^(\d+)\. .*?<(http[^>]+)>", MK, re.M)}


def scenario_rows(t):
    """Lunch/medicine: 'price | band | share | TY | site | **bad / mid / good** per month | per year'."""
    return [[r[0] + " TL", r[5].replace("**", ""), r[6]] for r in t[1]]


def scen_table(price, rows):
    head = ["Giriş fiyatı", "Ayda net adet: kötü / orta / iyi (tahmin)", "Yılda net adet: kötü / orta / iyi (tahmin)"]
    return table(head, rows, us=lambda r: r[0].startswith(thousands(price)))


def rec_box(name):
    return f'<div class="box"><b>Öneri (tahmin):</b> {REC[name][3]}</div>'


def sales_page():
    b = ['<h1>Satış tahmini</h1>',
         '<p class="lead">Beş çanta, 2027. Bütün adetler <b>tahmin</b>. Güven düşük.</p>',
         '<h2 id="ozet">Özet: önerilen fiyatta orta senaryo</h2>']
    rows = [[n, f"{thousands(p)} TL", thousands(u), rev] for n, (p, u, rev, _) in REC.items()]
    rows.append(["<TOTAL>", "", thousands(sum(v[1] for v in REC.values())), "~3,8 milyon TL"])
    t = table(["Çanta", "Önerilen fiyat", "Yılda net adet (tahmin)", "Yıllık ciro (tahmin)"], rows)
    b.append(t.replace("&lt;TOTAL&gt;", "Toplam (kaba)"))
    b.append('<p class="note">Ciro = adet × liste fiyatı. Komisyon, KDV, indirim ve maliyet düşülmedi. Beş modelin yöntemi tam aynı değil; toplam yalnız kabaca fikir verir.</p>')
    b.append('<div class="box warn"><b>Yöntem.</b>' + ul([
        "Hiçbir platform satış adedi vermiyor. Adet, yazılı yorum sayısından tahmin edildi.",
        "Yemek ve ilaç: Q4 yorum ÷ 3 × (puan sayısı ÷ yazılı yorum) × 10; alt ×8, üst ×33.",
        "Bebek ve taşıma çantası: son 90 gün yorumu ÷ 3 × 18; alt ×8, üst ×33.",
        "Makyaj: yorum oranı %5 **varsayım**.",
        "Kaynak kurallar: [Satışanaliz](https://satisanaliz.com/blog/trendyolda-bir-urun-kac-adet-satilmis-satis-adedini-ogrenmenin-yollari), [Kârmatik](https://karmatik.io/blog/trendyol-urun-ne-kadar-satti). Bunlar pratik kural, ölçüm değil.",
        "Pazar payı, dönüşüm, reklam bütçesi, iade ve mevsim **varsayım**.",
        "Güven **düşük**. Gerçek sonuç birkaç kat farklı olabilir. İlk 8–12 haftada güncelleyin.",
    ]) + "</div>")

    # lunch + medicine
    for name, idx, nth_band, nth_sc, extra in [
        ("Termal yemek çantası", "#### (a) Termal", 0, 0, "Yıl ortalaması = Ekim–Aralık ÷ 1,39."),
        ("Ev ilaç çantası", "#### (b) Ev ilaç", 1, 1, "Yıl ortalaması = Ekim–Aralık ÷ 0,86. 1.500 TL üstü neredeyse tamamen insülin soğutucu."),
    ]:
        price = REC[name][0]
        band = find(yi_t, "Bant (TL)", "İlan (örnek)", nth=nth_band)
        comp = find(yi_t, "Marka", "Favori / sepet", nth=nth_band)
        sc = find(yi_t, "Giriş fiyatı", nth=nth_sc)
        b.append(f"<h2>{name}</h2>{rec_box(name)}")
        b.append(f'<h3>Fiyat bandı pazarı (Trendyol örneklemi, tahmin)</h3>{table(*band)}<p class="note">{extra} Bu tüm pazar değil.</p>')
        b.append(f"<h3>Giriş fiyatı senaryoları</h3>{scen_table(price, scenario_rows(sc))}")
        b.append('<p class="note">İlk 12 ayın ortalaması. İlk 3 ayda yaklaşık yarısı beklenir. İade %20 / %10 / %10 (varsayım).</p>')
        b.append("<h3>Rakipler</h3>" + table(*pick(comp, [0, 1, 2, 3, 5, 8])))

    # baby + carrier
    for name, nth, what in [("Anne bebek çantası", 1, "Bebek sırt çantası"), ("The Hugo Carrier", 0, "The Hugo Carrier")]:
        price = REC[name][0]
        baby = nth == 1
        bands = find(bk_t, "Bant (TL)", "Örneklenen ilan", nth=0 if baby else 1)
        comp = find(bk_t, "Segment", "Marka – ürün", nth=0 if baby else 1)
        sc = find(bk_t, "Fiyat TL", "Yıllık net ciro", nth=1 if baby else 0)
        b.append(f"<h2>{name}</h2>{rec_box(name)}")
        b.append("<h3>Fiyat bandı pazarı (Trendyol, tahmin)</h3>" + table(*pick(bands, [0, 1, 2, 3, 5, 6, 7])))
        b.append('<p class="note">Bant toplamı = örneklem × 1,2 / 1,5 / 2 (uzun kuyruk, varsayım). Pay yüzdeleri yargı.</p>')
        rows = [[r[0] + " TL", r[3], r[5]] for r in sc[1]]
        b.append(f"<h3>Giriş fiyatı senaryoları</h3>{scen_table(price, rows)}")
        b.append('<p class="note">Ocak 2027 lansmanı, ilk 3 ay yarım hız. Reklam 10.000 / 20.000 / 50.000 TL ay (varsayım).</p>')
        b.append("<h3>Rakipler</h3>" + table(*pick(comp, [2, 3, 4, 7, 10])))

    # make-up
    name = "Seyahat makyaj çantası"
    b.append(f"<h2>{name}</h2>{rec_box(name)}")
    b.append("<h3>Fiyat bandı pazarı</h3>" + table(*find(mk_t, "Bant", "Talep işareti")))
    b.append('<p class="note">İncelenen 34 ilanda ayda ~10.400 adet (tahmin): ~6.900 adet 400 TL altında, ~3.300 adet 400–800 TL.</p>')
    ladder = [["499 TL (varsayım)", "Aylık tablo: kötü 2–10 / orta 16–75 / iyi 65–285", "~85 / ~630 / ~2.400"]]
    b.append("<h3>Giriş fiyatı senaryoları</h3>" + scen_table(499, ladder))
    b.append('<p class="note">Yalnız 499 TL için adet modeli var. 399, 599 ve 699–799 TL için adet hesaplanmadı.</p>')
    comp = find(mk_t, "Satıcı", "Aylık adet")
    rows = []
    for r in comp[1]:
        link = f"[{r[0]}]({mk_src[MK_URLS[r[0]]]})" if r[0] in MK_URLS else r[0]
        rows.append([r[1], link, r[2], "notlarda yok", r[3], r[7]])
    b.append("<h3>Rakipler</h3>" + table(["Marka / satıcı", "Ürün", "TL", "Materyal", "Puan / yorum", "Aylık adet (tahmin)"], rows))
    b.append('<p class="note">Bağlantısı olmayan satırlarda notlarda ürün adresi yok.</p>')

    # pilates candidate
    pil = find(ad_t, "Liste TL", "Aylık adet")
    b.append('<h2 id="pilates">Kıyas: spor / pilates çantası adayı</h2>')
    b.append('<div class="box">Makyaj çantası yerine düşünülen aday. Ayrıntı: <a href="yeni-canta.html">5. çanta adayları</a>.</div>')
    b.append(table(*pil))
    b.append('<p class="note">Aylık adet, oturmuş ilan için tahmin. Yıllık toplam hesaplanmadı. Açılış rampası, iade ve maliyet düşülmedi.</p>')
    page("satis-tahmini.html", "Satış tahmini", "\n".join(b))


# ---------- 2. fifth bag candidates ----------
def new_bag_page():
    rank = find(ad_t, "Aday", "Rekabet")
    prices = find(ad_t, "Liste TL", "Aylık adet")
    concept = section(AD, "**Konsept:", "**Üç fiyat noktası**")
    gaps = AD.split("### Gaps")
    b = ['<h1>5. çanta adayları</h1>',
         '<p class="lead">Makyaj çantası yerine ne yapılabilir? Bütün adetler <b>tahmin</b>.</p>',
         '<div class="box warn">Çift katlı makyaj çantasında adet talebi yüksek. Sorun talep değil; satış 150–450 TL\'de toplanıyor ve rekabet var.</div>',
         "<h2>Sıralama</h2>", table(*rank),
         '<p class="note">Trendyol ilk 10 ilan, 1 Ekim 2026 sonrası yorum. Adet = yorum ÷ 3 ÷ %5 (varsayım; ×0,4 ile ×1,67 arası oynar). İlk 10 toplamı pazarın tamamı değildir.</p>',
         "<h2>Kanıt: spor / pilates</h2>", ul(bullets(section(AD, "**Spor / pilates: öne çıkanlar** (TL | Q4 yorum | toplam puan)", "**Laptop / iş tote'u**"))),
         "<h2>Kanıt: diğer adaylar</h2><h3>Laptop / iş çantası</h3>", ul(bullets(section(AD, "**Laptop / iş tote'u**", "**Kedi / pet sırt çantası**"))),
         "<h3>Kedi / pet sırt çantası</h3>", ul(bullets(section(AD, "**Kedi / pet sırt çantası**", "**Çapraz telefon / tıraş**"))),
         "<h2>Birinci aday: Spacehugo Stüdyo Çantası</h2>",
         '<p class="note">Tasarım önerisi. Ölçüler test edilmeli.</p>', ul([l.strip()[2:] for l in concept.splitlines() if l.strip().startswith("- ")]),
         "<h2>Fiyat ve adet (tahmin)</h2>", table(*prices, us=lambda r: "önerilen" in r[0]),
         '<p class="note">Orta = benzer küçük ilanların yarısı / üçte biri (varsayım). Kötü = orta × 0,3; iyi = orta × 3. İade, reklam, komisyon, maliyet düşülmedi.</p>',
         "<h2>Makyaj çantasıyla dürüst kıyas</h2>",
         table(["", "Makyaj çantası", "Spor çantası"], [
             ["Fiyat", "499 TL (varsayım)", "999 TL / 1.490 TL"],
             ["Aylık adet, orta (tahmin)", "taban 50; 2027 net ~630 adet", "40 / 20"],
             ["Aylık ciro, orta (tahmin)", "~25 bin TL (brüt)", "~40 bin TL / ~30 bin TL"],
             ["Talep", "Güçlü ama ucuz", "Orta-üst fiyatta kanıt var (Shule 795 TL)"],
             ["Maliyet ve stok riski", "Daha düşük", "Daha yüksek (tahmin)"]]),
         ul(["\"Makyaj çantası çok satmaz\" düşüncesi adet açısından veriyle desteklenmiyor.",
             "400 TL üstünde yeni marka için makyaj çantası küçük kalıyor.",
             "Deri görünümlü spor çantaları yavaş: ayda ~20–70 adet (tahmin).",
             "Anne bebek sırt çantasıyla müşteri örtüşebilir.",
             "Öneri: 50–100 adetlik test partisi (varsayım)."]),
         "<h2>Açık sorular</h2>", ul(bullets(gaps[1]) + bullets(gaps[2].split("\n## ")[0])),
         '<div class="box"><b>Karar İsmail\'in.</b></div>',
         '<p><b>Makyaj çantası kalıyor (1 Ocak 2027).</b></p>']
    page("yeni-canta.html", "5. çanta adayları", "\n".join(b))


# ---------- 3. simpler carrier ----------
def clean(t):
    """Drop internal file:line references."""
    ref = r"(?:HES|UG|KT|PK|MLZ|PZR):\d+(?:-\d+)?"
    strip = lambda s: re.sub(r"\s*\((?:%s)(?:[,;] ?(?:%s))*\)" % (ref, ref), "", re.sub(r"(\()(?:%s)(?:-\d+)?, " % ref, r"\1", s)).strip()
    t = re.sub(ref + r" çevresindeki notlar", "tedarikçi notları", t)
    t = re.sub(r"PK:\d+(-\d+)? 60–120'nin", "60–120 TL aralığının", t).replace("§1.2'de", "Malzeme listesinde")
    t = strip(re.sub(r"\b(HES|UG|KT|PK|MLZ|PZR):\d+(-\d+)?( aralığının)?", "", t))
    return t.replace(" ()", "") or "-"


def clean_t(t, cols=None):
    head, rows = pick(t, cols) if cols else t
    return head, [[clean(c) for c in r] for r in rows]


def carrier_page():
    t = tables(SD)
    cost, bom, econ, fob, cuts, new_bom, margin, pattern, photos = t[:9]
    b = ['<h1>Carrier sade sürüm</h1>',
         '<p class="lead">İç belge. Maliyeti nasıl düşürürüz? Gerçek üretici teklifi yok; bütün maliyetler <b>tahmin</b>.</p>',
         '<div class="box warn"><b>Sonuç.</b>' + ul([
             "4.990 ve 5.490 TL mevcut verilerle tutmuyor.",
             "5.990 TL ancak sade sürüm, ucuz teklif ve ağırlıkla kendi siteden satışla tutuyor.",
             "Hedef: üreticiye her şey dahil **≤ 2.750 TL**, tavan **3.200 TL** (KDV dahil).",
             "Teklif 3.200 TL'yi aşarsa fiyat 6.990–7.490 TL olmalı.",
             "Karar (1 Ocak 2027, İsmail): fiyat 14.900 TL değil, 5-6 bin TL olacak. Bu sayfa sade sürümü 5.990 TL için kuruyor."]) + "</div>",
         "<h2>Bugünkü maliyet</h2><h3>Dosyalardaki rakamlar (KDV dahil)</h3>", table(*clean_t(cost, [0, 1])),
         '<p class="note">Üretim + hediye + ambalaj 5.300 TL. Bu, 4.990 TL satış fiyatından fazla.</p>',
         "<h3>Malzeme listesi (aşağıdan yukarı, tahmin)</h3>", table(*clean_t(bom, [0, 1, 2, 3])),
         '<p class="note">Toplam (650 TL hediye ile) ≈ 5.700 TL. Hesaplayıcıda 5.150 TL. Miktarlar kalıptan; top eni 140 cm varsayım.</p>',
         "<h2>Hedef birim ekonomi: 4.990 / 5.490 / 5.990 TL</h2>",
         ul(["Komisyon %20 (varsayım; [OZVA Digital](https://ozvadigital.com/trendyol-komisyon-oranlari), [Paraşüt](https://www.parasut.com/blog/trendyol-magaza-komisyon-oranlari)). Satıcı panelinden doğrulayın; %22,5 olabilir.",
             "Varsayımlar: reklam net cironun %15'i, iade %8, kargo 303 TL, ambalaj 150 TL, hizmet 13,19 TL. Kendi sitede ödeme %3.",
             "Sağlıklı marj: net cironun %25'i (en az %15), sabit gider ve kurumlar vergisinden önce."]),
         table(*econ), "<h3>İzin verilen en yüksek üretici fiyatı (çanta + yatak + hediye, KDV dahil TL)</h3>", table(*clean_t(fob)),
         '<div class="box warn"><b>Riskler.</b>' + ul([
             "Reklamdan bir satışın maliyeti 2.700–10.700 TL hesaplanmıştı. Burada ~750 TL varsayıldı. Tutmazsa hiçbir fiyat kârlı olmaz.",
             "Aylık ~45.000 TL sabit gider için 5.990 TL'de %15 marjla ayda ~60 çanta gerekir.",
             "3.000–7.000 TL bandında Trendyol'da talep zayıf."]) + "</div>",
         "<h2>Sadeleştirmeler (tasarrufa göre sıralı, çanta başı TL, tahmin)</h2>", table(*clean_t(cuts)),
         "<h2>Önerilen sade sürüm</h2><h3>Korunan katı kurallar</h3>",
         ul(["50 × 30 × 35 cm sert kutu. Yanlar altta deri, üstte file.",
             "Sol kapı: 3 yanı metal fermuarlı, alttan menteşeli.",
             "Ön: üstte file, açılı altta deri, yarım ay kapak, logo.",
             "Arka tamamen kapalı. Dışta deri, valiz bandı, 2 dikey kemer ilmeği, 2 fermuarlı cep. İçte kapitone, gizli göz, numaralı plaka.",
             "Altın metal fermuar, deri çekecek yok. Gerçek deri yok."]),
         "<h3>Değişen</h3>",
         ul(["İyi sınıf PU vegan deri (mikrofiber yerine).", "Hediye yok, yatak yok.",
             "Markasız kaliteli metal fermuar.", "Hazır (metre ile) kapitone astar.", "25 cm iç cep çıkar (onay gerekli).",
             "Orijinallik kartı ve kılıfı çıkar; plaka kalır.", "Sade toz torbası.", "Renk 9 → 2: zümrüt, siyah çakıl."]),
         "<h3>Yeni malzeme listesi (KDV dahil, tahmin)</h3>", table(*new_bom),
         '<div class="box warn">Bu toplam 2.750 TL hedefinin ve 3.200 TL tavanının üstünde. 300+ adette malzemede %20–25 düşüş (<b>varsayım</b>) olursa ≈ 2.900 TL. Teklif almadan garanti yok.</div>',
         "<h3>5.990 TL'de marj (tahmin)</h3>", table(["Kanal", "Maliyet 2.750", "Maliyet 2.900", "Maliyet 3.700"], margin[1]),
         '<div class="box"><b>Fiyat (öneri):</b> 5.990 TL, ana kanal kendi site. Teklif 3.200 TL\'yi aşarsa 6.990–7.490 TL.</div>',
         "<h2>Kalıp değişiklikleri</h2>", table(*clean_t(pattern)),
         "<h2>Artık uymayacak fotoğraflar</h2>", table(*photos),
         '<p class="note">Metin de değişmeli: "fermuarlı iç cep" ve "mikrofiber" (onaylanırsa).</p>',
         "<h2>Verilen kararlar (1 Ocak 2027)</h2>",
         ul(["Yatak yok. Taban: dikili, kapitone, yastıklı düz taban (1 cm sünger, varsayım).",
             "Hiçbir hediye yok: tasma, AirTag tutucu, pasaport kılıfı, orijinallik kartı yok.",
             "2 renk: zümrüt yeşili, siyah çakıl.",
             "Yukarıdaki maliyet tabloları bu karardan önceki hesaptır; yatak ve hediye satırları artık geçersiz."]),
         "<h2>Senin vereceğin kararlar</h2>",
         table(["Karar", "Çatışma / not"], [
             ["Fiyat: 5.490 mı, 5.990 mı?", "5-6 bin TL kararı verildi; 5.490 TL mevcut maliyetle tutmuyor."],
             ["Arka içte kapitone yerine düz astar (~150–200 TL)", "**Kural 4 ve 6 ile çatışır.** Sade sürümde yapılmadı."],
             ["25 cm iç cebi kaldırmak (~130 TL)", "Kural 4 \"gizli fermuarlı cep + plaka\" diyor. Onay gerekli."],
             ["Kapının iç yüzü deri mi, kapitone mi?", "**Mevcut çelişki:** kural 1 \"içte kapitone\", kalıpta deri. Üreticiden önce karar ver."],
             ["Malzeme: PU mu, mikrofiber mi?", "Karar \"mikrofiber vegan deri\". PU için soyulma testi iste."],
             ["Üst file sabit", "Önerilmez: fotoğraflar ve ürün vaadi değişir."]]),
         "<h2>Sıradaki adımlar</h2>",
         ul(["Mevcut ve sade sürüm için 100 ve 300 adetlik, KDV dahil, faturalı teklif al.", "Satıcı panelinden komisyon oranını doğrula.", "Yukarıdaki kararları ver."])]
    page("carrier-sade.html", "Carrier sade sürüm", "\n".join(b))


# ---------- 4. product pages ----------
def gallery(bag):
    src, out = ROOT / "photos/v3" / bag / "out", HERE / "img/v3" / bag
    figs, shown = [], set()
    for s in PLAN[bag]:
        png = src / f"{s['id']}.png"
        if not png.exists():
            continue
        try:
            im = Image.open(png).convert("RGB")
        except OSError:  # still being written
            continue
        out.mkdir(parents=True, exist_ok=True)
        if im.width > 1200:
            im = im.resize((1200, round(im.height * 1200 / im.width)), Image.LANCZOS)
        im.save(out / f"{s['id']}.jpg", quality=82, optimize=True, progressive=True)
        cap = html.escape(s["tr"])
        figs.append(f'<figure><img src="img/v3/{bag}/{s["id"]}.jpg" alt="{cap}" loading="lazy"><figcaption>{cap}</figcaption></figure>')
        shown.add(s["id"])
    return figs, shown


def product_page(file, bag, title, lead, decisions, spec, included, prices, rivals, warn=""):
    figs, shown = gallery(bag)
    plan = [[str(i), str(s["round"]), s["id"], s["tr"], "hazır" if s["id"] in shown else "bekliyor"] for i, s in enumerate(PLAN[bag], 1)]
    b = [f"<h1>{title}</h1>", f'<p class="lead">{lead}</p>', '<h2 id="kararlar">Kararlar</h2>', kv(decisions)]
    if warn:
        b.append(f'<div class="box warn">{warn}</div>')
    b.append('<h2 id="canta">Çanta</h2>')
    for head, items in spec:
        b.append(f"<h3>{head}</h3>{ul(items)}")
    b += ['<h2 id="hediye">Çantayla gelenler</h2>', included,
          '<h2 id="fiyat">Fiyat haritası</h2>', table(None, prices, us=lambda r: r[0].startswith("Spacehugo")),
          '<p class="note">Rakip fiyatları 1 Ocak 2027 okuması. Ayrıntı ve senaryolar: <a href="satis-tahmini.html">Satış tahmini</a>.</p>',
          '<h2 id="rakip">Rakipler</h2>', ul(rivals),
          '<h2 id="plan">Görsel planı</h2>',
          table(["#", "Tur", "Dosya", "Açıklama", "Durum"], plan),
          '<p class="note">Tur 1: ana görseller. Tur 2: onaylı ana görsellerden üretilenler.</p>',
          f'<h2 id="tasarim">Görseller ({len(figs)} / {len(plan)})</h2>',
          f'<div class="gal">{"".join(figs)}</div>' if figs else "<p>Henüz görsel yok.</p>"]
    page(file, title, "\n".join(b))
    return len(figs), len(plan)


def common_decisions(price_name, size, colour, label):
    return [["Fiyat", f"**{thousands(REC[price_name][0])} TL** (öneri, tahmin; henüz karar değil)"],
            ["Ölçü", f"**{size}**"],
            ["Malzeme", "**Mat mikrofiber vegan deri.** Gerçek deri yok."],
            ["Renk", colour],
            ["Donanım", "Fırçalanmış açık altın metal"],
            ["Fermuar", "Çekecek yalnız metal. Deri dil, ilmek, uç yok."],
            ["Logo", label],
            ["Kenar", "Ton sür ton biye"]]


NOTHING = ('<div class="box"><b>Hiçbir şey dahil değil.</b> Yalnız çanta satılır. {}</div>')
BODY = ["29 × 21 × 14 cm (en × boy × derinlik). Yaklaşık 8,5 L (tahmin).",
        "Dik kutu, üst köşeler yumuşak yuvarlak, yanlar düz. Kendi başına durur."]
CARRY = ["Üstte iki rulo sap.", "İki yanda açık altın D halka.", "Çıkarılabilir omuz askısı, açık altın döner kancalı.",
         "Üstte iki başlı metal spiral fermuar; iki yandan yaklaşık üçte iki yüksekliğe iner. Kapak arkaya açılır."]


def lunch():
    return product_page(
        "urun-yemek.html", "orbit-lux", "Orbit Lux · termal yemek çantası", "Krem ya da siyah, termal astarlı yemek çantası.",
        common_decisions("Termal yemek çantası", "29 × 21 × 14 cm", "**2 renk:** krem (#ECE3D2), siyah", "\"spacehugo\", krem etikete kör baskı, ön cebin sağ altında"),
        [("Gövde", BODY + ["Dış yüz krem ya da siyah mat mikrofiber vegan deri."]),
         ("Açılış ve taşıma", CARRY),
         ("Cepler", ["**Ön cep:** fermuarlı, körüklü, büyüyebilen. Yaklaşık 24 × 14 cm. Körük 5 cm. Boşken ~3 cm, doluyken ~5 cm öne çıkar. Üst kenarda yatay metal fermuar. Kapak yok.",
                     "**Kapak içi cep:** tek, ince krem file; kendi yatay metal fermuarıyla kapanır."]),
         ("İç", ["Pürüzsüz gümüş yansıtıcı termal astar, dikişleri bantlı.", "İçte başka bölme yok."]),
         ("Donanım", ["Ana fermuar (2 sürgü), ön cep fermuarı, kapak cebi fermuarı.", "2 D halka, 2 döner kanca."])],
        NOTHING.format("Çatal, kaşık, bıçak yok. Yemek kabı, şişe, buz aküsü yok."),
        [["Rakip: DysCase 8 L", "226–237 TL"], ["Rakip: brandbaby deri görünümlü", "635 TL"], ["Rakip: motheric vegan deri", "807 TL"],
         ["Rakip: Frelso", "1.106 TL"], ["Spacehugo (öneri, tahmin)", "1.490 TL"], ["Rakip: Peppythings Rocky / Space", "2.000–2.500 TL"],
         ["Rakip: Stanley", "3.874–5.999 TL"], ["Rakip: Polarbox Ondas", "6.399 TL"]],
        ["**DysCase:** en çok satan, ucuz. Ayda ~985–1.233 adet (tahmin).",
         "**Peppythings:** tasarım lideri, 2.000–2.500 TL. Marka toplamı ayda ~95 adet (tahmin).",
         "**Frelso:** 1.106 TL, ayda ~158 adet (tahmin).",
         "Deri / vegan deri rafı neredeyse boş. Boşluk, talep kanıtı değil."],
        "<b>Not:</b> sitedeki eski metinde \"yanda kaşık yeri\" ve kaşıklı bir görsel var. Yeni kurala göre kaşık yok.")


def medicine():
    return product_page(
        "urun-ilac.html", "ilac", "Ev İlaç Çantası", "Evin ilaçları tek yerde, ayakta ve düzenli.",
        common_decisions("Ev ilaç çantası", "29 × 21 × 14 cm (yemek çantasıyla aynı gövde)", "**2 renk:** adaçayı yeşili (#A3B39C), krem",
                         "\"spacehugo\", ton sür ton adaçayı etikete kör baskı, kapağın sağ altında. Haç ya da eczane işareti yok."),
        [("Gövde", BODY + ["Dış yüz adaçayı yeşili ya da krem mat mikrofiber vegan deri."]),
         ("Açılış ve taşıma", CARRY),
         ("Cepler", ["**Ön cep:** düz yama cep, yaklaşık 24 × 13 cm, körüksüz. Biyeli, köşeleri yuvarlak kapak; gizli mıknatısla kapanır.",
                     "**Kapakta 2 fermuarlı şeffaf file cep:** üst üste, her biri kendi metal fermuarıyla (blister ve termometre).",
                     "**Kapakta ince buz aküsü gözü:** file ceplerin altında."]),
         ("İç bölme", ["Çıkarılabilir krem süngerli bölme.", "2 sıra × 4 dik göz; her göz yaklaşık 6 × 6 cm, 9 cm yükseklik.",
                       "Bir gözde şurup şişesi için krem lastik ilmek.", "Gümüş yansıtıcı termal astar."]),
         ("Donanım", ["Ana fermuar (2 sürgü), 2 file cep fermuarı, gizli mıknatıs.", "2 D halka, 2 döner kanca."])],
        NOTHING.format("İlaç, termometre, buz aküsü yok. Çatal-kaşık yok."),
        [["Rakip: düz ilk yardım çantası", "282 TL"], ["Rakip: CEDAN boş ilaç çantası", "389 TL"], ["Rakip: insülin çantaları", "515–2.799 TL"],
         ["Rakip: Ocean Home jüt keten", "693 TL"], ["Spacehugo (öneri, tahmin)", "1.490 TL"], ["Rakip: NKSKY dolu ecza çantası", "1.794 TL"]],
        ["Ev için tasarımlı premium ilaç çantası rakibi bulunamadı.",
         "1.000 TL üstünde satan şey insülin soğutucusu.",
         "Plastik ilaç ve ecza kutuları ucuz ve çok satıyor (354–975 TL).",
         "Soğutma jeli ve sıcaklık testi olmadan insülin çantası diye satılmamalı."])


def baby():
    return product_page(
        "urun-bebek.html", "luna-lux", "Luna Lux · anne bebek sırt çantası", "Öne açılan, düzenli bir bebek bakım sırt çantası.",
        [["Fiyat", "**4.500 TL** (öneri, tahmin; henüz karar değil)"], ["Ölçü", "**40 × 30 × 17 cm** (boy × en × derinlik; 10 cm gövde + 7 cm ön bölme)"],
         ["Ağırlık", "Hedef ≤ 1.150 g (numunede tartılır)"], ["Malzeme", "**Çakıl dokulu mat mikrofiber vegan deri.** Gerçek deri yok."],
         ["Renk", "**2 renk:** kum (#CDB899), siyah (#1E1C1B)"],
         ["Donanım", "Fırçalanmış açık altın metal"], ["Fermuar", "Çekecek yalnız metal. Deri dil, ilmek, uç yok."],
         ["Logo", "\"spacehugo\", küçük krem etikete kör baskı, sağ altta"], ["Kaynak föy", "Teknik föy v2.5 (15.12.2026)"]],
        [("Ön bölme", ["28 × 20 × 7 cm kutu cep. Fermuarı üstten yanlara iner.", "İçinde 2 folyo astarlı termal biberon gözü.", "Telefon cebi.",
                       "**Powerbank kılıfı:** telefon cebinin arkasında, iç ölçü 75 × 110 mm. Powerbank dahil değil."]),
         ("Dış cepler", ["Ön bölmenin üstünde 18 cm yatay fermuarlı cep.", "İki yanda açık yan cep, 10 × 15 cm, lastik ağızlı."]),
         ("Ana bölme (ön panel öne açılır)", ["Ana metal fermuar üstü ve iki yanı dolaşır; ön panel kapak gibi öne yatar.", "Açık yulaf rengi silinebilir astar.",
                                              "Yanlarda lastikli açık cepler; arka astarda 3 bölmeli organizer.", "20 cm fermuarlı iç cep.",
                                              "**Emzik cebi:** silinebilir, mıknatıslı kapaklı, biberonlardan ayrı.", "**Islak mendil cebi:** gizli mıknatıslı kapak.",
                                              "**Anahtar kordonu:** açık altın küçük döner kancalı."]),
         ("Kablo çıkışı", ["Sağ körükte gizli Ø10 mm metal kuşgözü; tabandan 270 mm. Dışta USB yuvası yok."]),
         ("Sırt ve taşıma", ["3D hava filesi kaplı dolgulu sırt.", "Bavul koluna geçen yatay bant.", "Dolgulu, hava fileli askılar; üstte klips toka (sökülebilir), altta ayar tokası.",
                             "Üstte tek rulo sap.", "Sap köklerinde puset askısı için D halkalar."]),
         ("Taban", ["Sertleştirme levhası.", "4 küçük açık altın metal ayak (Ø12)."]),
         ("Donanım listesi", ["Ana fermuar #5 metal diş, 64 cm, 2 sürgü.", "Ön yüz ve iç cep fermuarları #3; ön bölme fermuarı.",
                              "2 klips toka (25 mm), 2 ayar tokası (25 mm).", "4 döner kanca (20 mm, puset askısı), 1 küçük döner kanca (12 mm, anahtar).",
                              "Gizli mıknatıslı çıtçıtlar (18 mm ve 14 mm), 1 kuşgözü, 4 ayak."])],
        "<ul><li>Katlanır dolgulu alt açma pedi, 60 × 34 cm</li><li>Fermuarlı, su geçirmez kirli bez torbası, 25 × 20 cm</li>"
        "<li>İki kısa puset askısı, açık altın kancalı</li><li>Toz torbası</li></ul>",
        [["Rakip: Lui Baby", "594–964 TL"], ["Rakip: Elele / Lucina", "2.479–2.500 TL"], ["Rakip: MY Collection / motheric", "3.850–5.200 TL"],
         ["Spacehugo (öneri, tahmin)", "4.500 TL"], ["Rakip: Skip Hop Forma", "5.865–7.498 TL"], ["Rakip: Childhome (Beymen)", "6.500–8.950 TL"],
         ["Rakip: Lässig (Beymen)", "10.499–12.999 TL"]],
        ["**Lui Baby:** hacim lideri. 594 TL model ayda ~970 adet (tahmin).",
         "**MY Collection ve motheric:** yerli vegan/suni deri; Trendyol'da zayıf (toplam ayda ~55 adet, tahmin).",
         "**Skip Hop:** 3.500 TL üstünde önde; ayda ~6–96 adet (tahmin).",
         "3.500 TL üstü, örneklenen yorumların yalnız ~%3'ü."],
        "<b>Föy güncellenmeli:</b> föy v2.5 fermuar çekeceğinde \"deri kuyruk\" diyor. 31.12.2026 kuralı fermuarda deriyi yasaklıyor. Bu sayfa yeni kurala uyar. Föyde ayrıca YKK fermuar ve hediye kutusu geçiyor.")


if __name__ == "__main__":
    raise SystemExit("Arşiv: sayfaları old/ altında donduruldu. Yeni rapor: python3 marka_build.py")
    sales_page()
    new_bag_page()
    carrier_page()
    for name, fn in (("yemek", lunch), ("ilac", medicine), ("bebek", baby)):
        print(name, "görsel %d / %d" % fn())
    missing = []
    for f in ["satis-tahmini.html", "yeni-canta.html", "carrier-sade.html", "urun-yemek.html", "urun-ilac.html", "urun-bebek.html"]:
        for ref in re.findall(r'(?:href|src)="([^"#]+)"', (HERE / f).read_text()):
            if not ref.startswith("http") and ref != "./" and not (HERE / ref).exists():
                missing.append((f, ref))
    print("eksik bağlantı:", missing)
