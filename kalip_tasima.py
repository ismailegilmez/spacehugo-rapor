"""Builds kalip-tasima.html: a very simple cutting pattern for the Spacehugo Pets carrier
(outside 50 x 30 x 35 cm: length x depth x height). Every piece is a rectangle the craftsman draws with a ruler and chalk;
no printing at 1:1 is needed. Run: python3 kalip_tasima.py"""
import pathlib, html
R = pathlib.Path(__file__).resolve().parent
E = html.escape
S = 6  # px per cm in the drawings

MAT = {  # name, fill, stroke
    "deri": ("Dış deri (mikrofiber vegan deri ya da süet görünümlü mikrofiber)", "#CFE0D4", "#2F5D45"),
    "file": ("File (kare gözlü, sağlam evcil hayvan filesi)", "url(#mesh)", "#555"),
    "astar": ("Astar (kapitone; rengi çantaya göre, zümrütte bordo)", "#E9C9CD", "#7A2E3A"),
    "levha": ("Sert levha (2 mm PP plaka)", "#D5E3F2", "#3B6A9A"),
    "yatak": ("Yatak kumaşı (kapitone krem)", "#F4EFE6", "#8B7D66"),
}

NAV = ('<nav class="toc" aria-label="Bölümler"><a href="./">Spacehugo Pets</a><a href="konum.html">Konumlandırma ve taşıma çantası</a>'
       '<a href="koleksiyon.html">5 çanta</a><a href="urun-yemek.html">Yemek</a><a href="urun-ilac.html">İlaç</a><a href="urun-bebek.html">Bebek</a><a href="satis-tahmini.html">Satış tahmini</a><a href="yeni-canta.html">5. çanta adayları</a><a href="carrier-sade.html">Carrier sade</a><a href="kalip-tasima.html" aria-current="page">Basit kalıp</a><a href="tedarikciler.html">Tedarikçiler</a><a href="paketleme.html">Paketleme</a><a href="pazar.html">Pazar araştırması</a><a href="hesap.html">Satış hesaplayıcı</a>'
       '<a class="site" href="https://ismailegilmez.github.io/spacehugo/" target="_blank" rel="noopener">Website ↗</a><a href="old.html">Old</a></nav>')


def dim_h(x1, x2, y, label):
    return (f'<line x1="{x1}" y1="{y}" x2="{x2}" y2="{y}" class="dm" marker-start="url(#a)" marker-end="url(#a)"/>'
            f'<text x="{(x1 + x2) / 2}" y="{y - 8}" class="dt">{label} cm</text>')


def dim_v(x, y1, y2, label):
    cx, cy = x - 10, (y1 + y2) / 2
    return (f'<line x1="{x}" y1="{y1}" x2="{x}" y2="{y2}" class="dm" marker-start="url(#a)" marker-end="url(#a)"/>'
            f'<text x="{cx}" y="{cy}" class="dt" transform="rotate(-90 {cx} {cy})">{label} cm</text>')


def piece(w, h, mat, extra="", allowance=True, round_r=0):
    """Draws a w x h cm cut rectangle. extra: SVG drawn in cm coordinates (scaled inside a group)."""
    pad_l, pad_t, pad_r, pad_b = 56, 44, 20, 20
    W, H = w * S, h * S
    _, fill, stroke = MAT[mat]
    rr = round_r * S
    out = [f'<svg viewBox="0 0 {W + pad_l + pad_r} {H + pad_t + pad_b}" width="{W + pad_l + pad_r}" role="img" aria-label="{w} x {h} cm">',
           f'<g transform="translate({pad_l} {pad_t})">',
           f'<rect width="{W}" height="{H}" rx="{rr}" fill="{fill}" stroke="{stroke}" stroke-width="2.5"/>']
    if allowance:
        out.append(f'<rect x="{S}" y="{S}" width="{W - 2 * S}" height="{H - 2 * S}" rx="{max(rr - S, 0)}" class="st"/>')
    out.append(f'<g transform="scale({S})">{extra}</g>')
    out.append(dim_h(0, W, -14, w))
    out.append(dim_v(-16, 0, H, h))
    out.append('</g></svg>')
    return "".join(out)


def hole(points):
    """A part to cut out and throw away (window). points in cm."""
    p = " ".join(f"{x},{y}" for x, y in points)
    return f'<polygon points="{p}" class="hole"/>'


def rhole(x, y, w, h, r):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" class="hole"/>'


def zip_line(d):
    return f'<path d="{d}" class="zip"/>'


def mark(x, y, txt, anchor="middle"):
    return f'<text x="{x}" y="{y}" class="mk" text-anchor="{anchor}">{E(txt)}</text>'


