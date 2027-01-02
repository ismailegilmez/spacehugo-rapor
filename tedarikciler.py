"""Builds tedarikciler.html: short action tables on top, full research lists (research/suppliers/*.md) in folded sections."""
import sys as _sys
_sys.exit("Arşiv: bu betiğin sayfası old/ altında donduruldu. Yeni rapor: python3 marka_build.py")
import html, re
from pathlib import Path

HERE = Path(__file__).parent
SRC = HERE / "research" / "suppliers"


def inline(t):
    t = html.escape(t, quote=False)
    t = re.sub(r"\[([^\]]+)\]\((https?://[^)\s]+)\)", r'<a href="\2" target="_blank" rel="noopener">\1</a>', t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t)
    t = re.sub(r"`([^`]+)`", r"\1", t)
    return t


def md_to_html(md):
    out, lines, i = [], md.splitlines(), 0
    while i < len(lines):
        ln = lines[i].rstrip()
        if ln.startswith("# "):
            i += 1
            continue
        if ln.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")])
                i += 1
            head, body = rows[0], [r for r in rows[2:]]
            out.append('<div class="tbl"><table><thead><tr>' + "".join(f"<th>{inline(c)}</th>" for c in head) + "</tr></thead><tbody>"
                       + "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in body) + "</tbody></table></div>")
            continue
        if ln.startswith("### "):
            out.append(f"<h4>{inline(ln[4:])}</h4>")
        elif ln.startswith("## "):
            out.append(f"<h3>{inline(ln[3:])}</h3>")
        elif re.match(r"^(- |\d+\. )", ln):
            items = []
            while i < len(lines) and re.match(r"^(- |\d+\. )", lines[i]):
                items.append(re.sub(r"^(- |\d+\. )", "", lines[i]))
                i += 1
            out.append("<ul>" + "".join(f"<li>{inline(x)}</li>" for x in items) + "</ul>")
            continue
        elif ln:
            out.append(f"<p>{inline(ln)}</p>")
        i += 1
    return "\n".join(out)


def full(name, title):
    md = (SRC / name).read_text()
    return f'<details><summary>{title}: tam liste ve ayrıntılar</summary>\n{md_to_html(md)}\n</details>'


NAV = ('<nav class="toc" aria-label="Bölümler"><a href="./">Spacehugo Pets</a><a href="konum.html">Konumlandırma ve taşıma çantası</a>'
       '<a href="koleksiyon.html">5 çanta</a><a href="urun-yemek.html">Yemek</a><a href="urun-ilac.html">İlaç</a><a href="urun-bebek.html">Bebek</a><a href="satis-tahmini.html">Satış tahmini</a><a href="yeni-canta.html">5. çanta adayları</a><a href="carrier-sade.html">Carrier sade</a><a href="kalip-tasima.html">Basit kalıp</a><a href="tedarikciler.html" aria-current="page">Tedarikçiler</a><a href="paketleme.html">Paketleme</a>'
       '<a href="pazar.html">Pazar araştırması</a><a href="hesap.html">Satış hesaplayıcı</a><a class="site" href="https://ismailegilmez.github.io/spacehugo/" target="_blank" rel="noopener">Website ↗</a><a href="old.html">Old</a></nav>')

TOP = """
<h2>Önce bunları ara</h2>
<p class="note">Telefonlar 28 Aralık'ta firmaların kendi sitesinde görüldü.</p>
<div class="tbl"><table><thead><tr><th>Ne için</th><th>Firma</th><th>Yer</th><th>Telefon</th><th>Neden</th></tr></thead><tbody>
<tr><td>Çanta üretimi</td><td><b>Sevecen Çanta</b></td><td>Ankara, İvedik OSB</td><td>0544 425 78 22</td><td>Ölçüye özel, sert koruyucu çanta yapıyor</td></tr>
<tr><td>Çanta üretimi</td><td><b>Granit Deri</b></td><td>Ankara, Ulus</td><td>0312 311 66 06</td><td>Suni deri işçiliği, özel imalat</td></tr>
<tr><td>Çanta üretimi</td><td><b>PromosyonÇantam</b></td><td>Ankara, Ulus</td><td>0553 324 35 86</td><td>Fason yapıyor, 1 adet numune</td></tr>
<tr><td>Çanta üretimi (yedek)</td><td><b>Petcraft</b></td><td>İstanbul</td><td>sitesinden</td><td>Pet taşıma çantası, başka markaya üretim</td></tr>
<tr><td>Fermuar</td><td><b>YKK Türkiye</b></td><td>İstanbul</td><td>0212 314 79 00</td><td>Excella #5 altın için bayi ve fiyat sor</td></tr>
<tr><td>Fermuar (yerli)</td><td><b>EMR Fermuar</b></td><td>İstanbul, Esenyurt</td><td>0212 886 69 70</td><td>Kendi kaplaması var, yerli numune</td></tr>
<tr><td>Aksesuar</td><td><b>Algül (cantamalzemecisi)</b></td><td>Ankara, Ulus</td><td>0312 311 96 70</td><td>Fermuar, kanca, D halka, ayak; altın tonlu, az adet</td></tr>
<tr><td>Logo</td><td><b>İstanbul Metal Aksesuar</b></td><td>İstanbul, Güngören</td><td>0542 388 66 18</td><td>Çanta logosu: zamak, pirinç, çelik, altın</td></tr>
<tr><td>Logo</td><td><b>Ankara Etiket (Damla Reklam)</b></td><td>Ankara, İvedik OSB</td><td>0312 385 92 25</td><td>Zamak logo, altın kaplama</td></tr>
<tr><td>Logo</td><td><b>Ostim Etiket</b></td><td>Ankara, Macunköy</td><td>0545 168 45 45</td><td>Zamak logo; en az 500, tekrar 200</td></tr>
<tr><td>Numaralı plaka</td><td><b>Poz Etiket</b></td><td>Ankara, İvedik OSB</td><td>0544 211 19 75</td><td>Tek tek lazerle seri numara</td></tr>
<tr><td>Süet mikrofiber</td><td><b>Deniz Deri</b></td><td>İstanbul, Zeytinburnu</td><td>0532 328 05 73</td><td>Japon menşeli mikrofiber süet</td></tr>
<tr><td>Mikrofiber vegan deri</td><td><b>Wandao</b> / <b>Kemikle</b></td><td>Çin</td><td>sitesinden</td><td>Stoktan 1 m / en az 10 m numune</td></tr>
<tr><td>Süet, kapitone, levha</td><td><b>Diriliş Tekstil</b></td><td>Ankara, İvedik</td><td>0312 395 41 33</td><td>Süet, suni deri, kapitone</td></tr>
<tr><td>Kenar boyası</td><td><b>Rota Kimya</b></td><td>İstanbul, İkitelli</td><td>0212 549 44 20</td><td>Her renk, 1 kg</td></tr>
<tr><td>Yapıştırıcı</td><td><b>Bleda Trade</b></td><td>İstanbul, Merter</td><td>0212 643 19 07</td><td>Su bazlı, solventsiz</td></tr>
</tbody></table></div>

<h2>En kalitelisi hangisi</h2>
<div class="tbl"><table><thead><tr><th>Parça</th><th>Seçim</th><th>Not</th></tr></thead><tbody>
<tr><td>Fermuar</td><td><b>YKK Excella #5, altın</b></td><td>Daha üstü Riri ve Lampo; Türkiye temsilcisi yok, merkezden sorulur.</td></tr>
<tr><td>Yük taşıyan metal (kanca, D halka, sap halkası, ayak)</td><td><b>Dolu pirinç ya da paslanmaz + PVD altın</b></td><td>Zamak olmaz; köpeğin ağırlığını taşıyor.</td></tr>
<tr><td>Süs metali</td><td><b>Zamak + altın kaplama + lak</b></td><td>Yeterli.</td></tr>
<tr><td>Vegan deri</td><td><b>Mikrofiber tabanlı PU, 1,0–1,2 mm</b></td><td>PVC ve sıradan PU değil. Sor: Martindale ≥ 50.000, hidroliz testi.</td></tr>
<tr><td>Süet</td><td><b>Ultrasuede HP ya da Alcantara</b></td><td>"Alkantara" diye satılan %100 polyester kumaş bunlar değil.</td></tr>
<tr><td>Logo</td><td><b>Pirinç, vidalı, PVD altın</b></td><td>Zamak numunesiyle karşılaştır. İnce harfler için arka plaka gerekebilir.</td></tr>
<tr><td>Numaralı plaka</td><td><b>Lazer kesim pirinç/çelik + PVD</b></td><td>Kalıp gerekmez; numara lazerle.</td></tr>
<tr><td>Sert levha</td><td><b>PP levha 1,5–2 mm, taban 3 mm</b></td><td>Prototiple dene.</td></tr>
</tbody></table></div>

<div class="box warn"><b>Bilinmesi gerekenler:</b> Ankara'da sert, lüks pet çantası yaptığı kanıtlı firma bulunamadı; numune şart. Çin mikrofiberine anti-damping vergisi var (1,9 $/kg). Hiçbir firma fiyatı sitede yazmıyor; fiyat teklifle öğrenilir.</div>
"""

page = f"""<!DOCTYPE html>
<html lang="tr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>Spacehugo Pets · Tedarikçiler</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@500;600&family=Jost:wght@400;500;600&display=swap">
<link rel="stylesheet" href="style.css">
<style>
.wrap{{max-width:1200px}}
.toc a[aria-current]{{color:var(--ink);font-weight:500}}.toc .site{{margin-left:auto;color:var(--ink)}}
details{{border:1px solid var(--stone);background:#fff;margin:12px 0;padding:0 18px}}
details[open]{{padding-bottom:12px}}
summary{{cursor:pointer;padding:14px 0;font-weight:500}}
details .tbl td,details .tbl th{{font-size:13px}}
</style>
</head>
<body>
{NAV}
<div class="wrap">
<h1>Tedarikçiler</h1>
<p class="lead">Kime yaptırılır, nereden alınır. Önce üstteki iki tablo yeter.</p>
{TOP}
<h2>Tam listeler</h2>
{full("ankara-canta-imalatcilari.md", "Ankara çanta imalatçıları (89)")}
{full("fermuar-aksesuar.md", "Fermuar ve aksesuar (39)")}
{full("malzemeler.md", "Vegan deri ve diğer malzemeler")}
{full("logo-plaka.md", "Zamak logo ve numaralı plaka (33)")}
</div>
</body>
</html>
"""
(HERE / "tedarikciler.html").write_text(page)
print("ok", len(page))
