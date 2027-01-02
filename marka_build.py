"""Spacehugo brand report: the home page (market analysis), one page per bag, the sales calculator, the archive.

Run: python3 marka_build.py
Pages it writes: index.html, canta-yemek.html, canta-ilac.html, canta-makyaj.html, canta-bebek.html, canta-carrier.html, old.html.
The bag pages are shown to the maker: no price, no cost, no other company (checked at the end, the build stops on a hit).
hesap.html is hand-written (the calculator); it shares the navigation written here.
"""
import csv, html, importlib.util, json, re, statistics, sys
from pathlib import Path
from PIL import Image

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
import kalip_canta as C          # writes kalip-<bag>.html on import
import kalip_tasima as K         # writes kalip-tasima.html on import
import urun_build as U           # archived builder; used here only for its markdown/table helpers and parsed notes

E = html.escape
NOTES = ROOT / "research_notes"
DATA = NOTES / "Trendyol çanta satışları" / "data"
PHOTOS = ROOT / "photos"

# ---------------------------------------------------------------- page frame
NAV = [("./", "Spacehugo"), ("canta-yemek.html", "Yemek"), ("canta-ilac.html", "İlaç"), ("canta-makyaj.html", "Makyaj"),
       ("canta-bebek.html", "Bebek"), ("canta-carrier.html", "Köpek taşıma"), ("hesap.html", "Satış hesaplayıcı"), ("old.html", "Old")]
SITE = "https://ismailegilmez.github.io/spacehugo/"


def nav(current):
    links = "".join(f'<a href="{h}"{" aria-current=" + chr(34) + "page" + chr(34) if h == current else ""}>{t}</a>' for h, t in NAV)
    return (f'<nav class="toc" aria-label="Bölümler">{links}'
            f'<a class="site" href="{SITE}" target="_blank" rel="noopener">Website ↗</a></nav>')


STYLE = """.wrap{max-width:1120px}
td.n,th.n{text-align:right;font-variant-numeric:tabular-nums;white-space:nowrap}
tr.us td{background:var(--oat);font-weight:600}
.toc a[aria-current]{color:var(--ink);font-weight:500}.toc .site{margin-left:auto;color:var(--ink)}
.gal{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:12px;margin-top:14px}
.gal figure{margin:0}.gal img{width:100%;height:auto;display:block;background:#fff;border:1px solid var(--stone)}
figcaption{font-size:13px;color:var(--muted);margin-top:6px}
.bags{display:grid;grid-template-columns:repeat(auto-fill,minmax(190px,1fr));gap:14px;margin:18px 0 8px}
.bags a{display:block;text-decoration:none;color:var(--ink);border:1px solid var(--stone);background:#fff}
.bags img{width:100%;aspect-ratio:4/5;object-fit:cover;display:block}
.bags b{display:block;padding:10px 12px 2px;font-size:16px}.bags span{display:block;padding:0 12px 12px;font-size:13px;color:var(--muted)}
.heat td.h{text-align:right;font-variant-numeric:tabular-nums}
.kpi{display:grid;grid-template-columns:repeat(auto-fill,minmax(210px,1fr));gap:12px;margin:16px 0}
.kpi div{border:1px solid var(--stone);background:#fff;padding:12px 14px}.kpi b{display:block;font-size:24px;font-family:"Cormorant Garamond",serif}
.kpi span{font-size:13px;color:var(--muted)}
.sub{font-size:13px;color:var(--muted)}
.kal .big,.kal .rule,.kal .legend{margin-top:12px}
.tbl td:first-child{min-width:150px}
@media print{.toc{display:none}}"""


def page(file, title, body, extra_css=""):
    (HERE / file).write_text(f"""<!DOCTYPE html>
<html lang="tr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>Spacehugo · {E(title)}</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@500;600&family=Jost:wght@400;500;600&display=swap">
<link rel="stylesheet" href="style.css">
<style>
{STYLE}
{extra_css}
</style>
</head>
<body>
{nav(file)}
<div class="wrap">
{body}
</div>
</body>
</html>
""")


def th(s):
    return s if s.startswith("<th") else f"<th>{s}</th>"


def num(n):
    return f"{round(n):,}".replace(",", ".")


def tl(n):
    return num(n) + " TL"


def tbl(head, rows, cls="", us=None, num_cols=()):
    h = "".join(f'<th class="n">{E(c)}</th>' if i in num_cols else f"<th>{E(c)}</th>" for i, c in enumerate(head))
    body = []
    for r in rows:
        tds = "".join(f'<td class="n">{c}</td>' if i in num_cols else f"<td>{c}</td>" for i, c in enumerate(r))
        body.append(f'<tr{" class=" + chr(34) + "us" + chr(34) if us and us(r) else ""}>{tds}</tr>')
    return f'<div class="tbl"><table class="{cls}"><thead><tr>{h}</tr></thead><tbody>{"".join(body)}</tbody></table></div>'


# ---------------------------------------------------------------- 1. market data (Trendyol review history)
LABEL = {
    "okul sırt çantası": "Okul sırt çantası", "çocuk okul çantası": "Çocuk okul çantası", "laptop çantası": "Laptop çantası",
    "laptop sırt çantası": "Laptop sırt çantası", "erkek evrak çantası": "Erkek evrak çantası", "erkek postacı çantası": "Erkek postacı çantası",
    "erkek göğüs çantası": "Erkek göğüs çantası", "erkek bel çantası": "Erkek bel çantası",
    "omuz": "Kadın omuz çantası", "el_kol": "Kadın el / kol çantası", "capraz": "Kadın çapraz çanta", "sirt": "Kadın sırt çantası",
    "ilk_yardim": "İlk yardım çantası", "ilac": "İlaç çantası", "promosyon": "Promosyon çantası", "bez_canta_toptan": "Toptan bez çanta",
    "pet_tasima": "Evcil hayvan taşıma çantası", "telefon": "Telefon çantası", "orgu": "Örgü çanta", "el_yapimi": "El yapımı çanta",
    "anne_bebek": "Anne bebek bakım çantası", "beslenme_termos": "Beslenme / termal yemek çantası", "plaj_hasir": "Plaj / hasır çanta",
    "bez_tote": "Bez tote çanta",
    "kabin": "Kabin boy valiz", "seyahat": "Seyahat / spor çantası", "makyaj": "Makyaj çantası", "bel": "Bel çantası (unisex)",
    "duz": "Seyahat düzenleyici",
}
OURS = {"beslenme_termos": "canta-yemek.html", "ilac": "canta-ilac.html", "makyaj": "canta-makyaj.html",
        "anne_bebek": "canta-bebek.html", "pet_tasima": "canta-carrier.html"}