def dot(x, y):
    return f'<circle cx="{x}" cy="{y}" r=".9" class="dot"/>'


# ---------- the pieces ----------
FRONT_WIN = [(3, 4), (49, 4), (49, 16), (42, 10), (10, 10), (3, 16)]
SIDE_WIN = (4, 4, 24, 31)          # x, y, w, h in cut coordinates
TOP_WIN = (4, 4, 44, 24, 3)

P = []  # (code, name, count, mat, svg, notes)

P.append(("A", "Ön yüz", 1, "deri",
          piece(52, 37, "deri", hole(FRONT_WIN) + mark(26, 7.2, "BURAYI KES, AT") + mark(26, 13, "(arkasına file A2 dikilir)")
                + f'<rect x="18" y="4" width="2.5" height="2" class="ring"/><rect x="31.5" y="4" width="2.5" height="2" class="ring"/>'
                + mark(26, 25, "ön yarım ay kapak (A3) buraya") + mark(44, 34, "logo", "middle")),
          ["Pencere ölçüleri, parçanın sol üst köşesinden: üst kenar 4 cm aşağıda, yanlar 3 cm içeride, ortada 10 cm aşağıda, yanlarda 16 cm aşağıda.",
           "İki küçük kare: sap halkalarının tırnak yeri (üstten 4 cm, ortadan 6 cm sağa ve sola).",
           "Logo: sağ alt köşe, alttan 4 cm, sağdan 6 cm."]))
P.append(("A2", "Ön file", 1, "file", piece(48, 14, "file", allowance=False),
          ["Ön yüzün penceresinin arkasına, pencereden her yöne 1 cm taşacak şekilde dikilir."]))
P.append(("A3", "Ön yarım ay kapak", 2, "deri",
          piece(24, 13, "deri", '<path d="M5,0 A7,7 0 0 0 19,0" class="hole"/>' + mark(12, 10.5, "üstte yarım daire kes (yarıçap 7)"), round_r=3),
          ["2 adet: biri dış, biri iç yüz. Ters yüz dikilir, kenarı boyanır, üst kenarından ön yüze dikilir."]))
P.append(("B", "Arka yüz", 1, "deri",
          piece(52, 37, "deri", '<rect x="7" y="20" width="18" height="14" class="pl"/><rect x="27" y="20" width="18" height="14" class="pl"/>'
                + '<rect x="11" y="6" width="30" height="6" class="pl"/>' + mark(26, 9.8, "valiz bandı (B3)") + mark(16, 27.5, "cep (B2)") + mark(36, 27.5, "cep (B2)")
                + '<rect x="3.5" y="3" width="6" height="12" class="pl"/><rect x="42.5" y="3" width="6" height="12" class="pl"/>' + mark(6.5, 9.6, "O") + mark(45.5, 9.6, "O")),
          ["Arka yüzde FİLE YOK: tamamen kapalı. Dışı deri, içi kapitone astar.",
           "Emniyet kemeri ilmekleri (O), 2 adet, DİK: valiz bandının iki ucunda, kenardan 3,5 cm içeride, üstten 3 cm aşağıda; bitince 6 × 12 cm. Ortaları valiz bandının ortasıyla aynı hizada.",
           "Valiz bandı: üstten 6 cm aşağıda, ortada, yalnız sağ ve sol kısa uçlarından dikilir (bavulun sapı alttan içinden geçer).",
           "İki cep: alttan 3 cm yukarıda, aralarında 2 cm."]))
P.append(("B2", "Arka fermuarlı cep", 2, "deri",
          piece(20, 16, "deri", zip_line("M2,2.5 L18,2.5") + mark(10, 9, "üstte 18 cm fermuar")),
          ["Arkasına aynı ölçüde astar kesilir (2 adet). Üst kenarına 18 cm fermuar."]))
P.append(("B3", "Valiz bandı", 2, "deri", piece(32, 8, "deri"),
          ["2 kat: dış ve iç. Birbirine dikilir, uzun kenarları boyanır."]))
