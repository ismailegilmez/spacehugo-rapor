"""Tech pack (teknik föy) per model as HTML + PDF (Chrome headless), and the index page of all patterns."""
import datetime
import html
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE / "models")]

from build import MODELS, VERSION, build_one, MARKER_EFF, WASTE   # noqa: E402
from materials import M                                             # noqa: E402
from flats_models import FLATS                                      # noqa: E402

CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
DATE = datetime.date.today().strftime("%d.%m.%Y")
e = html.escape

CSS = """
:root{--ink:#26231f;--muted:#6f675d;--line:#e2dccf;--bg:#fbf8f2;--acc:#b45309}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:15px/1.55 Jost,Arial,sans-serif}
main{max-width:1060px;margin:0 auto;padding:28px 22px 80px}
h1{font:600 34px/1.15 'Cormorant Garamond',Georgia,serif;margin:.2em 0}
h2{font:600 24px/1.2 'Cormorant Garamond',Georgia,serif;margin:1.8em 0 .5em;border-bottom:1px solid var(--line);padding-bottom:.25em}
h3{font-size:16px;margin:1.2em 0 .4em}
.kicker{color:var(--muted);font-size:13px;letter-spacing:.04em}
table{border-collapse:collapse;width:100%;font-size:13.5px;background:#fff}
th,td{border:1px solid var(--line);padding:6px 8px;text-align:left;vertical-align:top}
th{background:#f3eee4;font-weight:600}
td.n{text-align:right;white-space:nowrap}
.box{background:#fff;border:1px solid var(--line);border-left:4px solid var(--acc);padding:12px 16px;margin:14px 0}
.flats{display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:12px}
.flat{margin:0;background:#fff;border:1px solid var(--line);padding:6px}
.flat svg{width:100%;height:auto;display:block}
figcaption{font-size:12px;color:var(--muted);text-align:center}
.thumbs{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:10px}
.thumbs figure{margin:0;background:#fff;border:1px solid var(--line);padding:6px}
.thumbs img{width:100%;height:120px;object-fit:contain}
.files a{display:inline-block;margin:4px 8px 4px 0;padding:7px 12px;border:1px solid var(--ink);border-radius:3px;
  color:var(--ink);text-decoration:none;font-size:14px}
.files a:hover{background:var(--ink);color:#fff}
ol li,ul li{margin:.25em 0}
.ok{color:#15803d}.bad{color:#b91c1c}
nav.top a{color:var(--muted);font-size:13px;margin-right:12px}
@media print{body{background:#fff;font-size:11.5px}main{padding:0;max-width:none}.files,nav.top{display:none}
  h2,h3{break-after:avoid}table,figure,.box{break-inside:avoid}.thumbs img{height:90px}}
@page{size:A4;margin:14mm 12mm}
"""