BANDS = [(0, 250, "250 TL altı"), (250, 500, "250–500"), (500, 1000, "500–1.000"), (1000, 2000, "1.000–2.000"),
         (2000, 4000, "2.000–4.000"), (4000, 10 ** 9, "4.000 TL üstü")]


def load_products():
    """One dict per product: type, brand, name, url, price, ratings, written, m[48] (written reviews per month, 2023-01..2026-12)."""
    prods = {}
    for f in ["kadin.csv", "okul_laptop_erkek.csv", "saglik_promosyon_pet_telefon.csv", "bebek_yemek_plaj_bez.csv"]:
        for r in csv.DictReader(open(DATA / f, encoding="utf-8")):
            k = (r["bag_type"], r["content_id"])
            p = prods.setdefault(k, dict(type=r["bag_type"], brand=r["brand"], name=r["product"], url=r["url"].split("?")[0],
                                         price=float(r["price_tl"]), ratings=int(r["total_ratings"]),
                                         written=int(r["total_written_reviews"]), m={}))
            p["m"][r["month"]] = int(r["written_reviews"]) if r["written_reviews"] != "" else None   # empty = not measured
    out = []
    for p in prods.values():
        months = sorted(p["m"])
        p["m"] = [p["m"][k] for k in months]
        out.append(p)
    spec = importlib.util.spec_from_file_location("fetch_seyahat", DATA / "fetch_seyahat.py")
    fs = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(fs)
    for g, rows in fs.load().items():
        for r in rows:
            out.append(dict(type=g, brand=r["brand"], name=r["name"], url=r["url"], price=r["price"], ratings=r["ratings"],
                            written=r["written"], m=r["m"]))
    return out


def units(p, months):
    """Estimated units sold over the given months: written reviews × (ratings ÷ written) × 10. TAHMİN.
    None when any month was not measured (an empty cell is unknown, never zero)."""
    if any(x is None for x in months):
        return None
    if not p["written"]:
        return 0.0
    return sum(months) * p["ratings"] / p["written"] * 10


def per_month_2026(p):
    u = units(p, p["m"][36:48])
    return None if u is None else u / 12


def year_units(p, y):
    i = (y - 2023) * 12
    return units(p, p["m"][i:i + 12])


PRODUCTS = load_products()
for _p in PRODUCTS:
    _p["mo"] = per_month_2026(_p)


def band_of(price):
    return next(i for i, (a, b, _) in enumerate(BANDS) if a <= price < b)


def short(name, n=60):
    return name if len(name) <= n else name[:n - 1].rstrip() + "…"


def mo(p):
    return p["mo"] or 0


def pid(p):
    m = re.search(r"-p-(\d+)", p["url"])
    return m.group(1) if m else p["url"]