P.append(("C", "Yan çerçeve (iki yan için)", 2, "deri",
          piece(32, 37, "deri", rhole(*SIDE_WIN, 0) + mark(16, 7.5, "BURAYI KES, AT") + dot(16, 2.6)
                + zip_line("M3,36 L3,3 L29,3 L29,36") + mark(16, 1.8, "D halka")
                + '<line x1="4" y1="19.5" x2="28" y2="19.5" class="fold"/>' + mark(16, 13.5, "ÜST YARI: FİLE (C2)") + mark(16, 27, "ALT YARI: DERİ (C3)")),
          ["2 adet: biri sol yan (KAPI), biri sağ yan (SABİT). İkisi de aynı görünür.",
           "Panel YÜKSEKLİĞE göre ikiye ayrılır: üst yarı file, alt yarı deri. Ayırma çizgisi tabana paralel, panelin bütün genişliği boyunca.",
           "Pencere: yanlardan ve üstten 4 cm, alttan 2 cm içeride; 24 × 31 cm.",
           "Altın kesik çizgi: yalnız SOL yanda fermuar buraya gelir. Sağ yanda fermuar YOK.",
           "Üst ortada omuz askısının D halkası (tırnak H2)."]))
P.append(("C2", "Yan panelin üstü (file)", 2, "file", piece(26, 17.5, "file"),
          ["Sol kapı ve sağ sabit panel için birer adet."]))
P.append(("C3", "Yan panelin altı (deri, çantanın ana rengi)", 3, "deri", piece(26, 17.5, "deri"),
          ["3 adet: sol kapının dış ve iç yüzü (kapı açılınca iç yüz deri görünür), sağ yanın dış yüzü.",
           "File (C2) ile tam ortadan birleşir; panel bitince 24 × 31 cm: üst yarı file, alt yarı deri."]))
P.append(("C4", "Sağ yanın altı, iç yüz (kapitone astar)", 1, "astar", piece(26, 17.5, "astar"),
          ["Sağ yan sabittir; alt yarısının içi kapitone astar. Üst yarı file, içeriden de file görünür."]))
P.append(("E", "Üst yüz çerçeve", 1, "deri",
          piece(52, 32, "deri", rhole(*TOP_WIN) + mark(26, 16, "BURAYI KES, AT (köşeler yuvarlak, 3 cm)")
                + zip_line("M4.5,3 L47,3 Q49,3 49,5 L49,27 Q49,29 47,29 L4.5,29")),
          ["Pencere her yönden 4 cm içeride, 44 × 24 cm, köşeleri yuvarlak.",
           "Fermuar penceresinin ÜÇ kenarında (ön, sağ, arka). Sol kısa kenar menteşe: file oradan sabit dikilir, açılınca oraya doğru rulo olur.",
           "Fermuar asla üst yüzün kenarına inmez, yanlara geçmez."]))
P.append(("E2", "Üst file kapak", 1, "file", piece(46, 26, "file", round_r=3), ["Kenarı biyeli. Sol kısa kenarı menteşe."]))
P.append(("E3", "Rulo kayışı", 2, "deri", piece(14, 3, "deri", allowance=False),
          ["Sol kenarda; açılan file rulo olunca çıtçıtla tutar."]))
P.append(("F", "Alt yüz (taban)", 1, "deri",
          piece(52, 32, "deri", dot(4, 4) + dot(48, 4) + dot(4, 28) + dot(48, 28) + dot(26, 16) + mark(26, 20, "5 metal ayak")),
          ["Ayaklar: dört köşeden 4 cm içeride, biri tam ortada."]))
P.append(("G", "Sap", 2, "deri", piece(46, 7, "deri"),
          ["8 mm kordonun etrafına sarılıp dikilir; bitince 44 cm boy, yuvarlak sap."]))
P.append(("G2", "Sap tırnağı", 4, "deri", piece(10, 5, "deri", allowance=False),
          ["25 mm kare halkadan geçirilip ikiye katlanır; ön yüze 2, arka yüze 2."]))
P.append(("G3", "Sap birleştirme tırnağı", 2, "deri", piece(11, 4, "deri", allowance=False),
          ["2 kat üst üste dikilir. İki sapı ortadan sarar, altın çıtçıtla kapanır."]))
P.append(("H", "Omuz askısı", 2, "deri", piece(135, 2.5, "deri", allowance=False),
          ["2 kat üst üste dikilir, kenarları boyanır. 2 kanca, 1 ayar tokası."]))
P.append(("H2", "D halka tırnağı", 2, "deri", piece(8, 4, "deri", allowance=False), ["Yan çerçevelerin üst ortasına."]))
P.append(("I", "Astar", 6, "astar", piece(52, 37, "astar", mark(26, 19, "A, B, C, E, F'nin AYNISI")),
          ["6 adet: dış deri parçalarının (A, B, 2×C, E, F) her birinden bir tane kapitone astardan kesilir, pencereler dahil. Arka astar (B) tamamen kapalıdır.",
           "Arka astara 25 cm fermuarlı iç cep (astar 27 × 17 cm). İçeride sarkan kordon ya da askı YOK."]))