STITCH = [
    ("Gövde ve panel dikişleri (301 düz dikiş)", "Tex 80 polyester (Coats Epic, etiket no 40)", "3–4 mm (cm'de ~3 dikiş)",
     "Nm 100–110 (öneri)"),
    ("Fermuar dikişi", "Tex 80 polyester", "3–4 mm", "Nm 100"),
    ("Astar", "Tex 60 polyester (etiket no 50)", "3 mm", "Nm 90"),
    ("Sap, askı, D halka bağlantıları", "Tex 80 bağlı naylon (Nylbond)", "3–4 mm + punteriz", "Nm 110"),
    ("Vegan deri görünür çıkma dikişi", "Tex 80 polyester, renge uygun", "3–3,5 mm", "Deri iğnesi Nm 100 (öneri)"),
]
QC = [
    ("Örnekleme", "AQL 2,5 büyük kusur / 4,0 küçük kusur; kritik kusur kabul edilmez (ISO 2859-1)"),
    ("Askı bağlantısı çekme", "En az 365 N (KS 2660:2023, sırt çantası standardı; Türk standardı bulunamadı)"),
    ("Sap bağlantısı çekme", "En az 305 N (KS 2660:2023)"),
    ("Fermuar", "Çekecek bağlantısı 200 N, yanal 250 N (KS 2660/EAS 223); 500 açma-kapama (tedarikçi kuralı)"),
    ("Sürtme haslığı", "Kuru 3–4, yaş 4 (KS 2660)"),
    ("Su geçirmezlik", "Dış kumaş en az 150 cm su sütunu (ISO 811, KS 2660)"),
    ("Kimyasal", "REACH uyumu; azo boyar madde, ftalat (< %0,1), formaldehit, ağır metal ve DMF testleri; "
                 "her malzeme partisi için tedarikçi test raporu istenir"),
    ("Vegan deri dayanımı", "Soyulma ve çatlama: 20.000 çevrim esneme (öneri; tedarikçi test raporu); kenar boyası "
                            "çatlamamalı"),
    ("Metal donanım", "Kaplama aşınması ve nikel salımı testi; açık altın tonu partiden partiye aynı (renk numunesi "
                      "onaylı)"),
    ("Ölçü", "Ölçü tablosundaki toleranslar; çelik cetvelle, düz zeminde, kırışık açılarak"),
]
FOOD = ("Gıda teması (Orbit, Orbit Lux ve termal cepler)", "Gıdaya değen astar için AB 10/2011 ve Türk Gıda Kodeksi "
        "2019/44 uygunluk beyanı ve göç testi raporu tedarikçiden istenir")


def section_table(head, rows):
    h = "".join(f"<th>{e(x)}</th>" for x in head)
    body = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f"<table><thead><tr>{h}</tr></thead><tbody>{body}</tbody></table>"


def fmt_mm(v):
    return f"{v:.0f}"