def market_section():
    seen, uniq = set(), []
    for p in PRODUCTS:                       # a product can sit in two lists (e.g. men's and unisex waist bags): count it once
        if pid(p) not in seen:
            seen.add(pid(p))
            uniq.append(p)
    measured = [p for p in uniq if p["mo"] is not None]
    types = sorted({p["type"] for p in PRODUCTS}, key=lambda t: -sum(mo(p) for p in PRODUCTS if p["type"] == t))
    total = sum(mo(p) for p in measured)
    b = ['<h2 id="piyasa">Piyasa analizi: Türkiye\'de online çanta satışı</h2>',
         '<div class="box warn"><b>Bu rakamlar nasıl çıktı?</b>' + U.ul([
             "Kaynak Trendyol. Hiçbir site satış adedi yayımlamıyor. Bu yüzden adetler <b>tahmindir</b>.",
             f"{len(types)} çanta türünde, her türün en çok satan ilk ~10 ürününe bakıldı: {len(PRODUCTS)} satır, {len(uniq)} farklı ürün (bazı ürünler iki listede; toplamlarda bir kez sayıldı). Her ürün için Ocak 2023'ten Aralık 2026'ya kadar her ay kaç yazılı yorum geldiği sayıldı (okuma 30 Aralık 2026 – 1 Ocak 2027).",
             "Aylık adet = o aydaki yazılı yorum × (toplam puan ÷ yazılı yorum) × 10. Pratik kural: her 8–15 satıştan biri yorum bırakır ([Satışanaliz](https://satisanaliz.com/blog/trendyolda-bir-urun-kac-adet-satilmis-satis-adedini-ogrenmenin-yollari), [Kârmatik](https://karmatik.io/blog/trendyol-urun-ne-kadar-satti)). Ölçüm değil; gerçek sayı 2–3 kat farklı olabilir.",
             "Tablolarda <b>2026 aylık ortalaması</b> var (yılın 12 ayı ÷ 12). Okul ve plaj gibi mevsimlik türler böylece tek aya göre şişmez.",
             f"<b>{len(uniq) - len(measured)} ürünün 2026 ayları ölçülemedi</b> (çoğu kadın çantası: Trendyol otomatik okumayı engelledi). Bunlar adet toplamlarına <b>katılmadı</b>; tabloda \"n / 10 ölçüldü\" yazar ve toplam \"en az\" demektir. Her ürün için ölçülen <b>toplam puan sayısı</b> ayrı sütunda: ömür boyu talebin kaba göstergesi.",
             "Bu tüm pazar değil, en çok satanların payı. Uzun kuyruk (binlerce küçük ilan) dahil değil. Fiyat, okuma günündeki ilan fiyatıdır.",
             "Hepsiburada, Amazon, markaların kendi siteleri ve Instagram satışları bu tablolarda yok.",
         ]) + "</div>"]

    ours = [p for p in measured if p["type"] in OURS]
    above = sum(mo(p) for p in measured if p["price"] >= 1000)
    b.append('<div class="kpi">'
             f'<div><b>{num(total)}</b><span>adet / ay: ölçülen {len(measured)} çok satan ürünün 2026 ortalaması (tahmin)</span></div>'
             f'<div><b>%{above / total * 100:.0f}</b><span>bu adetlerin 1.000 TL ve üstündeki payı</span></div>'
             f'<div><b>{num(statistics.median(p["price"] for p in uniq))} TL</b><span>{len(uniq)} çok satanın medyan fiyatı</span></div>'
             f'<div><b>{num(sum(mo(p) for p in ours))}</b><span>adet / ay: bizim 5 kategorimizdeki çok satanlar (tahmin)</span></div></div>')

    # 1a: bag types
    rows = []
    for t in types:
        ps = [p for p in PRODUCTS if p["type"] == t]
        ms = [p for p in ps if p["mo"] is not None]
        tot = sum(mo(p) for p in ms)
        prices = sorted(p["price"] for p in ps)
        top = max(ms, key=mo) if ms else max(ps, key=lambda p: p["ratings"])
        both = [p for p in ps if year_units(p, 2024) is not None and year_units(p, 2026) is not None]
        trend = (num(sum(year_units(p, 2024) for p in both) / 12) + " → " + num(sum(year_units(p, 2026) for p in both) / 12)
                 + (f" ({len(both)} ürün)" if len(both) < len(ps) else "")) if both else "ölçülmedi"
        if not ms:
            adet = "ölçülmedi"
        elif len(ms) < len(ps):
            adet = f"≥ {num(tot)} <span class=sub>({len(ms)} / {len(ps)} ölçüldü)</span>"
        else:
            adet = num(tot)
        name = LABEL.get(t, t)
        if t in OURS:
            name = f'<a href="{OURS[t]}">{E(name)}</a>'
        topinfo = f'{num(top["mo"])}/ay' if top["mo"] is not None else f'{num(top["ratings"])} puan'
        rows.append([name, str(len(ps)), f"{num(prices[0])}–{num(prices[-1])}", num(statistics.median(prices)), adet,
                     num(sum(p["ratings"] for p in ps)), trend,
                     f'<a href="{E(top["url"])}" target="_blank" rel="noopener">{E(top["brand"])}</a> · {tl(top["price"])} · {topinfo}'])
    b.append('<h3 id="turler">Hangi çanta ne kadar satıyor?</h3>')
    b.append('<p>Tür başına en çok satan ~10 ürünün toplamı. Vurgulu satırlar bizim beş çantamızın kategorisi.</p>')
    b.append(tbl(["Tür", "Ürün", "Fiyat aralığı (TL)", "Medyan TL", "Adet / ay 2026", "Toplam puan", "Adet / ay 2024 → 2026", "En çok satan: marka · fiyat · adet"],
                 rows, us=lambda r: "canta-" in r[0], num_cols=(1, 3, 4, 5)))
    b.append('<p class="note">"2024 → 2026" bugünün çok satanlarının kendi geçmişi, iki yılı da ölçülen ürünlerle; pazarın büyümesi değil (2024\'te olup bugün listede olmayan ürünler sayılmadı). 2023 verilmedi: Trendyol yaklaşık son üç yılın yorumlarını gösteriyor. Adetler tahmin.</p>')

    # 1b: price bands overall (measured products only)
    rows = []
    for i, (_, _, lab) in enumerate(BANDS):
        ps = [p for p in measured if band_of(p["price"]) == i]
        t = sum(mo(p) for p in ps)
        rows.append([lab, str(len(ps)), num(t), f"%{t / total * 100:.1f}", num(statistics.median(mo(p) for p in ps)) if ps else "–"])
    b.append('<h3 id="bantlar">Hangi fiyatta ne kadar satılıyor?</h3>')
    b.append(tbl(["Fiyat bandı (TL)", "Ürün", "Adet / ay 2026", "Pay", "Ürün başına medyan adet / ay"], rows, num_cols=(1, 2, 3, 4)))
    b.append(f'<p class="note">Bütün türler birlikte, 2026\'sı ölçülen {len(measured)} ürün. Adetler tahmin.</p>')

    # 1c: type × band heat table
    head = ["Tür"] + [lab for _, _, lab in BANDS] + ["Toplam"]
    rows = []
    for t in types:
        if not any(p["mo"] is not None for p in PRODUCTS if p["type"] == t):
            continue
        vals = [sum(mo(p) for p in PRODUCTS if p["type"] == t and band_of(p["price"]) == i) for i in range(len(BANDS))]
        mx = max(vals) or 1
        cells = []
        for v in vals:
            style = f' style="background:rgba(78,110,88,{v / mx * .45:.2f})"' if v else ""
            cells.append(f'<td class="h"{style}>{num(v) if v else "–"}</td>')
        cls = ' class="us"' if t in OURS else ""
        rows.append(f"<tr{cls}><td>{E(LABEL.get(t, t))}</td>{''.join(cells)}<td class='h'><b>{num(sum(vals))}</b></td></tr>")
    b.append('<h3 id="harita">Tür × fiyat bandı haritası (adet / ay 2026, tahmin)</h3>')
    b.append('<p>Her satırda koyu hücre, o türün en çok sattığı fiyat bandı. 2026\'sı hiç ölçülemeyen türler tabloda yok.</p>')
    b.append('<div class="tbl"><table class="heat"><thead><tr>' + "".join(f'<th{" class=n" if i else ""}>{E(h)}</th>' for i, h in enumerate(head))
             + "</tr></thead><tbody>" + "".join(rows) + "</tbody></table></div>")

    # 1d: premium shelf (>= 2.000 TL)
    prem = sorted([p for p in PRODUCTS if p["price"] >= 2000], key=lambda p: (-(p["mo"] or -1), -p["ratings"]))[:20]
    rows = [[E(LABEL.get(p["type"], p["type"])), E(p["brand"]), f'<a href="{E(p["url"])}" target="_blank" rel="noopener">{E(short(p["name"]))}</a>',
             num(p["price"]), num(p["mo"]) if p["mo"] is not None else "ölçülmedi", num(p["ratings"])] for p in prem]
    b.append('<h3 id="premium">2.000 TL üstünde en çok satanlar</h3>')
    b.append(tbl(["Tür", "Marka", "Ürün", "TL", "Adet / ay 2026", "Toplam puan"], rows, num_cols=(3, 4, 5)))
    b.append('<p class="note">Premium rafta adetler küçük. Bu, yüksek fiyatta talep olduğunu gösterir ama hacmin ucuz bantta olduğunu değiştirmez.</p>')

    # 1e: listing counts (supply)
    gen = (DATA.parent / "pazar_genel.md").read_text()
    sc = U.find(U.tables(gen), "Query", "Results")
    rows = [[E(r[0]), E(r[1].replace(",", ".").replace("(cap)", "(üst sınır)"))] for r in sc[1]]
    b.append('<h3 id="arz">Arz: Trendyol\'da kaç ilan var?</h3>')
    b.append(tbl(["Arama", "Sonuç sayısı"], rows, num_cols=(1,)))
    b.append('<p class="note">Arama sonucu sayısı, 30 Aralık 2026. Kategori dışı ürünler de karışabilir; 100.000 sitenin gösterdiği üst sınır.</p>')
    return "\n".join(b)