P.append(("J", "Hediye yatak", 2, "yatak", piece(48, 28, "yatak"),
          ["Hediye olarak verilir. Üst ve alt, 2 adet. Yan şerit 8 × 146 cm (1 adet). İçine 5 cm sünger 46 × 26 cm. Bitince 46 × 26 × 5 cm, çantadan çıkar."]))
P.append(("K", "Sert levhalar", 1, "levha",
          piece(49, 29, "levha", mark(24.5, 15, "dış ölçüden her yöne 0,5 cm küçük"), allowance=False),
          ["Ön ve arka: 49 × 34 cm, 2 adet. Üst ve alt: 49 × 29 cm, 2 adet. Ön ve üstte pencere yine kesilir.",
           "Yanlar: 29 × 34 cm, 2 adet (pencere kesilir). Kapının deri alt kısmı: 23 × 14,5 cm, 1 adet.",
           "Taban için ikinci levha: 49 × 29 cm, 1 adet (köpeğin ağırlığı için çift kat).",
           "Levha dikilmez: deri ile astarın arasına yapıştırılır. İğne yalnız kenardaki deriden geçer."]))

P.append(("L", "Gizli AirTag gözü", 2, "astar",
          piece(10, 10, "astar", zip_line("M2,2.5 L8,2.5") + mark(5, 6.5, "6 cm gizli fermuar")),
          ["2 adet astar (ön ve arka kat). Bitince 8 × 8 cm küçük cep; içine bir AirTag (3,2 cm çap) ya da benzeri takip cihazı girer.",
           "Yeri: arka astarın sol alt köşesi, tabandan 3 cm yukarıda. Yatak konunca görünmez; fermuar astarla aynı renkte.",
           "Sert levhadan önce dikilir. Metal plaka ya da folyo koyma: sinyali keser."]))
P.append(("M", "Hediye tasma", 2, "deri", piece(45, 2.5, "deri", allowance=False),
          ["2 RENK: dış kat çantanın ana rengi, iç kat (köpeğin boynuna gelen taraf) çantanın iç astarının rengi (zümrüt çantada bordo). Aynı ölçüde 1 dış + 1 iç kesilir, üst üste dikilir, kenarı boyanır.",
           "20 mm altın toka, 1 D halka (künye ve AirTag tutucu için), 5 delik.",
           "Bu ölçü 26–36 cm boyun içindir; küçük ve büyük boy için boy 35 ve 55 cm kesilir. Dış kat çantanın rengiyle aynı deri."]))
P.append(("N", "Hediye AirTag tutucu", 2, "deri", piece(5, 11, "deri", '<circle cx="2.5" cy="3.2" r="1.6" class="hole"/>' + mark(2.5, 8.5, "kayış ilmeği"), allowance=False),
          ["2 kat; ön katta 3,2 cm yuvarlak pencere kesilir, AirTag arasına girer, kenarı dikilir.",
           "Alt ucu ikiye katlanıp tasmanın geçeceği ilmek olur; çıtçıtla kapanır. Tasmayla aynı renk."]))
P.append(("O", "Emniyet kemeri ilmeği", 4, "deri", piece(8, 14, "deri", mark(4, 7.5, "dik"), allowance=False),
          ["4 adet: 2 ilmek, her biri 2 kat. Bitince 6 × 12 cm; emniyet kemeri (≈ 5 cm) rahat geçer.",
           "Arka yüze (B), valiz bandının iki ucuna, DİK dikilir: kenardan 3,5 cm içeride, üstten 3 cm aşağıda (B çizimindeki O). Yalnız üst ve alt uçlarından dikilir; arabanın emniyet kemeri yatay olarak ikisinin içinden geçer.",
           "En az 3 sıra sağlam dikiş; kemer çantayı bu ilmeklerden tutar."]))
P.append(("P", "Pasaport ve aşı karnesi kılıfı", 2, "deri", piece(20, 14, "deri", '<line x1="10" y1="0" x2="10" y2="14" class="fold"/>' + mark(10, 7.5, "ortadan katlanır"), allowance=False),
          ["Dış kat ve iç kat, 2 adet; bitince açık hali 20 × 14 cm, kapalı 10 × 14 cm (pasaport boyu).",
           "İçte iki cep: deri 10 × 9 cm, üst kenarı kavisli, 2 adet (biri pasaport, biri aşı karnesi). Bir kalem ilmeği. Dışta yalnız 'spacehugo' sıcak altın baskı.",
           "Hediye olarak çantayla verilir; çantayla aynı renk."]))