def techpack(meta, d):
    mid = meta["id"]
    views, calls = FLATS[mid]()
    pieces = d["pieces"]
    rows = []
    for pc in pieces:
        x0, y0, x1, y1 = pc.cut_bbox()
        cuts = ", ".join(f"{M[m]['short']} × {q}" for m, q in pc.cuts)
        sas = sorted({pc.sa(t) for t in set(pc.outline.tags)})
        rows.append([f"<b>{pc.code}</b>", e(pc.name), e(cuts), f"{x1 - x0:.0f} × {y1 - y0:.0f}",
                     "/".join(f"{s:g}" for s in sas), e(pc.note)])
    thumbs = "".join(f'<figure><img src="parca-{pc.code}.svg" alt="{e(pc.code)}"><figcaption>{e(pc.code)} · '
                     f'{e(pc.name)}</figcaption></figure>' for pc in pieces)
    mats = sorted({m for pc in pieces for m, q in pc.cuts})
    cons = {c["material"]: c for c in d["consumption"]}
    bom = [[e(M[m]["short"]), e(M[m]["spec"]), f'{cons[m]["amount"]:.2f} {cons[m]["unit"]}'] for m in mats]
    strips = [[e(s["name"]), e(s["material"]), e(s["size"]), str(s["qty"]), e(s["note"])] for s in d["strips"]]
    hw = [[e(h["name"]), e(h["spec"]), str(h["qty"]), e(h["note"])] for h in d["hardware"]]
    pom = [[e(str(a)), e(str(b)), (f"± {c}" if isinstance(c, (int, float)) else e(str(c)))] for a, b, c in d["pom"]]
    seams = [[e(l), f"{a:.1f}", f"{b:.1f}", '<span class="ok">uyuyor</span>' if abs(a - b - x) <= 0.5 else
              '<span class="bad">uymuyor</span>'] for l, a, b, x in d["seams"].rows]
    qc = QC + ([FOOD] if mid.startswith("orbit") or mid in ("luna", "luna-lux", "nova", "atlas") else [])
    seq = "".join(f"<li>{e(s)}</li>" for s in d["sequence"])
    ass = "".join(f"<li>{e(s)}</li>" for s in d["assumptions"])
    callist = "".join(f"<li value='{n}'>{e(t)}</li>" for n, t in calls)
    W, H = d["sheet"]
    page = f"""<!doctype html><html lang="tr"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow">
<title>Spacehugo · {e(meta['name'])} · Teknik föy v{VERSION}</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@500;600&family=Jost:wght@400;500;600&display=swap">
<style>{CSS}</style></head><body><main>
<nav class="top"><a href="../">← Bütün kalıplar</a><a href="../../">Ana rapor</a></nav>
<div class="kicker">SPACEHUGO · TEKNİK FÖY v{VERSION} · {DATE} · İLK NUMUNE İÇİN</div>
<h1>{e(meta['name'])} <span style="font-size:.55em;color:var(--muted)">(eski adı: {e(meta['old'])})</span></h1>
<p>{e(meta['type'])} · bitmiş ölçü {e(meta['size'])} mm (yükseklik × genişlik × derinlik) · renkler: {e(meta['colours'])}</p>
<div class="files"><a href="kalip-plotter.pdf">Kalıp, tam boy PDF (plotter)</a><a href="kalip-a4.pdf">Kalıp, A4 parçalı PDF ({d['a4_pages']} sayfa)</a>
<a href="kalip.dxf">Kalıp, CAD (DXF)</a><a href="kalip.svg">Kalıp, SVG</a><a href="teknik-foy.pdf">Bu föy, PDF</a></div>

<div class="box"><b>Önce okuyun.</b> Bütün ölçüler milimetredir. Kalıplarda <b>10 mm dikiş payı dahildir</b> (biyeli
kenarlarda ve dolgu/levha parçalarında dikiş payı yoktur, parça üstünde yazar). Kalıplar dikiş çizgisi üzerinden
çizildi; birleşen her dikişin boyu yazılımla karşılaştırıldı (aşağıda). Fotoğrafta görünmeyen ayrıntılar öneridir ve
ilk numunede kontrol edilir: listesi en sonda. Plotter kâğıdı {W / 10:.0f} × {H / 10:.0f} cm.</div>

<div class="box"><b>Spacehugo imzası (v2, bütün modellerde).</b> Tek renk gövde; bütün metaller fırçalanmış açık
altın (mat); YKK metal dişli fermuarlar ve "spacehugo" gravürlü çekecekler (deri kuyruklu); dışarıda kontrast
biye yok, biyeler gövde renginde; deri detaylarda kenar boyası ve 3,5 mm ton sür ton çıkma dikişi; içte açık yulaf
rengi silinebilir imza astar, iç dikiş payları astar renginde biyeyle temiz; tabanda 4 metal ayak; cırt yerine
gizli mıknatıs; toz torbası ve hediye kutusuyla teslim. Gerekçeler: rakip ve lüks marka araştırması
(research/premium).</div>

{FAMILY if 'Köpek' not in meta['type'] else PETBOX}

<h2>1. Teknik çizim</h2>
<div class="flats">{''.join(views)}</div>
<ol>{callist}</ol>

<h2>2. Ölçü tablosu</h2>
{section_table(['Ölçü noktası', 'Değer (mm)', 'Tolerans (mm)'], pom)}
<p class="kicker">Tolerans önerisi: gövde ±5 mm, cepler ±3 mm, askılar ±10 mm. Kaynak bulunamadı; KS 2660 %1 der (40 cm'de ±4 mm).</p>

<h2>3. Kesim föyü (kalıp parçaları)</h2>
{section_table(['Kod', 'Parça', 'Malzeme × adet (bir çanta)', 'Kesim ölçüsü (mm)', 'Dikiş payı (mm)', 'Not'], rows)}
<div class="thumbs" style="margin-top:12px">{thumbs}</div>

<h3>Şerit, kolon, biye ve lastik kesimleri (kalıpsız, ölçüyle kesilir)</h3>
{section_table(['Parça', 'Malzeme', 'Kesim ölçüsü', 'Adet', 'Not'], strips)}

<h2>4. Malzeme listesi ve sarfiyat</h2>
{section_table(['Malzeme', 'Şartname', 'Bir çanta için sarfiyat'], bom)}
<p class="kicker">Sarfiyat = parça alanları (dikiş payı dahil) ÷ pastal verimi %{MARKER_EFF * 100:.0f} ÷ kumaş eni, + %{WASTE * 100:.0f} fire.
%{MARKER_EFF * 100:.0f} verim bir planlama varsayımıdır; gerçek değer atölyenin pastalından çıkar.</p>

<h2>5. Aksesuar listesi</h2>
{section_table(['Aksesuar', 'Şartname', 'Adet', 'Not'], hw)}
<h3>Seçenekler: logo ve fermuar çekeceği (maliyete göre, ucuzdan pahalıya)</h3>
{section_table(['Konu', 'Kod', 'Seçenek', 'Şartname', 'Maliyet', 'Nerede'], [[e(o["feature"]), e(o["code"]), e(o["name"]), e(o["spec"]), e(o["cost"]), e(o["where"])] for o in d.get("options", [])])}
<p class="kicker">Siparişte her renk için bir logo kodu (L1/L2/L3) ve bir çekecek kodu (Z1/Z2) yazılır. Fiyatlar tedarikçi
tekliflerinden gelecek; burada yalnız sıralama var.</p>

<h2>6. Dikiş sırası</h2>
<ol>{seq}</ol>

<h2>7. Dikiş ve iplik şartnamesi</h2>
{section_table(['Dikiş', 'İplik', 'Dikiş boyu', 'İğne'], [[e(a), e(b), e(c), e(x)] for a, b, c, x in STITCH])}
<p>Punteriz: sap, askı, D halka ve tabla bağlantılarının hepsinde; en az 19 mm boy ve 42 batış (ABD ordu çanta
şartnamesi). Askı üst ve alt bağlantısında iki punteriz ya da kutu-çarpı dikiş. Kaynaklar: Coats sırt çantası iplik
rehberi, KS 2660:2023. "Etiket no" ile Tex arasındaki dönüşümü iplik tedarikçisine teyit ettirin.</p>

<h2>8. Kalite ve testler</h2>
{section_table(['Konu', 'Şart'], [[e(a), e(b)] for a, b in qc])}

<h2>9. Etiket ve paketleme</h2>
<ul><li>Marka etiketi: aksesuar listesindeki yerde; dört kenardan dikili.</li>
<li>Bakım ve içerik etiketi: Türkçe; malzeme yüzdeleri, bakım sembolleri (elde ya da silerek temizleme önerilir), yasal üretici/ithalatçı bilgisi.</li>
<li>Her renk için ayrı barkod (GS1); barkod etiketi poşet üstünde.</li>
<li>İçine şekil kâğıdı (asitsiz ipek kâğıt).</li></ul>
<h3>Spacehugo kutu açılışı</h3>
<ul>{''.join(f"<li>{e(x)}</li>" for x in d.get("packaging", []))}</ul>

<h2>10. Dikiş boyu kontrolü (yazılım)</h2>
{section_table(['Birleşen dikişler', 'A (mm)', 'B (mm)', 'Sonuç'], seams)}

<h2>11. İlk numunede kontrol edilecekler</h2>
<ol>{ass}<li>Dikiş payı 10 mm atölyenin alışkanlığına uyuyor mu? Farklıysa söyleyin, kalıplar yeni payla birkaç dakikada yeniden çıkar.</li>
<li>Köşelerde ve kavislerde körük oturuşu; gerekirse kavis yarıçapı ayarlanır.</li>
<li>Bütün parçalar önce Amerikan bezi ya da kâğıtla (mulaj) denenir, sonra asıl malzemeyle kesilir.</li></ol>
</main></body></html>"""
    out = HERE / mid
    (out / "index.html").write_text(page)
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                    f"--print-to-pdf={out / 'teknik-foy.pdf'}", (out / "index.html").as_uri()],
                   check=True, capture_output=True, timeout=120)