# ---------------------------------------------------------------- 2. our five categories, from the forecast notes (no scenarios)
def our_categories():
    b = ['<h2 id="kategoriler">Bizim beş kategorimiz: rakipler ve fiyat bantları</h2>',
         '<p>Aşağıdaki tablolar kategoriye özel, daha geniş örneklemden (her kategoride 30+ ilan). Adetler tahmin. '
         'Kendi fiyat ve adet senaryolarımız yalnız <a href="hesap.html">Satış hesaplayıcı</a> sayfasında.</p>']
    for name, anchor, nth, extra in [("Termal yemek çantası", "k-yemek", 0, "Yıl ortalaması = Ekim–Aralık ÷ 1,39."),
                                     ("Ev ilaç çantası", "k-ilac", 1, "1.500 TL üstü neredeyse tamamen insülin soğutucu.")]:
        band = U.find(U.yi_t, "Bant (TL)", "İlan (örnek)", nth=nth)
        comp = U.find(U.yi_t, "Marka", "Favori / sepet", nth=nth)
        b.append(f'<h3 id="{anchor}">{name}</h3>{U.table(*band)}<p class="note">{extra} Bu tüm pazar değil.</p>')
        b.append("<h4>Rakipler</h4>" + U.table(*U.pick(comp, [0, 1, 2, 3, 5, 8])))
    for name, anchor, baby in [("Anne bebek çantası", "k-bebek", True), ("Köpek taşıma çantası", "k-kopek", False)]:
        bands = U.find(U.bk_t, "Bant (TL)", "Örneklenen ilan", nth=0 if baby else 1)
        comp = U.find(U.bk_t, "Segment", "Marka – ürün", nth=0 if baby else 1)
        b.append(f'<h3 id="{anchor}">{name}</h3>' + U.table(*U.pick(bands, [0, 1, 2, 3, 5, 6, 7])))
        b.append('<p class="note">Bant toplamı = örneklem × 1,2 / 1,5 / 2 (uzun kuyruk, varsayım). Pay yüzdeleri yargı.</p>')
        b.append("<h4>Rakipler</h4>" + U.table(*U.pick(comp, [2, 3, 4, 7, 10])))
    b.append('<h3 id="k-makyaj">Seyahat makyaj çantası</h3>' + U.table(*U.find(U.mk_t, "Bant", "Talep işareti")))
    b.append('<p class="note">İncelenen 34 ilanda ayda ~10.400 adet (tahmin): ~6.900 adet 400 TL altında, ~3.300 adet 400–800 TL.</p>')
    comp = U.find(U.mk_t, "Satıcı", "Aylık adet")
    rows = []
    for r in comp[1]:
        link = f"[{r[0]}]({U.mk_src[U.MK_URLS[r[0]]]})" if r[0] in U.MK_URLS else r[0]
        rows.append([r[1], link, r[2], r[3], r[7]])
    b.append("<h4>Rakipler</h4>" + U.table(["Marka / satıcı", "Ürün", "TL", "Puan / yorum", "Aylık adet (tahmin)"], rows))
    return "\n".join(b)


# ---------------------------------------------------------------- 3. bag pages (shown to the maker)
def caption_map():
    """stem -> Turkish caption, from the shot plan and the website's captions."""
    caps = {}
    for bag, shots in json.loads((PHOTOS / "v3/plan.json").read_text()).items():
        for s in shots:
            caps[(bag, s["id"])] = s["tr"]
    sys.path.insert(0, str(ROOT / "web/src"))
    import products as W
    for bag in W.BAGS:
        for stem, alt in (bag.get("gallery") or []):
            caps.setdefault((bag["folder"], stem), alt)
        for stem in (bag.get("compare") or ()):
            caps.setdefault((bag["folder"], stem), "İçi dolu" if "full" in stem or "dolu" in stem else "İçi boş")
        for suffix, alt in (bag.get("alts") or {}).items():
            caps.setdefault((bag["folder"], "*" + suffix), alt)
    return caps