P.append(("Q", "Orijinallik kartı kılıfı", 2, "deri", piece(10, 7, "deri", mark(5, 4, "spacehugo (soğuk baskı)"), allowance=False),
          ["Dış ve iç kat, üç kenarından dikilir; üst kenar açık. Kart (8,5 × 5,4 cm) içine girer.",
           "Dışta yalnız 'spacehugo' soğuk baskı (renksiz kabartma). Çantayla aynı renk."]))

RULE = """<div class="rule"><b>Katı kurallar</b><p>Çanta <b>dikdörtgen bir kutudur</b> (50 × 30 × 35 cm: boy × derinlik × yükseklik): her yüz düz, her köşe dik açı. Ön: üstte file, yarım ay kapak, logo. Arka: <b>tamamen kapalı</b>, dışı deri, içi kapitone. İki yan: <b>alt yarı deri, üst yarı file</b>.</p><p>Çantanın 12 kenarı ve 8 köşesi her zaman <u>kesintisiz biyeli sert kenar</u>dır. <b>Hiçbir fermuar bir kenarı ya da köşeyi geçmez.</b> Üstteki file kendi fermuarıyla yalnız üst yüzün içinde açılır. Yalnız <b>sol yan</b> kapıdır ve aşağı iner; sağ yan açılmaz.</p></div>"""

HOW = [
    ("Kes", "Bütün parçaları listeye göre kes. Ölçüleri derinin arkasına cetvel ve tebeşirle çiz. Kesik çizgi dikiş yeridir: kenardan 1 cm içeride.", "01_zumrut_yesili_on_sol_capraz_hero"),
    ("Ön yüz", "Pencereyi kes. Filesini (A2) arkadan dik. Yarım ay kapağı (A3) dik. Sap tırnaklarını halkalarla tak. Logoyu çak (yalnız spacehugo yazısı).", "03_zumrut_yesili_tam_on_cephe"),
    ("Arka yüz", "İki fermuarlı cebi (B2), valiz bandını (B3) ve iki emniyet kemeri ilmeğini (O) dik. Bandı yalnız iki kısa ucundan, ilmekleri yalnız üst ve alt uçlarından dik.", "04_zumrut_yesili_arka_cephe_kapali"),
    ("Üst yüz", "Pencereyi kes. Fermuarı üç kenara dik. File kapağı (E2) sol kenardan sabit dik, öbür üç kenarını fermuara dik. Rulo kayışlarını tak.", "09_zumrut_yesili_ustten_kapali"),
    ("Sol yan: kapı", "File (C2) ve deri (C3) parçalarını birleştir, kenarını biyele. Fermuarı çerçeveyle kapının arasına üç kenardan dik. Kapının alt kenarı fermuarsız, çerçeveye dikili: menteşe olur, kapı aşağı iner.", "08_zumrut_yesili_sol_yan_profil"),
    ("Sağ yan: sabit", "Aynı paneli fermuarsız, doğrudan çerçeveye dik. Bu taraf açılmaz.", "07_zumrut_yesili_sag_yan_profil"),
    ("Levhalar", "Her yüzün levhasını (K) derinin arkasına yapıştır, üstüne astarını yapıştır. Tabana 5 ayağı levhadan geçirerek çak.", "11_zumrut_yesili_alt_taban_5_ayak"),
    ("Birleştir", "Altı yüzü biyeyle birbirine dik: önce tabana ön, arka ve iki yan; en son üst. Her kenarda biye var, köşede fermuar yok.", "02_zumrut_yesili_on_sag_yuksek_capraz"),
    ("İç ve yatak", "İç cebi, gizli AirTag gözünü ve numaralı plakayı kontrol et; kartın numarası plakayla aynı olsun. Yatağı (J) dik, içine süngeri koy, çantaya yerleştir.", "15_zumrut_yesili_makro_ic_mekan_karabina"),
    ("Kontrol", "Ölç: 50 × 30 × 35 cm (boy × derinlik × yükseklik). Tart: boş çanta (yatak, askı dahil) mümkünse 2 kg'ın altında. Fermuarlar takılmadan açılıyor mu, kapı yere düz iniyor mu, sağ yan sağlam mı?", "13_zumrut_yesili_yatak_disarida"),
]