FAMILY = """<div class="box"><b>Aile özellikleri (v2.1, bütün modellerde).</b> Bavul koluna geçen arka bant; puset askıları;
termal (folyolu) biberon bölmesi; biberonlardan ayrı, içi silinebilir emzik cebi; kirli bezler için içi su geçirmez,
fermuarlı, çıkarılabilir torba; telefon cebinin arkasında manyetik kablosuz powerbank için şarj cebi. Logo ve
fermuar çekeceği maliyete göre seçilir (bölüm 5'in altındaki seçenek tablosu).</div>"""
PETBOX = """<div class="box"><b>Spacehugo Pets (v2.3).</b> Doktor çantası formu, <b>ikiz kapaklar</b>: her açılışta bir file, bir
deri kapak; ayrı ayrı ya da birlikte kullanılır. <b>Yan:</b> file kapı (üstten iki yana fermuar, alt bant menteşe, rampa gibi
yere iner) + üstünde kapitone yalıtımlı <b>deri perde kapı</b> (üstten sarkar, mıknatısla oturur; yukarı sarılıp kayışla tam ya da
yarı açık durur). <b>Üst:</b> tek oval açıklıkta <b>kelebek kapaklar</b>: file kapak arka kenardan, deri kapak ön kenardan açılır;
deri kapak iki katlanır kolla <b>güneş tentesi</b> olur. <b>Kış yuvası:</b> çıkarılabilir termal iç duvar, peluş battaniye kapağı,
yastık altında iklim pedi cebi (yazın serinletici jel, kışın yalıtım pedi). Arka uçtaki file pencere hiç örtülmez. Ayrıca
çıkarılabilir taban levhası, yıkanan peluş yastık, iç emniyet kordonu, kilitlenen fermuar çekecekleri. Havayolu ölçüleri
ölçü tablosunda; numune doluyken ölçülür ve tartılır.</div>"""