CAPS = caption_map()
PLAN = json.loads((PHOTOS / "v3/plan.json").read_text())
CARRIER_PHOTOS = [
    ("01_zumrut_yesili_on_sol_capraz_hero", "Zümrüt, önden sol çapraz; sol kapı açık"), ("26_renk_siyah_cakil", "İkinci renk: siyah çakıl"),
    ("02_zumrut_yesili_on_sag_yuksek_capraz", "Önden sağ çapraz, kapalı"), ("03_zumrut_yesili_tam_on_cephe", "Tam ön: üstte file, altta deri, yarım ay kapak"),
    ("04_zumrut_yesili_arka_cephe_kapali", "Arka: valiz bandı, iki fermuarlı cep"), ("05_zumrut_yesili_arka_cephe_acik", "Arka cep açık"),
    ("06_zumrut_yesili_arka_sol_capraz", "Arkadan sol çapraz"), ("07_zumrut_yesili_sag_yan_profil", "Sağ yan: altta deri, üstte file"),
    ("08_zumrut_yesili_sol_yan_profil", "Sol yan: kapı kapalı"), ("09_zumrut_yesili_ustten_kapali", "Üstten, file kapalı"),
    ("10_zumrut_yesili_ustten_ic_mekan", "Üstten iç: kapitone taban, yatak yok"), ("11_zumrut_yesili_alt_taban_5_ayak", "Taban: 5 metal ayak"),
    ("12_zumrut_yesili_omuz_askisi_takili", "Omuz askısı takılı"), ("15_zumrut_yesili_makro_ic_mekan_karabina", "İç: numaralı plaka, fermuarlı cep, kapitone duvar"),
    ("16_zumrut_yesili_makro_metal_logo", "Logo yakından"), ("17_zumrut_yesili_makro_ust_donanim", "Üst donanım yakından"),
    ("18_zumrut_yesili_makro_fermuar_fitil", "Fermuar ve biye yakından"), ("19_zumrut_yesili_makro_valiz_bandi_cepler", "Valiz bandı ve arka cepler"),
    ("20_zumrut_yesili_yasam_tarzi_kafe_otel", "Kafede masada"), ("31_araba_emniyet_kemeri", "Arabada, emniyet kemeri ilmeklerinde"),
    ("32_yasam_sehir_sivava", "Şehirde elde"), ("33_yasam_kafe_poodle", "Kafede"), ("35_yasam_otel_yorkie", "Otelde, kapı açık"),
    ("36_yasam_marina_poodle", "Marinada"), ("37_yasam_kis_sivava", "Kışın şehirde"),
]


def gallery(bag_key, folder, pattern=None):
    out = HERE / "img/marka" / bag_key
    out.mkdir(parents=True, exist_ok=True)
    if bag_key == "carrier":
        items = [(PHOTOS / folder / f"{s}.png", c) for s, c in CARRIER_PHOTOS]
    else:
        order = [x["id"] for x in PLAN.get(folder, [])]
        files = sorted((PHOTOS / folder).glob(pattern or "*.png"), key=lambda f: (order.index(f.stem) if f.stem in order else 99, f.stem))
        items = []
        for f in files:
            stem = f.stem
            cap = CAPS.get((folder, stem)) or CAPS.get((folder, "*" + stem.rsplit("_", 1)[-1]))
            if cap:
                items.append((f, cap))
    figs = []
    for f, cap in items:
        if not f.exists():
            continue
        dst = out / (f.stem + ".jpg")
        if not dst.exists() or dst.stat().st_mtime < f.stat().st_mtime:
            im = Image.open(f).convert("RGB")
            im.thumbnail((1000, 1000))
            im.save(dst, quality=82, optimize=True, progressive=True)
        figs.append((f"img/marka/{bag_key}/{dst.name}", cap))
    return figs


def gal_html(figs):
    return '<div class="gal">' + "".join(f'<figure><img src="{s}" alt="{E(c)}" loading="lazy"><figcaption>{E(c)}</figcaption></figure>' for s, c in figs) + "</div>"


def kalip_body(file):
    """The pattern page's content, without its title, lead and print button, for embedding."""
    t = (HERE / file).read_text()
    body = t[t.index('<div class="wrap">') + len('<div class="wrap">'):t.index("</div>\n<svg")]
    defs = t[t.index("<svg width=\"0\""):t.index("</body>")]
    body = re.sub(r"<h1>.*?</h1>", "", body, count=1, flags=re.S)
    body = re.sub(r'<p class="lead">.*?</p>', "", body, count=1, flags=re.S)
    body = re.sub(r'<button class="print".*?</button>', "", body)
    body = body.replace("<h2", "<h3").replace("</h2>", "</h3>")
    return '<div class="kal">' + body + "</div>" + defs


def kv(rows):
    return tbl(["", ""], [[f"<b>{E(a)}</b>", b] for a, b in rows]).replace("<thead><tr><th></th><th></th></tr></thead>", "")


def packing(p, steps):
    return ("<h3>Paketin içinde</h3><ul>" + "".join(f"<li>{E(x)}</li>" for x in p["contents"]) + "</ul>"
            + "<h3>Paket nasıl hazırlanır</h3><ol>" + "".join(f"<li>{E(x)}</li>" for x in steps) + "</ol>"
            + "<h3>Paket malzemeleri (bir çanta için)</h3>" + kv(p["specs"])
            + "<h3>Paket kontrolü</h3><ul>" + "".join(f"<li>{E(x)}</li>" for x in p["checks"]) + "</ul>")


CARRIER_PACK = dict(
    contents=["Çanta", "Omuz askısı", "Logolu toz torbası"],
    specs=[("Toz torbası", "Pamuk 200 g/m², çift büzgü, tek renk \"spacehugo\" baskı. Ölçü: 70 × 85 cm düz ya da 52 × 32 × 37 cm körüklü; numunede denenir."),
           ("Balonlu naylon", "1 kat, yaklaşık 1 m²; köşeleri korur."), ("Dış poşet", "80 × 100 cm, yapışkan kapaklı, opak, 80–100 mikron."),
           ("Şişme form tutucu", "30 × 40 cm, valfli, çanta başına 2–3 adet.")],
    checks=["Çanta 50 × 30 × 35 cm, köşeleri ezik değil, fermuarlar takılmadan açılıyor.", "Numaralı plaka yerinde.", "Omuz askısı pakette.",
            "Toz torbasındaki baskı düzgün."])
CARRIER_STEPS = ["Çantanın içine 2–3 şişirilmiş form tutucu koy. Üst file ve sol kapı kapalı, fermuarlar sonuna kadar kapalı.",
                 "Omuz askısını sar, çantanın arka cebine koy.", "Çantayı logolu toz torbasına koy, büzgüsünü çek.",
                 "Köşeler ezilmesin diye torbanın üstünü bir kat balonlu naylonla sar.",
                 "Hepsini kalın, opak, yapışkan kapaklı dış poşete koy ve kapat. Kargo etiketi poşete yapıştırılır."]