HW = [("Fermuar, no.5 metal, altın", "90 cm × 1 (kapı, tek kafa) · 120 cm × 1 (üst file, çift kafa) · 18 cm × 2 (arka cepler) · 25 cm × 1 (iç cep)"),
      ("Kare halka 25 mm", "4 (saplar)"), ("D halka 25 mm", "2 (askı)"), ("Kanca 25 mm", "2 (askı)"),
      ("Ayar tokası 25 mm", "1 (askı)"), ("Metal ayak", "5"), ("Metal logo (yalnız \"spacehugo\" yazısı, köpek başı YOK)", "1"), ("Numaralı metal plaka 6 × 2 cm (\"spacehugo\" + No. 0001…)", "1, iç arka astara perçinle"), ("Orijinallik kartı", "1, plakayla aynı numara"),
      ("Çıtçıt", "2 (rulo kayışları) + 1 (sap tırnağı) + 1 (AirTag tutucu)"), ("Gizli fermuar 6 cm", "1 (AirTag gözü)"), ("Tasma tokası 20 mm + D halka 15 mm", "1 + 1 (hediye tasma)"), ("Sap kordonu 8 mm", "90 cm"),
      ("Fitilli biye (aynı deriden, 2,5 cm şerit + 4 mm kordon)", "≈ 8,7 m"), ("Sünger 5 cm", "46 × 26 cm, 1")]

# ---------- material per bag (cut sizes x count; holes are not subtracted) ----------
USE = {
    "deri": [("A ön", 52, 37, 1), ("B arka", 52, 37, 1), ("C yan çerçeve", 32, 37, 2), ("E üst", 52, 32, 1), ("F taban", 52, 32, 1),
             ("A3 kapak", 24, 13, 2), ("B2 cep", 20, 16, 2), ("B3 bant", 32, 8, 2), ("C3 yan alt", 26, 17.5, 3), ("E3 rulo kayışı", 14, 3, 2),
             ("G sap", 46, 7, 2), ("G2", 10, 5, 4), ("G3", 11, 4, 2), ("H askı", 135, 2.5, 2), ("H2", 8, 4, 2), ("O ilmek", 8, 14, 4),
             ("Biye şeridi 8,7 m", 870, 2.5, 1), ("M tasma dış", 45, 2.5, 1), ("N AirTag tutucu", 5, 11, 2), ("P kılıf", 20, 14, 2),
             ("P cepler", 10, 9, 2), ("Q kart kılıfı", 10, 7, 2)],
    "astar": [("I ön/arka astar", 52, 37, 2), ("I üst/alt astar", 52, 32, 2), ("I yan astar", 32, 37, 2), ("C4", 26, 17.5, 1), ("B2 cep astarı", 20, 16, 2),
              ("İç cep", 27, 17, 2), ("L AirTag gözü", 10, 10, 2)],
    "file": [("A2", 48, 14, 1), ("C2", 26, 17.5, 2), ("E2", 46, 26, 1)],
    "yatak": [("J üst/alt", 48, 28, 2), ("J yan şerit", 146, 8, 1)],
    "levha": [("Ön, arka", 49, 34, 2), ("Üst, alt", 49, 29, 2), ("Yanlar", 29, 34, 2), ("Kapı altı", 23, 14.5, 1), ("Taban 2. kat", 49, 29, 1)],
}
WASTE = {"deri": 0.25, "astar": 0.20, "file": 0.25, "yatak": 0.20, "levha": 0.15}   # estimated nesting loss
ROLL = 140  # cm, usual roll width (estimate; ask the supplier)


def mats():
    rows = []
    for k, label in (("deri", "Dış deri (çantanın rengi)"), ("astar", "Kapitone astar"), ("file", "File"), ("yatak", "Yatak kumaşı"), ("levha", "PP levha 2 mm")):
        net = sum(w * h * n for _, w, h, n in USE[k]) / 10000
        buy = net * (1 + WASTE[k])
        amount = f"{buy:.2f} m²".replace(".", ",") if k == "levha" else f"{buy / (ROLL / 100):.2f} m".replace(".", ",")
        rows.append((label, f"{net:.2f} m²".replace(".", ","), f"%{round(WASTE[k] * 100)}", amount))
    rows.append(("Astar renginde deri (tasmanın iç katı)", "0,01 m²", "–", "45 × 2,5 cm, 1 şerit"))
    rows.append(("Sünger 5 cm", "46 × 26 cm", "–", "1 parça"))
    return rows


MATS = mats()


def legend():
    return "".join(f'<span><i style="background:{f if not f.startswith("url") else "repeating-linear-gradient(45deg,#bbb 0 1px,#fff 1px 4px)"};border-color:{s}"></i>{E(n)}</span>'
                   for n, f, s in MAT.values())