def index(results):
    rows = []
    for meta, d in results:
        rows.append([f'<a href="{meta["id"]}/"><b>{e(meta["name"])}</b></a>', e(meta["old"]), e(meta["type"]),
                     e(meta["size"]), str(len(d["pieces"])), str(d["a4_pages"]),
                     f'<a href="{meta["id"]}/teknik-foy.pdf">föy</a> · <a href="{meta["id"]}/kalip-plotter.pdf">plotter</a> · '
                     f'<a href="{meta["id"]}/kalip-a4.pdf">A4</a> · <a href="{meta["id"]}/kalip.dxf">DXF</a>'])
    page = f"""<!doctype html><html lang="tr"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow">
<title>Spacehugo · Kalıplar ve teknik föyler</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@500;600&family=Jost:wght@400;500;600&display=swap">
<style>{CSS}</style></head><body><main>
<nav class="top"><a href="../">← Ana rapor</a></nav>
<div class="kicker">SPACEHUGO · KALIPLAR v{VERSION} · {DATE}</div>
<h1>Kalıplar ve teknik föyler</h1>
<p>Dokuz modelin (yedi çanta + iki Spacehugo Pets) 1:1 kalıpları, CAD dosyaları ve atölyeye verilecek teknik föyleri. Her modelin sayfasında teknik
çizim, ölçü tablosu, kesim föyü, malzeme ve aksesuar listesi, dikiş sırası, kalite şartları ve ilk numunede kontrol
edilecekler var.</p>
{section_table(['Model', 'Eski adı', 'Tip', 'Ölçü (mm)', 'Kalıp parçası', 'A4 sayfa', 'Dosyalar'], rows)}

<h2>Atölyeye ne götürülür</h2>
<ol><li>Modelin teknik föyü (PDF, basılı).</li>
<li>Tam boy kalıp: <b>plotter PDF</b>, bir matbaa ya da kopya merkezinde 91 cm rulo kâğıda %100 basılır.
Atölye CAD kullanıyorsa (Gerber, Lectra, Optitex) <b>DXF</b> dosyası doğrudan açılır.</li>
<li>Elinizdeki eski numune (varsa) ve malzeme/aksesuar örnekleri.</li>
<li>Gizlilik sözleşmesi ve kalıp mülkiyeti maddesi: kalıp ve tasarım sizindir, başka firmaya üretilmez.</li></ol>

<h2>Kalıp nasıl basılır ve okunur</h2>
<ul><li><b>Plotter PDF:</b> yazdırma ayarında "gerçek boyut / %100". Sayfanın altındaki 10 × 10 cm kareyi cetvelle ölçün.</li>
<li><b>A4 PDF:</b> evde basmak için. İlk sayfadaki haritaya göre sayfaları birleştirin; her sayfadaki 5 cm çizgiyi ölçün.
Önce Orbit'i deneyin (16 sayfa): kâğıttan kesip bantlayarak çantanın şeklini görebilirsiniz.</li>
<li><b>Çizgiler:</b> düz siyah = kesim çizgisi; kesik gri = dikiş çizgisi (dikiş payı 10 mm); kenardaki kısa çizgi = çıt
(eşleşen parçalarda aynı yerde); mavi çift ok = düz boy ipliği; turuncu kesik = cep, etiket, sap gibi yerleşimler.</li>
<li><b>Kod:</b> parça kodu ve "Dış kumaş × 1, Astar × 1" aynı kalıptan hangi malzemeden kaç parça kesileceğini söyler.</li></ul>

<h2>Atölye toplantısında sorulacaklar</h2>
<ol><li>Dikiş payı 10 mm uygun mu? (Değişirse kalıp yeniden çıkarılır.)</li>
<li>Kalıbı DXF olarak mı, kâğıt ya da karton kalıp olarak mı istiyorsunuz?</li>
<li>Prototip (Amerikan bezi/kâğıt mulaj) ve ilk numune ücreti ve süresi.</li>
<li>Malzeme ve aksesuarı kim alacak (hammaddeli / hammaddesiz fason)?</li>
<li>Askı ve sap çekme testi ile fermuar dayanımını nasıl kontrol ediyorsunuz?</li>
<li>Minimum sipariş, renk başına adet, termin, fire oranı.</li></ol>

<h2>Elinizdeki çantaları ölçme formu</h2>
<p>Eski Poadas numuneleri elinizdeyse bu ölçüleri alıp gönderin; kalıplar ölçüye göre birkaç dakikada güncellenir.
Ölçüyü çelik cetvelle, çanta boşken, düz zeminde ve kırışıkları açarak alın.</p>
{section_table(['Model', 'Yükseklik', 'Genişlik (alt)', 'Derinlik (taban)', 'Üst köşe kavisi (yaklaşık)', 'Fermuarın indiği yer (tabandan)', 'Cep ölçüleri'],
               [[e(m['name']), '', '', '', '', '', ''] for m, _ in results])}

<h2>Bu kalıplar nasıl hazırlandı</h2>
<p>Bitmiş ölçüler 2022 kataloğundan ve ürün ilanlarından, yapı (hangi parçalar olduğu) ürün fotoğraflarından alındı.
Kalıp kuralları çanta kalıpçılığı kaynaklarından derlendi: körük boyu panel çevresinden hesaplanır, fermuar körüğü iki
yarımdır, dolgu parçaları dikiş çizgisi boyundadır, taban levhası bitmiş tabandan 12 mm küçüktür, kendinden astarlı cep
iki kat yüksekliktedir, fermuar boyu dikiş boyu + 40 mm'dir. CAD dosyası ASTM/AAMA katmanlarıyla yazıldı (1 kesim,
14 dikiş, 4 çıt, 7 düz boy, 8 iç çizgi, 13 delik, 15 yazı). Fotoğrafta görünmeyen her ayrıntı föyde "ilk numunede
kontrol" listesinde yazılı.</p>
</main></body></html>"""
    (HERE / "index.html").write_text(page)


if __name__ == "__main__":
    results = []
    for meta in MODELS:
        d = build_one(meta)
        techpack(meta, d)
        results.append((meta, d))
        print("föy", meta["id"])
    index(results)