COMMON = [("Malzeme", "Mat mikrofiber vegan deri. <b>Gerçek deri yok.</b>"), ("Donanım", "Fırçalanmış açık altın metal"),
          ("Fermuar", "Metal; çekecek yalnız metal. <b>Hiçbir fermuarda deri dil, ilmek ya da uç yok.</b>"), ("Kenar", "Ton sür ton biye")]
BODY = ["29 × 21 × 14 cm (en × boy × derinlik). Dik kutu, üst köşeler yumuşak yuvarlak, yanlar düz; kendi başına durur."]
CARRY = ["Üstte iki rulo sap.", "İki yanda açık altın D halka.", "Çıkarılabilir omuz askısı, açık altın döner kancalı.",
         "Üstte iki başlı metal spiral fermuar; iki yandan yaklaşık üçte iki yüksekliğe iner. Kapak arkaya açılır."]
NOTHING = "Yalnız çanta ve toz torbası. {}"

BAGS = [
    dict(key="yemek", file="canta-yemek.html", name="Orbit Lux", type="Termal yemek çantası", folder="orbit-lux", pattern="c*.png",
         kalip="kalip-yemek.html", pack=C.YEMEK,
         lead="Krem ya da siyah, gümüş termal astarlı yemek çantası. Önde büyüyebilen fermuarlı cep.",
         card=[("Ölçü", "29 × 21 × 14 cm (en × boy × derinlik), yaklaşık 8,5 L"), ("Renk", "<b>2 renk:</b> krem, siyah")] + COMMON
              + [("İç", "Gümüş yansıtıcı termal astar, dikişleri bantlı"), ("Logo", "\"spacehugo\", krem etikete kör baskı, ön cebin sağ altında")],
         spec=[("Gövde", BODY), ("Açılış ve taşıma", CARRY),
               ("Cepler", ["<b>Ön cep:</b> fermuarlı, körüklü, büyüyebilen; yaklaşık 24 × 14 cm. Körük 5 cm: boşken ~3 cm, doluyken ~5 cm öne çıkar. Üst kenarda yatay metal fermuar. Kapak yok.",
                           "<b>Kapak içi cep:</b> tek, ince krem file; kendi yatay metal fermuarıyla kapanır."]),
               ("İç", ["Gümüş termal astar. İçte başka bölme yok."])],
         included=NOTHING.format("Çatal, kaşık, yemek kabı, şişe, buz aküsü yok.")),
    dict(key="ilac", file="canta-ilac.html", name="Ev İlaç Çantası", type="Ev için ilaç çantası", folder="ilac", pattern="[0-9]*_ilac_*.png",
         kalip="kalip-ilac.html", pack=C.ILAC,
         lead="Evin ilaçları tek yerde, ayakta ve düzenli. Yemek çantasıyla aynı gövde.",
         card=[("Ölçü", "29 × 21 × 14 cm (en × boy × derinlik)"), ("Renk", "<b>2 renk:</b> adaçayı yeşili, krem")] + COMMON
              + [("İç", "Gümüş termal astar, krem süngerli çıkarılabilir bölme"), ("Logo", "\"spacehugo\", ton sür ton etikete kör baskı. Haç ya da eczane işareti yok.")],
         spec=[("Gövde", BODY), ("Açılış ve taşıma", CARRY),
               ("Cepler", ["<b>Ön cep:</b> düz yama cep, yaklaşık 24 × 13 cm. Biyeli, köşeleri yuvarlak kapak; gizli mıknatısla kapanır.",
                           "<b>Kapakta 2 fermuarlı şeffaf file cep:</b> üst üste, her biri kendi metal fermuarıyla (blister, termometre).",
                           "<b>Kapakta ince buz aküsü gözü:</b> file ceplerin altında."]),
               ("İç bölme", ["Çıkarılabilir krem süngerli bölme: 2 sıra × 4 dik göz.", "Bir gözde şurup şişesi için lastik ilmek.", "Gümüş termal astar."])],
         included=NOTHING.format("İlaç, termometre, buz aküsü yok.")),
    dict(key="makyaj", file="canta-makyaj.html", name="Seyahat Makyaj Çantası", type="İki katlı, su geçirmez", folder="makyaj", pattern="[0-9]*_makyaj_*.png",
         kalip="kalip-makyaj.html", pack=C.MAKYAJ,
         lead="İki kat, her fırçaya bir cep. Su geçirmez kumaş, silinebilir astar.",
         card=[("Ölçü", "24 × 19 × 18 cm (en × derinlik × yükseklik); alt kat 11 cm, üst kat 7 cm"), ("Renk", "<b>2 renk:</b> pudra, siyah"),
               ("Malzeme", "TPU kaplı su geçirmez polyester; astar silinebilir, su geçirmez, açık krem (PEVA)"),
               ("Donanım", "Açık altın fermuar başlıkları"), ("Fermuar", "Her katın kendi çift başlı fermuarı. <b>Fermuarlarda deri yok.</b>"),
               ("Kenar", "Ton sür ton biye")],
         spec=[("Gövde", ["İki kat üst üste; alt kat 11 cm, üst kat 7 cm.", "Sert taban: ayakta durur, çökmez."]),
               ("Açılış", ["Üst katın fermuarı kapağı arkaya açar.", "Alt katın fermuarı üst katı arkaya yatırır; üst kat menteşe gibi arkada bağlı kalır."]),
               ("Cepler", ["Üst kapakta büyük fırçalar için 6 yatay cep.", "Alt katın kapağında fırçaların dik durduğu 6 cep.", "Çıkarılabilir fermuarlı şeffaf mini kese."])],
         included=NOTHING.format("Fırça ve kozmetik yok.")),
    dict(key="bebek", file="canta-bebek.html", name="Luna Lux", type="Anne bebek sırt çantası", folder="luna-lux", pattern="c*.png",
         kalip="kalip-bebek.html", pack=C.BEBEK,
         lead="Ön paneli öne açılan, düzenli bir bebek bakım sırt çantası.",
         card=[("Ölçü", "40 × 30 × 17 cm (boy × en × derinlik; 10 cm gövde + 7 cm ön bölme)"), ("Ağırlık", "Hedef ≤ 1.150 g (numunede tartılır)"),
               ("Renk", "<b>2 renk:</b> kum, siyah")] + COMMON + [("Logo", "\"spacehugo\", küçük krem etikete kör baskı, sağ altta")],
         spec=[("Ön bölme", ["28 × 20 × 7 cm kutu cep; fermuarı üstten yanlara iner.", "2 folyo astarlı termal biberon gözü ve telefon cebi.",
                             "Powerbank kılıfı (75 × 110 mm) telefon cebinin arkasında; powerbank dahil değil."]),
               ("Dış cepler", ["Ön bölmenin üstünde 18 cm yatay fermuarlı cep.", "İki yanda açık yan cep, 10 × 15 cm, lastik ağızlı."]),
               ("Ana bölme", ["Ana fermuar üstü ve iki yanı dolaşır; ön panel öne yatar.", "Açık yulaf rengi silinebilir astar; yanlarda lastikli cepler, arkada 3 bölmeli organizer.",
                              "20 cm fermuarlı iç cep; mıknatıslı emzik cebi; mıknatıslı ıslak mendil cebi; anahtar kordonu."]),
               ("Kablo çıkışı", ["Sağ körükte gizli Ø10 mm metal kuşgözü, tabandan 270 mm. Dışta USB yuvası yok."]),
               ("Sırt ve taşıma", ["3D hava fileli dolgulu sırt, bavul koluna geçen bant.", "Dolgulu askılar: üstte klips toka, altta ayar tokası.", "Tek rulo sap; puset askıları için D halkalar."]),
               ("Taban", ["Sertleştirme levhası, 4 küçük açık altın metal ayak (Ø12)."])],
         included="<ul><li>Katlanır dolgulu alt açma pedi, 60 × 34 cm</li><li>Fermuarlı, su geçirmez kirli bez torbası, 25 × 20 cm</li>"
                  "<li>İki kısa puset askısı, açık altın kancalı</li><li>Toz torbası</li></ul>"),
    dict(key="carrier", file="canta-carrier.html", name="The Hugo Carrier", type="Köpek taşıma çantası", folder="carrier-v4",
         kalip="kalip-tasima.html", pack=None,
         lead="Altı yüzü sert, biçimini hiç kaybetmeyen köpek taşıma çantası. Sade sürüm: yatak ve hediye yok.",
         card=[("Ölçü", "50 × 30 × 35 cm (boy × derinlik × yükseklik); iç yaklaşık 48 × 28 × 33 cm"), ("Ağırlık", "Boş çanta hedefi ≤ 2 kg"),
               ("Renk", "<b>2 renk:</b> zümrüt, siyah çakıl. Astar iki renkte de bordo."),
               ("Malzeme", "Mikrofiber vegan deri; siyah çakılda çakıl dokulu. <b>Gerçek deri yok.</b>"),
               ("Donanım", "Fırçalanmış açık altın metal"), ("Fermuar", "Metal, altın renk. <b>Fermuar çekeceklerinde deri yok.</b>"), ("Kenar", "Ton sür ton biye")],
         spec=[("Kutu", ["Sert, dikdörtgen kutu: altı yüzün hepsi levhalı ve biyeli. Hiçbir fermuar bir kenarı ya da köşeyi geçmez."]),
               ("Yanlar", ["Her iki yan: altta deri, üstte file; yatay çizgiyle ayrılır.", "Yalnız sol yan kapıdır: fermuarı üç kenardan dolanır, alt kenar menteşe; kapı aşağı iner.",
                           "Kapı açıkken görünen iç duvar kapitone."]),
               ("Ön", ["Üstte file, altta deri; yarım ay biçimli kapak ve \"spacehugo\" logosu."]),
               ("Arka", ["Tamamen kapalı: dışı deri; valiz bandı, 2 emniyet kemeri ilmeği, 2 fermuarlı cep. İçi kapitone."]),
               ("Üst", ["Kendi fermuarıyla açılan file; açılınca rulo olur.", "Saplar ve omuz askısı D halkaları."]),
               ("İç ve taban", ["Kapitone bordo astar. Taban aynı kapitone astar, altında 1 cm sünger; dikili, çıkmaz. <b>Yatak yok.</b>",
                                "Numaralı plaka, fermuarlı iç cep, tasma karabinası.", "Gizli takip cihazı cebi (örneğin AirTag için)."]),
               ("Taban dışı", ["5 metal ayak."])],
         included="Yalnız çanta, omuz askısı ve toz torbası. <b>Yatak yok, hediye yok.</b>"),
]