def cards():
    out = []
    for code, name, n, mat, svg, notes in P:
        out.append(f'<article class="pc"><header><b class="code">{code}</b><div><h3>{E(name)}</h3><span class="mat">{E(MAT[mat][0])}</span></div>'
                   f'<b class="cnt">{n} ADET<small>KES</small></b></header>{svg}'
                   + "<ul>" + "".join(f"<li>{E(x)}</li>" for x in notes) + "</ul></article>")
    return "".join(out)


def cutlist():
    rows = "".join(f'<tr><td><b>{c}</b></td><td>{E(nm)}</td><td>{E(MAT[m][0].split(" (")[0])}</td><td class="n">{n}</td></tr>' for c, nm, n, m, _, _ in P)
    return f'<div class="tbl"><table><thead><tr><th>Kod</th><th>Parça</th><th>Malzeme</th><th class="n">Adet</th></tr></thead><tbody>{rows}</tbody></table></div>'


def steps():
    return "".join(f'<li><img src="img/carrier-v3/{img}-g.jpg" alt="" loading="lazy" width="560" height="420"><div><b>{i}. {E(t)}</b><p>{E(d)}</p></div></li>'
                   for i, (t, d, img) in enumerate(HOW, 1))


CSS = """
.wrap{max-width:1180px}
.toc a[aria-current]{color:var(--ink);font-weight:500}.toc .site{margin-left:auto;color:var(--ink)}
.rule{background:#fff;border:3px solid #9A3B2E;padding:16px 20px;margin:22px 0;max-width:860px}
.rule b:first-child{display:block;font-size:13px;letter-spacing:.12em;text-transform:uppercase;color:#9A3B2E;margin-bottom:4px}
.rule p{font-size:19px;line-height:1.5;margin:0}
.legend{display:flex;flex-wrap:wrap;gap:10px 22px;font-size:14px;margin:14px 0}
.legend i{display:inline-block;width:26px;height:18px;border:2px solid;vertical-align:-4px;margin-right:8px}
.big{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:12px;margin:18px 0}
.big div{background:#fff;border:1px solid var(--stone);padding:14px 16px}
.big b{display:block;font-family:"Cormorant Garamond",Georgia,serif;font-size:34px;font-weight:600;line-height:1}
.big span{font-size:14px;color:var(--muted)}
.pcs{display:grid;grid-template-columns:repeat(auto-fill,minmax(440px,1fr));gap:16px;margin-top:18px}
.pc{background:#fff;border:1px solid var(--stone);padding:16px 18px;break-inside:avoid}
.pc header{display:grid;grid-template-columns:auto 1fr auto;gap:14px;align-items:center;margin-bottom:6px}
.pc .code{font:600 30px/1 "Jost",sans-serif;background:var(--ink);color:#fff;min-width:56px;height:56px;display:grid;place-items:center;padding:0 8px}
.pc h3{margin:0;font-size:24px}.pc .mat{font-size:13px;color:var(--muted)}
.pc .cnt{font:600 22px/1 "Jost",sans-serif;text-align:center;border:2px solid var(--ink);padding:8px 10px}
.pc .cnt small{display:block;font-size:11px;letter-spacing:.14em;margin-top:3px}
.pc svg{max-width:100%;height:auto;display:block;margin:6px 0}
.pc ul{padding-left:18px;margin:6px 0 0;font-size:15px}
svg .st{fill:none;stroke:#222;stroke-width:1.2;stroke-dasharray:6 5}
svg .hole{fill:#fff;stroke:#9A3B2E;stroke-width:2;stroke-dasharray:5 4;vector-effect:non-scaling-stroke}
svg .zip{fill:none;stroke:#B8892E;stroke-width:3.5;stroke-dasharray:7 4;vector-effect:non-scaling-stroke}
svg .pl{fill:none;stroke:#2F5D45;stroke-width:1.5;stroke-dasharray:5 4;vector-effect:non-scaling-stroke}
svg .ring{fill:#fff;stroke:#B8892E;stroke-width:2;vector-effect:non-scaling-stroke}
svg .dot{fill:#B8892E}
svg .fold{stroke:#222;stroke-width:1.5;stroke-dasharray:6 4;vector-effect:non-scaling-stroke}
svg .mk{font:600 2px "Jost",sans-serif;fill:#222}
svg .dm{stroke:#222;stroke-width:1.2}
svg .dt{font:600 17px "Jost",sans-serif;fill:#111;text-anchor:middle}
.steps{list-style:none;padding:0;margin:18px 0;display:grid;gap:14px;max-width:none}
.steps li{display:grid;grid-template-columns:260px 1fr;gap:18px;align-items:center;background:#fff;border:1px solid var(--stone);padding:12px;margin:0}
.steps img{width:100%;height:auto;display:block}
.steps b{font-size:20px}.steps p{margin:6px 0 0;font-size:16px}
.print{font:inherit;font-size:14px;padding:8px 16px;border:1px solid var(--ink);background:#fff;cursor:pointer}
@media(max-width:620px){.pcs{grid-template-columns:1fr}.steps li{grid-template-columns:1fr}}
@media print{.toc,.print{display:none}body{background:#fff}.wrap{padding:0}.pc,.steps li{break-inside:avoid}h2{break-before:page}}
"""

page = f"""<!DOCTYPE html>
<html lang="tr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>Spacehugo Pets · Taşıma çantası basit kalıp</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@500;600&family=Jost:wght@400;500;600&display=swap">
<link rel="stylesheet" href="style.css">
<style>{CSS}</style>
</head>
<body>
{NAV}
<div class="wrap">
<h1>Taşıma çantası: basit kalıp</h1>
<p class="lead">Çıktı almaya gerek yok. Her parça bir dikdörtgen: ölçüyü derinin arkasına cetvelle çiz, kes. Kesik çizgi dikiş yeri, kenardan 1 cm içeride. Bütün ölçüler santimetre ve <b>1 cm dikiş payı dahil</b>.</p>
<div class="big"><div><b>50 × 30 × 35</b><span>çantanın dış ölçüsü (cm): boy × derinlik × yükseklik</span></div><div><b>1 cm</b><span>dikiş payı, bütün kenarlarda</span></div><div><b>{sum(1 for _ in P)}</b><span>parça türü</span></div><div><b>≤ 2 kg</b><span>boş çanta hedefi <span class="tag">öneri</span></span></div></div>
{RULE}
<button class="print" type="button" onclick="print()">Yazdır</button>
<div class="legend">{legend()}<span><svg width="34" height="10"><line x1="0" y1="5" x2="34" y2="5" stroke="#B8892E" stroke-width="3" stroke-dasharray="5 3"/></svg> fermuar yeri</span><span><svg width="34" height="10"><line x1="0" y1="5" x2="34" y2="5" stroke="#222" stroke-dasharray="6 5"/></svg> dikiş yeri</span><span><svg width="26" height="16"><rect x="1" y="1" width="24" height="14" fill="#fff" stroke="#9A3B2E" stroke-width="2" stroke-dasharray="3 3"/></svg> kes, at</span></div>

<h2>Parçalar</h2>
<div class="pcs">{cards()}</div>

<h2>Kesim listesi</h2>
{cutlist()}

<h2>Malzeme ve aksesuar (1 çanta)</h2>
<p class="note">Miktarlar hesaptır, fire dahil yaklaşık. İlk numuneden sonra üretici kendi serimine göre düzeltir. <span class="tag">öneri</span></p>
<div class="cols"><div><h3>Bir çanta için malzeme</h3><div class="tbl"><table><thead><tr><th>Malzeme</th><th class="n">Net</th><th class="n">Fire</th><th class="n">Alınacak</th></tr></thead><tbody>{"".join(f'<tr><td>{E(a)}</td><td class="n">{E(b)}</td><td class="n">{E(c)}</td><td class="n"><b>{E(d)}</b></td></tr>' for a, b, c, d in MATS)}</tbody></table></div><p class="fine">Net: kesim ölçüleri × adet, pencere boşlukları düşülmeden. Metre: 140 cm enli top. Fire ve top eni tahmindir; üretici kendi kesimine göre teyit eder. Hediyeler dahil. 8,7 m biye tek parça değil: enine kesilen şeritler eklenir.</p></div>
<div><h3>Aksesuar</h3><ul>{"".join(f"<li><b>{E(a)}:</b> {E(b)}</li>" for a, b in HW)}</ul></div></div>
<p class="note">Gerçek deri kullanılmaz. Dış yüz yalnız mikrofiber vegan deri ya da süet görünümlü mikrofiberdir.</p>

<h2>Dikim sırası</h2>
<ol class="steps">{steps()}</ol>
<p class="note">Bu kalıp ilk numune içindir. Levha kalınlığı, biye ve fermuar boyları numunede denenip düzeltilir.</p>
</div>
<svg width="0" height="0" style="position:absolute"><defs>
<pattern id="mesh" width="6" height="6" patternUnits="userSpaceOnUse"><rect width="6" height="6" fill="#ECECEC"/><path d="M0 0H6M0 0V6" stroke="#9A9A9A" stroke-width="1"/></pattern>
<marker id="a" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#222"/></marker>
</defs></svg>
</body>
</html>
"""
(R / "kalip-tasima.html").write_text(page)
print("ok", len(page))