FORBIDDEN = re.compile(r"\bTL\b|\$|fiyat|maliyet|tedarik|firma|alibaba|trendyol|teklif|hepsiburada|amazon", re.I)


def bag_page(b):
    figs = gallery(b["key"], b["folder"], b.get("pattern"))
    toc = ('<p class="sub"><a href="#gorseller">Görseller</a> · <a href="#kart">Ürün kartı</a> · <a href="#yapi">Yapı</a> · '
           '<a href="#kalip">Kalıp</a> · <a href="#paket">Paketleme</a></p>')
    body = [f"<h1>{E(b['name'])} · {E(b['type'])}</h1>", f'<p class="lead">{E(b["lead"])}</p>', toc]
    if b["key"] == "makyaj":
        body.append('<div class="box">Fotoğraflar yenileniyor; yeni seri gelince bu sayfa güncellenir. Ölçü ve yapı bu sayfadaki metne göredir.</div>')
    if b["key"] == "carrier":
        body.append('<div class="box">Eski fotoğraflarda görünen yatak, pasaport kılıfı ve tasma artık ürünün parçası değil; bu sayfada yalnız güncel fotoğraflar var.</div>')
    body.append(f'<h2 id="gorseller">Görseller ({len(figs)})</h2>' + gal_html(figs))
    body.append('<h2 id="kart">Ürün kartı</h2>' + kv(b["card"]))
    body.append('<h2 id="yapi">Yapı</h2>')
    for head, items in b["spec"]:
        body.append(f"<h3>{E(head)}</h3><ul>" + "".join(f"<li>{x}</li>" for x in items) + "</ul>")
    body.append(f'<h3>Çantayla gelenler</h3><p>{b["included"]}</p>' if not b["included"].startswith("<ul>") else f'<h3>Çantayla gelenler</h3>{b["included"]}')
    body.append(f'<h2 id="kalip">Kalıp</h2><p>Ölçüler santimetre, <b>1 cm dikiş payı dahil</b>. Kesik çizgi dikiş yeri. '
                f'Yazdırmak için: <a href="{b["kalip"]}">kalıbın tek sayfası</a>.</p>' + kalip_body(b["kalip"]))
    if b["pack"]:
        body.append('<h2 id="paket">Paketleme</h2><div class="box"><b>Kutu yok.</b> Çanta toz torbasına girer, üstü balonlu naylonla sarılır, dışı kalın plastik poşettir.</div>'
                    + packing(b["pack"]["pack"], C.pack_steps(b["pack"])))
    else:
        body.append('<h2 id="paket">Paketleme</h2><div class="box"><b>Kutu yok.</b> Çanta toz torbasına girer, üstü balonlu naylonla sarılır, dışı kalın plastik poşettir. '
                    'İçine şişme form tutucu konur; çanta biçimini korur.</div>' + packing(CARRIER_PACK, CARRIER_STEPS))
    body.append('<p class="note">Bu sayfa numune ve üretim için hazırlandı. Ölçüler ilk numunede denenir ve birlikte düzeltilir.</p>')
    html_text = "\n".join(body)
    plain = re.sub(r"<[^>]+>", " ", html_text)
    bad = sorted(set(m.group(0) for m in FORBIDDEN.finditer(plain)))
    if bad:
        sys.exit(f"{b['file']}: üreticiye gösterilecek sayfada yasak kelime: {bad}")
    page(b["file"], f"{b['name']} · {b['type']}", html_text, K.CSS + C.EXTRA_CSS)
    return len(figs)


# ---------------------------------------------------------------- 4. home page
def home():
    cards = []
    for b in BAGS:
        figs = gallery(b["key"], b["folder"], b.get("pattern"))
        img = figs[0][0] if figs else ""
        cards.append(f'<a href="{b["file"]}"><img src="{img}" alt="{E(b["name"])}" loading="lazy"><b>{E(b["name"])}</b><span>{E(b["type"])}</span></a>')
    body = ['<h1>Spacehugo</h1>',
            '<p class="lead">Spacehugo\'nun beş çantası, piyasası ve üretimi tek raporda. Çanta sayfalarında görseller, ürün kartı, kalıp ve paketleme var.</p>',
            f'<div class="bags">{"".join(cards)}</div>',
            '<p class="sub"><a href="#piyasa">Piyasa analizi</a> · <a href="#turler">Türler</a> · <a href="#bantlar">Fiyat bantları</a> · '
            '<a href="#harita">Tür × fiyat</a> · <a href="#premium">Premium raf</a> · <a href="#arz">İlan sayısı</a> · <a href="#kategoriler">Bizim kategorilerimiz</a></p>',
            market_section(), our_categories(),
            '<p class="note">Ham veri ve hesap: research_notes/Trendyol çanta satışları (yerel klasör). Eski raporlar: <a href="old.html">Old</a>.</p>']
    page("index.html", "Marka raporu", "\n".join(body))


# ---------------------------------------------------------------- 5. archive index
OLD = [("old/ana-sayfa.html", "Eski ana sayfa (Spacehugo Pets)"), ("old/konum.html", "Konumlandırma ve taşıma çantası"),
       ("old/koleksiyon.html", "5 çanta (koleksiyon)"), ("old/urun-yemek.html", "Yemek çantası kararları"), ("old/urun-ilac.html", "İlaç çantası kararları"),
       ("old/urun-bebek.html", "Bebek çantası kararları"), ("old/satis-tahmini.html", "Satış tahmini (fiyat senaryolarıyla)"),
       ("old/yeni-canta.html", "5. çanta adayları"), ("old/carrier-sade.html", "Carrier sade sürüm"), ("old/tedarikciler.html", "Tedarikçiler"),
       ("old/paketleme.html", "Paketleme (firmalarla)"), ("old/pazar.html", "Köpek taşıma çantası pazar araştırması"),
       ("old/pazar-yemek.html", "Termal yemek çantası pazarı"), ("old/pazar-ilac.html", "Ev ilaç çantası pazarı"),
       ("old/pazar-bebek.html", "Anne bebek çantası pazarı"), ("old/pazar-makyaj.html", "Seyahat makyaj çantası pazarı"),
       ("old/uretici-gorusme.html", "Üretici görüşmesi: malzeme ve maliyet"), ("old/hesap-carrier.html", "Satış hesaplayıcı (yalnız taşıma çantası)"),
       ("old/bebek-donemi.html", "Bebek çantası dönemi (2022 satış analizi, eski maliyet raporu)"), ("kalip/", "Yedi eski modelin 1:1 kalıpları")]


def old():
    body = ['<h1>Old: eski raporlar</h1>', '<p class="lead">Önceki sekmeler. Hiçbir veri silinmedi; hepsi burada, olduğu gibi.</p>',
            '<div class="box warn">Bu sayfalarda fiyat, maliyet ve firma adları var. Üreticiyle çalışırken bu sekmeyi açmayın.</div>',
            "<ul>" + "".join(f'<li><a href="{h}">{E(t)}</a></li>' for h, t in OLD) + "</ul>"]
    page("old.html", "Old", "\n".join(body))


if __name__ == "__main__":
    home()
    for b in BAGS:
        print(b["file"], "görsel", bag_page(b))
    old()
    missing = []
    for f in ["index.html", "old.html"] + [b["file"] for b in BAGS]:
        for ref in re.findall(r'(?:href|src)="([^"#]+)"', (HERE / f).read_text()):
            if not ref.startswith("http") and ref != "./" and not (HERE / ref).exists():
                missing.append((f, ref))
    print("eksik bağlantı:", missing)
