"""Builds kalip-yemek.html, kalip-ilac.html, kalip-bebek.html and kalip-makyaj.html: the same very simple cutting pattern as
kalip-tasima.html, for the lunch bag (Orbit Lux), the home medicine bag (Orbit Lux body + insert) and the
mother-and-baby backpack (Luna Lux) and the travel make-up bag. Sizes come from kalip/models/orbit.py and
luna.py (make-up bag: photos/KATI-KURALLAR-3-CANTA.md section 5), written here as
cut sizes in cm with 1 cm seam allowance. Run: python3 kalip_canta.py
uretici-paketi/build.py imports BAGS from here for the packaging and material PDFs."""
import pathlib
from PIL import Image
import kalip_tasima as K  # also rebuilds kalip-tasima.html

R = pathlib.Path(__file__).resolve().parent
PHOTOS = R.parent / "photos"
E, S = K.E, K.S
ROLL = 140  # cm, assumed roll width

MAT = {  # key: (name, fill, stroke, waste)
    "deri": ("Dış vegan deri (mat mikrofiber)", "#CFE0D4", "#2F5D45", .25),
    "astar": ("Astar kumaşı", "#E9C9CD", "#7A2E3A", .20),
    "folyo": ("Termal astar (gümüş folyo + 5 mm köpük)", "#E4E6E8", "#6B7280", .20),
    "bolme": ("Bölme kumaşı (krem)", "#F4EFE6", "#8B7D66", .20),
    "file": ("Şeffaf file", "url(#mesh)", "#555", .20),
    "hfile": ("3D hava filesi", "url(#mesh)", "#555", .20),
    "kopuk4": ("PE köpük 4 mm", "#FBE9B7", "#A67C00", .15),
    "kopuk5": ("PE köpük 5 mm", "#FBE9B7", "#A67C00", .15),
    "eva": ("EVA köpük 8 mm", "#F6D9B0", "#9A5B13", .15),
    "hafiza": ("Hafızalı köpük 10 mm", "#F6D9B0", "#9A5B13", .15),
    "su": ("Su geçirmez kumaş (TPU kaplı)", "#D9E8F5", "#3B6A9A", .20),
    "tela": ("Yapışkanlı tela", "#EEEEEE", "#888", .15),
    "levha": ("Sert levha (2 mm PE/PP)", "#D5E3F2", "#3B6A9A", .15),
    "pamuk": ("Pamuk kanvas (toz torbası)", "#EFE9DA", "#8B7D66", .15),
    "imper": ("İmperteks (TPU kaplı su geçirmez polyester, pudra)", "#F1D3D3", "#9A5560", .20),
    "peva": ("PEVA astar (silinebilir, su geçirmez, açık krem)", "#F7F0E1", "#8B7D66", .20),
    "tpu": ("Şeffaf TPU (0,3 mm)", "#E3F1F6", "#4A7C8C", .20),
}


def tr(x):
    return f"{round(x, 1):g}".replace(".", ",")


def path(x, y, w, h, rt, rb):
    return (f"M{x + rt},{y} H{x + w - rt} A{rt},{rt} 0 0 1 {x + w},{y + rt} V{y + h - rb} "
            f"A{rb},{rb} 0 0 1 {x + w - rb},{y + h} H{x + rb} A{rb},{rb} 0 0 1 {x},{y + h - rb} "
            f"V{y + rt} A{rt},{rt} 0 0 1 {x + rt},{y} Z")


def draw(p):
    """One cut piece: outer line = cut, dashed line = stitch line (sa cm inside)."""
    w, h, rt, rb, sa = p["w"], p["h"], p["rt"], p["rb"], p["sa"]
    _, fill, stroke, _ = MAT[p["mats"][0][0]]
    W, H = w * S, h * S
    pl, pt = 56, 44
    out = [f'<svg viewBox="0 0 {W + pl + 20} {H + pt + 20}" width="{W + pl + 20}" role="img" aria-label="{tr(w)} x {tr(h)} cm">',
           f'<g transform="translate({pl} {pt})">',
           f'<path d="{path(0, 0, W, H, rt * S, rb * S)}" fill="{fill}" stroke="{stroke}" stroke-width="2.5"/>']
    if sa:
        top = sa if p["topsa"] else 0
        out.append(f'<path d="{path(sa * S, top * S, W - 2 * sa * S, H - (sa + top) * S, max(rt - sa, 0) * S, max(rb - sa, 0) * S)}" class="st"/>')
    out.append(f'<g transform="scale({S})">{p["extra"]}</g>')
    out.append(K.dim_h(0, W, -14, tr(w)))
    out.append(K.dim_v(-16, 0, H, tr(h)))
    out.append("</g></svg>")
    return "".join(out)


def P(code, name, w, h, mats, note="", rt=0, rb=0, sa=1.0, extra="", topsa=True):
    """mats: [(material, count), ...]; w, h: cut size in cm (seam allowance included)."""
    return dict(code=code, name=name, w=w, h=h, mats=mats, note=note, rt=rt, rb=rb, sa=sa, extra=extra, topsa=topsa)


def fold(x1, y1, x2, y2):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" class="fold"/>'


def txt(x, y, t):
    return K.mark(x, y, t)


ZIP = "fermuar kenarı ↑"

# ---------------------------------------------------------------- Orbit Lux body (lunch and medicine bag)
BODY = [
    P("A1", "Ön yüz", 31, 23, [("deri", 1), ("folyo", 1)], "Cep, kapak ve etiket buraya.", rt=6, rb=2.5,
      extra=txt(15.5, 5.6, "kapak dikiş yeri") + fold(4.5, 6.8, 26.5, 6.8) + '<rect x="5" y="8" width="21" height="11.5" class="pl"/>' + txt(15.5, 14.5, "cep (A5)")),
    P("A2", "Arka yüz", 31, 23, [("deri", 1), ("folyo", 1)], "Düz, cepsiz dış yüz.", rt=6, rb=2.5),
    P("A3", "Fermuar körüğü (yarım)", 48.7, 8.8, [("deri", 2), ("folyo", 2)], "İki yarımın arasına fermuar. Uçları yanlarda tabandan 10 cm yukarıda biter.",
      extra=txt(24.3, 3, ZIP)),
    P("A4", "Alt körük (yanlar + taban)", 49.7, 16, [("deri", 1), ("folyo", 1)], "D halka tırnakları iki uçta, dikişin 1,5 cm altında.",
      extra=txt(6, 9, "sol yan") + txt(24.8, 9, "taban") + txt(43.5, 9, "sağ yan") + "".join(K.dot(x, y) for x in (12, 37.7) for y in (4, 12))),
    P("A5", "Ön cep", 23, 25, [("deri", 1)], "Ortadan katlanır: bitmiş cep 21 × 11,5 cm.", extra=fold(0, 12.5, 23, 12.5) + txt(11.5, 11.5, "katla (cep ağzı)")),
    P("A6", "Cep kapağı", 22, 7.5, [("deri", 2)], "Yalnız üstte dikiş payı; yan ve alt kenar biyeli.", rb=1.5, sa=1.0, topsa=True),
    P("A7", "Taban levhası", 27.8, 12.8, [("levha", 1)], "Dikiş payı yok.", rt=.8, rb=.8, sa=0),
]
# the flap has an allowance on the top edge only
BODY[5].update(sa=0, extra=fold(0, 1, 22, 1) + txt(11, 4.5, "üstte 1 cm dikiş payı"))
BODY_DUST = P("A9", "Toz torbası", 52, 49, [("pamuk", 2)], "Bitmiş 50 × 45 cm; üstte 3 cm büzgü kanalı, kordonlu.",
              extra=fold(1, 4, 51, 4) + txt(26, 25, "spacehugo baskı"))
BODY_STRIPS = [  # name, material key or None (bought tape), width cm, length cm, count, note
    ("Sap (rulo)", "deri", 5, 42, 2, "Ø8 mm kordon sarılır"),
    ("Sap birleşim kuşağı", "deri", 2, 7, 1, "İki sapı üstte tutar"),
    ("D halka tırnağı", "deri", 3.8, 8, 2, "Halkadan geçip ikiye katlanır"),
    ("Omuz askısı", "deri", 3.8, 130, 2, "2 kat dikilir, kenarı boyanır"),
    ("Kapak biyesi (hazır, ton sür ton)", None, 2, 37, 1, "Kapağın yan ve alt kenarı"),
    ("İç dikiş biyesi (hazır)", None, 2, 246, 1, "İç dikiş payları"),
]
BODY_HW = [
    ("Fermuar no.5 metal, fırçalanmış açık altın", "51 cm, 2 sürgü (kafa kafaya) × 1"),
    ("Fermuar çekeceği (\"spacehugo\" gravürlü, 12 mm deri kuyruk)", "2"),
    ("D halka 38 mm, açık altın", "2"), ("Fırdöndü kanca 38 mm, açık altın", "2"), ("Ayar tokası 38 mm, açık altın", "1"),
    ("Mıknatıslı çıtçıt 18 mm, gizli", "1 (cep kapağı)"), ("Metal taban ayağı Ø12 mm, açık altın", "4"),
    ("Sap kordonu PE Ø8 mm", "84 cm"), ("Krem deri etiket 4,5 × 2,2 cm, kör baskı \"spacehugo\"", "1"),
    ("Bakım ve içerik etiketi (saten, Türkçe)", "1"), ("Pamuk kordon Ø5 mm (toz torbası)", "134 cm"),
]
BODY_RULE = ("Kutu biçimi, üst köşeler yuvarlak: <b>29 × 21 × 14 cm</b> (en × boy × derinlik). Üstte iki başlı fermuar yan yüzlere iner, "
             "<b>kapak arkaya açılır</b>. Önde biyeli kapaklı cep, sağ altta yalnız \"spacehugo\" etiketi. İki rulo sap, iki yanda D halka, "
             "çıkarılabilir omuz askısı. Kenarlarda <u>ton sür ton biye</u>. Donanım fırçalanmış açık altın. <b>Gerçek deri yok.</b>")

# ---------------------------------------------------------------- the bags
YEMEK = dict(
    key="yemek", title="Termal yemek çantası", folder="Spacehugo-Termal-Yemek-Cantasi", size="29 × 21 × 14",
    size_label="en × boy × derinlik (cm)", weight="≤ 420 g",
    rule=BODY_RULE + " Ana renk <b>krem</b>, içi <b>gümüş termal astar</b>.",
    colour=["Dış deri, saplar, askı, biye: krem.", "İçi: gümüş termal astar.", "Donanım: fırçalanmış açık altın."],
    pieces=BODY + [P("A8", "İç cep", 20, 24, [("astar", 1)], "Ortadan katlanır (18 × 11 cm); arka termal astara dikilir.",
                     extra=fold(0, 12, 20, 12) + txt(10, 11, "katla (cep ağzı)")), BODY_DUST],
    strips=BODY_STRIPS, hw=BODY_HW,
    how=[
        ("Kes", "Parçaları cetvelle çiz, kes. Dış deri ile termal astarı kenardan 0,5 cm teyelle; tek parça gibi dikilir.", "orbit-lux/c1-front"),
        ("Ön cep", "Cebi katla, ön yüze dik. Kapağın yan ve altına biye geçir, mıknatısı gizle, kapağı üstten dik. Etiketi sağ alta dik.", "orbit-lux/c2-clip"),
        ("Sap ve halka", "Sapları ön ve arka yüzün üstüne, D halka tırnaklarını alt körüğe kutu-çarpı dikişle dik.", "orbit-lux/c1-left"),
        ("Fermuar", "Fermuarı iki yarım körüğün arasına dik. İç cebi arka astara dik.", "orbit-lux/c2-thermal"),
        ("Birleştir", "Körükleri halka yap. Önce ön yüze, fermuarı açıp arka yüze dik. İç payları biyele.", "orbit-lux/c1-back"),
        ("Taban", "Levhayı astarla kaplayıp tabana koy; 4 ayağı levhadan geçirerek çak.", "orbit-lux/c5-empty"),
        ("Kontrol", "Ölç: 29 × 21 × 14 cm. Fermuar takılmadan açılıyor mu, kapak arkaya yatıyor mu? Ütü yok.", "orbit-lux/c5-full"),
    ],
    pack=dict(
        contents=["Çanta", "Omuz askısı", "Logolu toz torbası (50 × 45 cm)"],
        first="Çantanın içine 1 şişme form tutucu koy. Fermuarı sonuna kadar kapat.",
        strap="Omuz askısını sar, çantanın içine koy.",
        specs=[("Toz torbası", "Pamuk 200 g/m², büzgülü, tek renk \"spacehugo\" baskı, 50 × 45 cm."),
               ("Balonlu naylon", "1 kat, yaklaşık 0,5 m²."),
               ("Dış poşet", "50 × 60 cm, yapışkan kapaklı, opak, 80–100 mikron."),
               ("Şişme form tutucu", "20 × 30 cm, valfli, 1 adet.")],
        checks=["29 × 21 × 14 cm, köşeler ezik değil.", "Omuz askısı pakette.", "İçi temiz, fermuar takılmıyor."]),
)

WALL = 72.4  # finished length of the insert's outer wall (26 x 11,5 cm, corner radius 1,5)
ILAC = dict(
    key="ilac", title="Ev için ilaç çantası", folder="Spacehugo-Ev-Ilac-Cantasi", size="29 × 21 × 14",
    size_label="en × boy × derinlik (cm)", weight="",
    rule=BODY_RULE + " Ana renk <b>adaçayı yeşili</b>, içi gümüş astar. İçte çıkarılabilir krem bölme: <b>2 sıra × 4 dik göz</b>. "
         "Kapakta <b>2 fermuarlı şeffaf file cep</b> ve ince buz aküsü yeri. <b>Haç, eczane işareti, ilaç markası yok.</b>",
    colour=["Dış deri, saplar, askı, biye: adaçayı yeşili.", "İçi: gümüş termal astar. Bölme: krem.", "Donanım: fırçalanmış açık altın."],
    pieces=BODY + [
        P("B1", "Bölme tabanı", 28, 13.5, [("bolme", 2)], "Bitmiş 26 × 11,5 cm; köşeler yuvarlak.", rt=2.5, rb=2.5),
        P("B2", "Bölme taban köpüğü", 26, 11.5, [("kopuk4", 1)], "Dikiş payı yok; iki taban kumaşının arasına.", rt=1.5, rb=1.5, sa=0),
        P("B3", "Bölme taban levhası", 25.5, 11, [("levha", 1)], "Köpüğün altına; dikiş payı yok.", rt=1.3, rb=1.3, sa=0),
        P("B4", "Dış duvar şeridi", 74.4, 22, [("bolme", 1)], "Üstten katlanır: bitmiş 72,4 × 10 cm. Uçları arkada birleşir.",
          extra=fold(0, 11, 74.4, 11) + txt(37, 9.5, "katla (üst kenar)")),
        P("B5", "Dış duvar köpüğü", 72.4, 10, [("kopuk4", 1)], "Katın arasına.", sa=0),
        P("B6", "Uzun ara duvar", 27, 21, [("bolme", 1)], "Katlanır: bitmiş 25 × 9,5 cm.", extra=fold(0, 10.5, 27, 10.5) + "".join(fold(x, 0, x, 21) for x in (7.25, 13.5, 19.75)) + txt(13.5, 5, "kısa duvar dikiş yerleri")),
        P("B7", "Uzun ara duvar köpüğü", 25, 9.5, [("kopuk4", 1)], "", sa=0),
        P("B8", "Kısa ara duvar", 7, 21, [("bolme", 6)], "Katlanır: bitmiş 5 × 9,5 cm. Her sırada 3 adet.", extra=fold(0, 10.5, 7, 10.5)),
        P("B9", "Kısa duvar köpüğü", 5, 9.5, [("kopuk4", 6)], "", sa=0),
        P("K1", "Kapak cep zemini", 28, 13, [("astar", 1)], "Bitmiş 26 × 11 cm; arka termal astarın üst kısmına yalnız yanlardan ve alttan dikilir. Arkasında kalan boşluk buz aküsü yeri (üstü açık).",
          extra=fold(1, 6.5, 27, 6.5) + txt(14, 4, "file cep 1") + txt(14, 9.5, "file cep 2")),
        P("K2", "File cep", 28, 6.5, [("file", 2)], "Üst kenarına 25 cm fermuar; çevresi biyeli. Bitmiş 26 × 5,5 cm.",
          extra=K.zip_line("M1.5,1.5 L26.5,1.5")),
        BODY_DUST],
    strips=BODY_STRIPS + [
        ("Kapak cebi biyesi (hazır, krem)", None, 2, 140, 1, "İki file cebin çevresi"),
        ("Bölme çekme kulağı (kolon, krem)", None, 2, 10, 2, "Bölmeyi çıkarmak için, kısa duvarların tepesine"),
        ("Şurup lastiği (krem)", None, 2, 8, 1, "Bir gözde, duvarın ortasına ilmek"),
    ],
    hw=BODY_HW + [("Fermuar no.3, açık altın diş, krem şerit", "25 cm × 2 (kapak cepleri)"), ("Küçük çekecek, açık altın", "2")],
    how=[
        ("Gövde", "Gövde termal yemek çantasıyla aynı: cep, kapak, sap, fermuar, körük, taban (A parçaları). İç cep yok.", "ilac/01_ilac_on"),
        ("Kapak cepleri", "File ceplere fermuar ve biye dik, K1 üzerine yerleştir. K1'i arka astara üstü açık dik (buz aküsü yeri). Bunu gövdeyi birleştirmeden yap.", "ilac/02_ilac_ic"),
        ("Taban", "Levha ve köpüğü iki taban kumaşının arasına koy, çevresini dik.", "ilac/02_ilac_ic"),
        ("Duvarlar", "Köpükleri katların arasına koy. Dış duvarı tabana dik, biyele. Uzun duvarı, sonra 6 kısa duvarı dik.", "ilac/03_ilac_mutfak"),
        ("Lastik ve kulak", "Şurup lastiğini bir göze, iki çekme kulağını karşılıklı kısa duvarlara dik.", "ilac/03_ilac_mutfak"),
        ("Kontrol", "Göz yaklaşık 5,9 × 5 cm; 8 göz. Bölme çantaya rahat girip çıkıyor, fermuar üstünden takılmadan kapanıyor.", "ilac/02_ilac_ic"),
    ],
    pack=dict(
        contents=["Çanta (bölme içinde, yerinde)", "Omuz askısı", "Logolu toz torbası (50 × 45 cm)"],
        first="Bölme çantanın içinde kalsın. Gözlerin ve kapağın arasına yumuşak kâğıt koy; fermuarı kapat.",
        strap="Omuz askısını sar, ön cebe koy.",
        specs=[("Toz torbası", "Pamuk 200 g/m², büzgülü, tek renk \"spacehugo\" baskı, 50 × 45 cm."),
               ("Balonlu naylon", "1 kat, yaklaşık 0,5 m²."),
               ("Dış poşet", "50 × 60 cm, yapışkan kapaklı, opak, 80–100 mikron."),
               ("Dolgu", "Asitsiz ince kâğıt, 2–3 yaprak (gözlere ve kapağa).")],
        checks=["8 göz düzgün, bölme çıkıp giriyor.", "Kapak cep fermuarları takılmıyor.", "Pakette ilaç, şişe, buz aküsü yok."]),
)

BEBEK = dict(
    key="bebek", title="Anne bebek çantası", folder="Spacehugo-Anne-Bebek-Cantasi", size="40 × 30 × 17",
    size_label="boy × en × derinlik (cm)", weight="≤ 1150 g",
    rule="Sırt çantası, <b>40 × 30 × 17 cm</b> (boy × en × derinlik), ana renk <b>kum</b>. <b>Kapak öne açılır</b>, fermuar kapağın çevresinde. "
         "Önde fermuarlı kutu cep: <b>2 termal biberon gözü + telefon gözü</b>. İki açık yan cep, tek üst sap, süngerli sırt, valiz geçişi, "
         "çıkarılabilir askılar, puset askıları. İçte açık renk astar, alt açma pedi, kirli torbası, gizli powerbank cebi. "
         "Sağ altta yalnız \"spacehugo\" etiketi. <b>Gerçek deri yok.</b>",
    colour=["Dış deri, saplar, askılar, biye: kum.", "İçi: açık yulaf (krem) silinebilir astar.", "Donanım: fırçalanmış açık altın."],
    pieces=[
        P("L1", "Ön yüz", 32, 42, [("deri", 1), ("astar", 1), ("tela", 1)], "Ön bölme buraya oturur.", rt=10, rb=4,
          extra='<rect x="2" y="20.2" width="28" height="20" rx="3" class="pl"/>' + txt(16, 31, "ön bölme (LC) yeri")),
        P("L2", "Arka yüz", 32, 42, [("deri", 1), ("astar", 1)], "Sırt filesi, valiz bandı, sap ve askı yerleri.", rt=10, rb=4,
          extra='<rect x="1" y="14" width="30" height="7" class="pl"/>' + txt(16, 18, "hava filesi (L10)") + '<rect x="1" y="24" width="30" height="8" class="pl"/>' + txt(16, 28.5, "valiz bandı (L11)")),
        P("L3", "Üst körük", 58.3, 12, [("deri", 1), ("astar", 1)], "Ön kenarda ana fermuar ve biye.", extra=txt(29, 3, ZIP) + K.dot(4, 6) + txt(10, 7, "kablo çıkışı")),
        P("L4", "Alt körük (yanlar + taban)", 75.4, 12, [("deri", 1), ("astar", 1)], "Yan cepler iki uca; 4 ayak tabana.",
          extra=txt(9, 7, "sol yan") + txt(37.7, 7, "taban") + txt(66, 7, "sağ yan")),
        P("LC1", "Ön bölme yüzü", 30, 22, [("deri", 1), ("astar", 1)], "18 cm fermuarlı cep ağzı, sağ altta etiket.", rt=3.5, rb=3.5,
          extra=K.zip_line("M6,10 L24,10") + '<rect x="23" y="17" width="4.5" height="2.2" class="pl"/>'),
        P("LC2", "Ön bölme fermuarlı körük", 61.9, 9, [("deri", 1), ("astar", 1)], "Ön kenara fermuar.", extra=txt(31, 3, ZIP)),
        P("LC3", "Ön bölme alt körük", 33.9, 9, [("deri", 1), ("astar", 1)]),
        P("L5", "Ön cep torbası", 23, 21, [("astar", 1)], "LC1 fermuarının arkasına.", extra=fold(0, 10.5, 23, 10.5)),
        P("L6", "Biberon ve telefon cebi", 42, 17, [("astar", 1)], "3 göz; üstte lastik.", extra=fold(14, 0, 14, 17) + fold(27, 0, 27, 17) + txt(7, 9, "biberon") + txt(20.5, 9, "biberon") + txt(34.5, 9, "telefon")),
        P("L7", "Biberon cebi termal katı", 42, 17, [("folyo", 1)], "L6 ile birlikte dikilir, folyo içe."),
        P("L8", "Yan cep", 15, 32, [("deri", 2)], "Ortadan katlanır (13 × 15 cm); ağızda lastik.", extra=fold(0, 16, 15, 16)),
        P("L9", "Sırt dolgusu", 30, 40, [("kopuk5", 1)], "Dikiş payı yok; arka yüz ile astar arasına.", rt=9, rb=3, sa=0),
        P("L10", "Sırt hava filesi", 32, 9, [("hfile", 1)], "Arka yüzde alttan 20 cm'de."),
        P("L11", "Valiz bandı", 32, 12.5, [("deri", 1)], "Üst-alt kenar kıvrılıp dikilir; ortası açık kalır."),
        P("L12", "Sırt askısı", 9, 45, [("deri", 4)], "2 adet askı, her biri 2 kat (ayna çifti).", rt=2, rb=4),
        P("L13", "Askı dolgusu", 7, 43, [("eva", 2)], "Dikiş payı yok.", rt=1, rb=3, sa=0),
        P("L14", "Taban levhası", 28.8, 8.8, [("levha", 1)], "Dikiş payı yok.", rt=.8, rb=.8, sa=0),
        P("L15", "İç organizer cepleri", 40, 18, [("astar", 1)], "Arka astara; 3 göz, üstte lastik.", extra=fold(13.7, 0, 13.7, 18) + fold(26.3, 0, 26.3, 18)),
        P("L16", "İç fermuarlı cep torbası", 24, 30, [("astar", 1)], "Ön astara; 20 cm fermuar.", extra=fold(0, 15, 24, 15)),
        P("L17", "Alt açma pedi", 60, 34, [("deri", 1), ("su", 1)], "Dikiş payı yok; çevresi biye; 2 katlama dikişi.", rt=4, rb=4, sa=0,
          extra=fold(20, 0, 20, 34) + fold(40, 0, 40, 34)),
        P("L18", "Ped köpüğü", 58, 32, [("hafiza", 1)], "Dikiş payı yok.", rt=3, rb=3, sa=0),
        P("L19", "Emzik cebi", 12, 27, [("astar", 1), ("su", 1)], "Ortadan katlanır; ön astara.", extra=fold(0, 13.5, 12, 13.5)),
        P("L20", "Kirli torbası", 27, 22, [("deri", 2), ("su", 2)], "Bitmiş 25 × 20 cm; üstte fermuar, iç dikişler bantlı.", rb=3),
        P("L21", "Powerbank cebi", 10.5, 27, [("astar", 1)], "Katlanır (8,5 × 12 cm); telefon gözünün arkasına. Arasında metal, folyo, köpük yok.", extra=fold(0, 13.5, 10.5, 13.5)),
        P("L22", "Toz torbası", 57, 66, [("pamuk", 2)], "Bitmiş 55 × 62 cm; üstte 3 cm büzgü kanalı.", extra=fold(1, 4, 56, 4) + txt(28.5, 34, "spacehugo baskı")),
    ],
    strips=[
        ("Kordonlu biye (dış deriden, 3 mm kordon)", "deri", 2.5, 228, 1, "Ön yüz ve ön bölme çevresi"),
        ("Üst sap", "deri", 10, 30, 1, "Dörde katlanır, içine 6 mm EVA"),
        ("Puset askısı", "deri", 5, 26, 2, "Bitmiş 2,5 × 24 cm"),
        ("Emzik cebi tırnağı", "deri", 4, 6, 1, "İki kat"),
        ("Askı kolonu, üst (kolon)", None, 2.5, 12, 2, "Klips dişisi"),
        ("Askı kolonu, klips (kolon)", None, 2.5, 10, 2, "Klips erkeği"),
        ("Askı ayar kolonu (kolon)", None, 2.5, 45, 2, "Alt uç"),
        ("Alt bağlantı kolonu (kolon)", None, 2.5, 8, 2, "Arka yüz altı"),
        ("Anahtar kordonu (kolon)", None, 1.5, 30, 1, "İçte"),
        ("Yan cep lastiği", None, 2, 8.5, 2, ""), ("Biberon cebi lastiği", None, 2, 24, 1, ""), ("Organizer lastiği", None, 2, 34, 1, ""),
        ("Ped biyesi (hazır, kum)", None, 2.5, 195, 1, "Pedin çevresi"),
        ("İç dikiş biyesi (hazır)", None, 2, 420, 1, "İç dikiş payları"),
    ],
    hw=[
        ("Ana fermuar no.5 metal, fırçalanmış açık altın", "60 cm, 2 sürgü × 1"), ("Ön bölme fermuarı no.5 metal", "64 cm, 2 sürgü × 1"),
        ("Cep fermuarı no.3, krem şerit", "22 cm × 1 (ön) · 24 cm × 1 (iç)"), ("Kirli torbası fermuarı no.5 metal", "26 cm × 1"),
        ("Fermuar çekeceği (\"spacehugo\" gravürlü, deri kuyruk)", "7"), ("Klips toka 25 mm, metal, açık altın", "2"), ("Ayar tokası 25 mm", "2"),
        ("Fırdöndü kanca 20 mm (puset askısı)", "4"), ("D halka 20 mm (puset askısı, kirli torbası)", "3"), ("Küçük fırdöndü kanca 12 mm", "1 (anahtar)"),
        ("Kablo kuşgözü Ø10 mm", "1"), ("Mıknatıslı çıtçıt 18 mm gizli", "1 (ıslak mendil cebi)"), ("Mıknatıslı çıtçıt 14 mm gizli", "1 (emzik cebi)"),
        ("Çıtçıt (kirli torbası kulağı)", "1"), ("Metal taban ayağı Ø12 mm", "4"), ("Su geçirmez dikiş bandı 2 cm", "80 cm"),
        ("Krem deri etiket 4,5 × 2,2 cm, kör baskı \"spacehugo\"", "1"), ("Bakım ve içerik etiketi (saten, Türkçe)", "1"),
        ("Pamuk kordon Ø5 mm (toz torbası)", "140 cm"),
    ],
    how=[
        ("Kes", "Parçaları cetvelle çiz, kes. Telayı ön yüze yapıştır.", "luna-lux/c1-front"),
        ("Ön bölme", "Fermuarlı cebi ve etiketi yap, biye ve körükleri dik. Biberon ceplerini ön yüzde işarete koy, bölmeyi üstüne dik.", "luna-lux/c2-bottle"),
        ("Yanlar", "Yan cepleri lastikle alt körüğün iki ucuna teyelle.", "luna-lux/c1-left"),
        ("Arka", "Dolguyu koy; file bandı, valiz bandı, sap ve askı kolonlarını dik.", "luna-lux/c1-back"),
        ("Askılar", "İki kat arasına EVA koy, çevreden ve ortadan iki sıra dik. Klips ve ayar tokalarını tak.", "luna-lux/c4-street"),
        ("Gövde", "Üst körüğe biye ve ana fermuar. Körükleri birleştir; önce arkaya, sonra fermuarla öne dik. Tabana levha ve 4 ayak.", "luna-lux/c2-interior"),
        ("Astar", "İç cepleri, emzik ve powerbank cebini astara dik; astarı içine geçir, payları biyele.", "luna-lux/c5-empty"),
        ("Set", "Alt açma pedi, puset askıları, kirli torbası.", "luna-lux/c2-set"),
        ("Kontrol", "Ölç: 40 × 30 × 17 cm. Fermuarlar takılmadan açılıyor, iki Ø6,5 cm biberon ön bölmeye sığıyor. Ütü yok.", "luna-lux/c5-full"),
    ],
    pack=dict(
        contents=["Çanta", "Askılar (takılı)", "Alt açma pedi", "2 puset askısı", "Kirli torbası", "Logolu toz torbası (55 × 62 cm)"],
        first="Çantanın içine 2 şişirilmiş form tutucu koy. Ped ve kirli torbasını içine yerleştir; fermuarları kapat.",
        strap="Sırt askılarını kısaltıp arkaya düz yatır; puset askılarını iç cebe koy.",
        specs=[("Toz torbası", "Pamuk 200 g/m², büzgülü, tek renk \"spacehugo\" baskı, 55 × 62 cm."),
               ("Balonlu naylon", "1 kat, yaklaşık 1 m²."),
               ("Dış poşet", "60 × 80 cm, yapışkan kapaklı, opak, 80–100 mikron."),
               ("Şişme form tutucu", "30 × 40 cm, valfli, 2 adet.")],
        checks=["40 × 30 × 17 cm, köşeler ezik değil.", "Ped, 2 puset askısı, kirli torbası pakette.", "Toz torbasındaki baskı düzgün."]),
)
# ---------------------------------------------------------------- travel make-up bag
# Finished 26 × 20 × 10 cm, corner radius 4 (top) and 2 (bottom). Face outline 86,9 cm = zip gusset 56,6 + bottom gusset 30,3.
# Depth 10 = lid 3 + visible zip 1 + body 6. The bottom gusset folds 3,5 cm from the front, so the bag opens like a book.
MAKYAJ = dict(
    key="makyaj", title="Seyahat makyaj çantası", folder="Spacehugo-Seyahat-Makyaj-Cantasi", size="26 × 20 × 10",
    size_label="en × boy × derinlik (cm)", weight="",
    rule="Köşeleri yuvarlak, sert kutu: <b>26 × 20 × 10 cm</b> (en × boy × derinlik). Dış kumaş <b>mat, TPU kaplı su geçirmez polyester "
         "(imperteks), pudra</b>. İç astar <b>silinebilir, su geçirmez PEVA, açık krem</b>. <b>İki başlı su itici spiral fermuar</b> üç kenarı "
         "dolaşır, çanta <b>kitap gibi tamamen açılır</b>. Taban PE levhalı. Kenarlarda <u>fitilli, ton sür ton biye</u>. Arka kenarda tek kumaş sap. "
         "Kapakta <b>2 fermuarlı şeffaf file cep</b>, arka duvarda <b>6 lastik ilmek</b>, içinde <b>çıkarılabilir şeffaf TPU mini kese</b> "
         "(18 × 12 cm). Önde sağ altta yalnız \"spacehugo\" kumaş etiketi. <b>Gerçek deri yok.</b> Termal astar ve omuz askısı yok.",
    colour=["Dış kumaş, sap, biye, etiket: pudra.", "İçi: açık krem PEVA. Lastik: krem.", "Mini kese: şeffaf.", "Fermuar başlıkları: açık altın metal."],
    pieces=[
        P("M1", "Ön yüz (kapak)", 28, 22, [("imper", 1), ("peva", 1)], "Etiket dışta sağ altta; file cepler astarın üstünde.", rt=5, rb=3,
          extra='<rect x="20.5" y="17" width="4.5" height="2" class="pl"/>' + txt(19, 16, "etiket")),
        P("M2", "Arka yüz", 28, 22, [("imper", 1), ("peva", 1)], "Sap üst dikişe; ilmek lastiği astara, ortası alttan 8 cm yukarıda (kesim ölçüsünde).", rt=5, rb=3,
          extra='<rect x="1" y="12.5" width="26" height="3" class="pl"/>' + "".join(fold(x, 12.5, x, 15.5) for x in (2, 6, 10, 14, 18, 22, 26))
                + txt(14, 11, "6 ilmek (astarda)") + K.dot(5, 1.5) + K.dot(23, 1.5) + txt(14, 3.5, "sap uçları")),
        P("M3", "Kapak körüğü (dar)", 58.6, 5, [("imper", 1), ("peva", 1)], "Üst ve iki yan. Fermuarın ön tarafı; bitmiş en 3 cm.",
          extra=txt(29.3, 3, "fermuar kenarı ↓")),
        P("M4", "Gövde körüğü (geniş)", 58.6, 8, [("imper", 1), ("peva", 1)], "Üst ve iki yan. Fermuarın arka tarafı; bitmiş en 6 cm.",
          extra=txt(29.3, 3, ZIP)),
        P("M5", "Alt körük (taban)", 32.3, 12, [("imper", 1), ("peva", 1)], "Tek parça. Kat çizgisi kitap gibi açılma yeridir.",
          extra=fold(0, 4.5, 32.3, 4.5) + txt(16, 3.3, "ön: kapak tarafı") + txt(16, 8.5, "arka: levha tarafı")),
        P("M6", "Yüz köpüğü", 25.6, 19.6, [("kopuk4", 2)], "Ön ve arka yüzde kumaş ile astar arasına. Dikiş payı yok.", rt=3.8, rb=1.8, sa=0),
        P("M7", "Taban levhası", 21.5, 5.5, [("levha", 1)], "Alt körükte kat çizgisinin arkasına. Dikiş payı yok.", rt=.5, rb=.5, sa=0),
        P("M8", "Üst file cep", 28, 10, [("file", 1)], "Üst kenar ve yanlar kapak dikişine girer. Ağzında 24 cm fermuar.", rt=5,
          extra=K.zip_line("M2,3 L26,3")),
        P("M9", "Alt file cep", 28, 13, [("file", 1)], "Yanlar ve alt kapak dikişine girer. Üst kenarındaki 24 cm fermuarın şeridi üst cebin altını kapatır.", rb=3,
          extra=K.zip_line("M2,1.5 L26,1.5")),
        P("M10", "Mini kese", 20, 14, [("tpu", 2)], "Bitmiş 18 × 12 cm. Üstte 18 cm fermuar.", rb=2,
          extra=K.zip_line("M1,2 L19,2")),
        P("M11", "Toz torbası", 42, 39, [("pamuk", 2)], "Bitmiş 40 × 35 cm; üstte 3 cm büzgü kanalı, kordonlu.",
          extra=fold(1, 4, 41, 4) + txt(21, 21, "spacehugo baskı")),
    ],
    strips=[
        ("Sap (dış kumaştan)", "imper", 10, 22, 1, "Dörde katlanır: bitmiş 2,5 cm"),
        ("Fitilli biye şeridi (dış kumaştan)", "imper", 2.5, 180, 1, "Kordon sarılır; ön ve arka yüz çevresi"),
        ("İlmek lastiği (krem)", None, 3, 32, 1, "6 ilmek; uçları yan dikişe girer"),
        ("İç dikiş biyesi (hazır, krem)", None, 2, 210, 1, "İç dikiş payları"),
    ],
    hw=[
        ("Ana fermuar, su itici spiral, pudra", "59 cm, 2 sürgü (kafa kafaya) × 1"),
        ("Fermuar çekeceği, açık altın metal", "2"),
        ("File cep fermuarı no.3, spiral, krem", "24 cm × 2"),
        ("Mini kese fermuarı no.3, spiral", "18 cm × 1"),
        ("Küçük çekecek, açık altın", "3"),
        ("Biye kordonu Ø3 mm", "180 cm"),
        ("Ton sür ton kumaş etiket 4,5 × 2 cm, \"spacehugo\"", "1"),
        ("Bakım ve içerik etiketi (saten, Türkçe)", "1"),
        ("Pamuk kordon Ø5 mm (toz torbası)", "110 cm"),
    ],
    how=[
        ("Kes", "Parçaları cetvelle çiz, kes. Köpüğü ön ve arka yüzde kumaş ile astar arasına koy, kenardan 0,5 cm teyelle.", "makyaj/01_makyaj_on"),
        ("Kapak cepleri", "File ceplere fermuarı dik, kapak astarının üstüne yerleştir, kenardan teyelle. Etiketi dışta sağ alta dik.", "makyaj/02_makyaj_ic"),
        ("İlmekler ve sap", "Lastiği arka astara 7 yerden dikip 6 ilmek yap. Sapı arka yüzün üst kenarına teyelle.", "makyaj/14_makyaj_dolu"),
        ("Fermuar", "Fermuarı dar ve geniş körüğün arasına dik; iki sürgü karşılıklı olsun.", "makyaj/07_makyaj_fermuar"),
        ("Körük ve taban", "Körüğün iki ucunu alt körüğe dik, halka yap. Levhayı kat çizgisinin arkasına, astar ile kumaş arasına koy ve çevresinden sabitle.", "makyaj/05_makyaj_yan"),
        ("Birleştir", "Biyeyi iki yüzün çevresine teyelle. Körüğü önce ön yüze, fermuarı açıp arka yüze dik. İç payları biyele.", "makyaj/04_makyaj_arka"),
        ("Mini kese", "İki TPU parçaya fermuarı dik, çevresini birleştirip ters çevir.", "makyaj/10_makyaj_kese"),
        ("Kontrol", "Ölç: 26 × 20 × 10 cm. Çanta dik duruyor, kitap gibi tamamen açılıyor, fermuar takılmıyor. Ütü yok.", "makyaj/13_makyaj_bos"),
    ],
    pack=dict(
        contents=["Çanta (mini kese içinde)", "Logolu toz torbası (40 × 35 cm)"],
        box="<b>Kutu yok.</b> Çanta toz torbasına girer, dışı küçük, opak plastik poşettir.",
        steps=["Mini keseyi çantanın içine koy. Çanta biçimini korusun diye kâğıt dolgu koy; fermuarı sonuna kadar kapat.",
               "Çantayı logolu toz torbasına koy, büzgüsünü çek.",
               "Küçük, opak, yapışkan kapaklı dış poşete koy ve kapat. Kargo etiketi poşete yapıştırılır."],
        specs=[("Toz torbası", "Pamuk 200 g/m², büzgülü, tek renk \"spacehugo\" baskı, 40 × 35 cm."),
               ("Dış poşet", "40 × 50 cm, yapışkan kapaklı, opak, 80–100 mikron."),
               ("Dolgu", "Asitsiz ince kâğıt, 3–4 yaprak.")],
        checks=["26 × 20 × 10 cm, köşeler ezik değil.", "Mini kese çantanın içinde.", "İçi temiz, fermuarlar takılmıyor.", "Pakette kozmetik ürünü yok."]),
)
BAGS = [YEMEK, ILAC, BEBEK, MAKYAJ]
STEPS_PACK = ["Çantayı logolu toz torbasına koy, büzgüsünü çek.",
              "Köşeler ezilmesin diye torbanın üstünü bir kat balonlu naylonla sar.",
              "Hepsini kalın, opak, yapışkan kapaklı dış poşete koy ve kapat. Kargo etiketi poşete yapıştırılır."]


def pack_steps(b):
    return b["pack"].get("steps") or [b["pack"]["first"], b["pack"]["strap"]] + STEPS_PACK


def mats(b):
    net = {}
    for p in b["pieces"]:
        for m, n in p["mats"]:
            net[m] = net.get(m, 0) + p["w"] * p["h"] * n
    for _, m, w, l, n, _ in b["strips"]:
        if m:
            net[m] = net.get(m, 0) + w * l * n
    rows = []
    for m, (name, _, _, waste) in MAT.items():
        if m in net:
            a = net[m] / 10000
            buy = a * (1 + waste)
            amount = f"{max(buy, .01):.2f} m²" if m == "levha" else f"{max(buy / (ROLL / 100), .01):.2f} m"
            rows.append((name, f"{a:.2f} m²".replace(".", ","), f"%{round(waste * 100)}", amount.replace(".", ",")))
    return rows


MATS_NOTE = ("Net: kesim ölçüleri × adet. Metre: 140 cm enli top. Fire payı ve top eni tahmindir; "
             "üretici kendi kesimine göre teyit eder. İnce şeritler eklenerek kesilir.")


def mat_table(b):
    rows = "".join(f'<tr><td>{E(a)}</td><td class="n">{c}</td><td class="n">{d}</td><td class="n"><b>{e}</b></td></tr>' for a, c, d, e in mats(b))
    return ('<div class="tbl"><table><thead><tr><th>Malzeme</th><th class="n">Net</th><th class="n">Fire (tahmin)</th>'
            f'<th class="n">Alınacak</th></tr></thead><tbody>{rows}</tbody></table></div>')


def count(p):
    return max(n for _, n in p["mats"])


def names(p):
    return " + ".join(f'{MAT[m][0].split(" (")[0]} × {n}' for m, n in p["mats"])


def card(p):
    note = f"<ul><li>{E(p['note'])}</li></ul>" if p["note"] else ""
    wide = " wide" if p["w"] > 40 else ""
    return (f'<article class="pc{wide}"><header><b class="code">{p["code"]}</b><div><h3>{E(p["name"])}</h3><span class="mat">{E(names(p))}</span></div>'
            f'<b class="cnt">{count(p)} ADET<small>KES</small></b></header>{draw(p)}{note}</article>')


def cutlist(b):
    rows = "".join(f'<tr><td><b>{p["code"]}</b></td><td>{E(p["name"])}</td><td>{tr(p["w"])} × {tr(p["h"])}</td><td>{E(names(p))}</td></tr>' for p in b["pieces"])
    return f'<div class="tbl"><table><thead><tr><th>Kod</th><th>Parça</th><th>Kesim (cm)</th><th>Malzeme × adet</th></tr></thead><tbody>{rows}</tbody></table></div>'


def strip_table(b):
    rows = "".join(f'<tr><td><b>{E(n)}</b></td><td>{tr(w)} × {tr(l)}</td><td class="n">{c}</td><td>{E(t)}</td></tr>' for n, _, w, l, c, t in b["strips"])
    return f'<div class="tbl"><table><thead><tr><th>Şerit</th><th>En × boy (cm)</th><th class="n">Adet</th><th>Not</th></tr></thead><tbody>{rows}</tbody></table></div>'


def image(b, ref):
    """Copy a photo to img/<bag>/ as a JPG of at most 900 px. None if the photo does not exist yet."""
    if not (PHOTOS / f"{ref}.png").exists():
        return None
    dst = R / "img" / b["key"] / (pathlib.Path(ref).name + ".jpg")
    dst.parent.mkdir(parents=True, exist_ok=True)
    im = Image.open(PHOTOS / f"{ref}.png").convert("RGB")
    im.thumbnail((900, 900))
    im.save(dst, quality=85)
    return f"img/{b['key']}/{dst.name}", im.size


def steps(b):
    out = []
    for i, (t, d, ref) in enumerate(b["how"], 1):
        found = image(b, ref)
        img = f'<img src="{found[0]}" alt="" width="{found[1][0]}" height="{found[1][1]}">' if found else ""
        li = "<li>" if found else '<li style="grid-template-columns:1fr">'
        out.append(f'{li}{img}<div><b>{i}. {E(t)}</b><p>{E(d)}</p></div></li>')
    return "".join(out)


def legend(b):
    used = dict.fromkeys(p["mats"][0][0] for p in b["pieces"])
    return "".join(f'<span><i style="background:{MAT[m][1] if not MAT[m][1].startswith("url") else "repeating-linear-gradient(45deg,#bbb 0 1px,#fff 1px 4px)"};border-color:{MAT[m][2]}"></i>{E(MAT[m][0])}</span>' for m in used)


EXTRA_CSS = """
.steps img{max-height:260px;object-fit:contain}
.keep{break-inside:avoid}
@media print{h2{break-before:auto;break-after:avoid}h3{break-after:avoid}.pcs{grid-template-columns:1fr 1fr;gap:10px;align-items:start}
.pc{padding:10px 12px;min-width:0}.pc.wide{grid-column:1/-1}.pc svg{max-height:85mm}.pc h3{font-size:19px}.pc .code{font-size:22px;min-width:42px;height:42px}
.pc .cnt{font-size:16px;padding:5px 7px}.pc ul{font-size:13px}.steps li{grid-template-columns:150px 1fr;padding:8px}.steps img{max-height:185px}}
"""


def page(b):
    weight = f'<div><b>{b["weight"]}</b><span>boş çanta hedefi <span class="tag">öneri</span></span></div>' if b["weight"] else ""
    return f"""<!DOCTYPE html>
<html lang="tr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>Spacehugo · {b["title"]} basit kalıp</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@500;600&family=Jost:wght@400;500;600&display=swap">
<link rel="stylesheet" href="style.css">
<style>{K.CSS}{EXTRA_CSS}</style>
</head>
<body>
{K.NAV}
<div class="wrap">
<h1>{b["title"]}: basit kalıp</h1>
<p class="lead">Ölçüyü cetvelle çiz, kes. Kesik çizgi dikiş yeri. Ölçüler santimetre, <b>1 cm dikiş payı dahil</b>.</p>
<div class="big"><div><b>{b["size"]}</b><span>{b["size_label"]}</span></div><div><b>1 cm</b><span>dikiş payı</span></div><div><b>{len(b["pieces"])}</b><span>parça türü</span></div>{weight}</div>
<div class="rule"><b>Katı kurallar</b><p>{b["rule"].replace("<b>", "<strong>").replace("</b>", "</strong>")}</p></div>
<button class="print" type="button" onclick="print()">Yazdır</button>
<div class="legend">{legend(b)}<span><svg width="34" height="10"><line x1="0" y1="5" x2="34" y2="5" stroke="#222" stroke-dasharray="6 5"/></svg> dikiş / katlama</span><span><svg width="34" height="10"><line x1="0" y1="5" x2="34" y2="5" stroke="#B8892E" stroke-width="3" stroke-dasharray="5 3"/></svg> fermuar yeri</span></div>

<h2>Parçalar</h2>
<div class="pcs">{"".join(card(p) for p in b["pieces"])}</div>

<div class="keep"><h2>Kesim listesi</h2>
{cutlist(b)}</div>
<div class="keep"><h3>Şeritler</h3>
{strip_table(b)}</div>

<div class="keep"><h2>Malzeme ve aksesuar (1 çanta)</h2>
{mat_table(b)}
<p class="fine">{MATS_NOTE}</p></div>
<div class="keep"><h3>Aksesuar</h3><ul>{"".join(f"<li><b>{E(a)}:</b> {E(c)}</li>" for a, c in b["hw"])}</ul></div>

<h2>Dikim sırası</h2>
<ol class="steps">{steps(b)}</ol>
<p class="note">İlk numune için. Ölçüler numunede denenip düzeltilir.</p>
</div>
<svg width="0" height="0" style="position:absolute"><defs>
<pattern id="mesh" width="6" height="6" patternUnits="userSpaceOnUse"><rect width="6" height="6" fill="#ECECEC"/><path d="M0 0H6M0 0V6" stroke="#9A9A9A" stroke-width="1"/></pattern>
<marker id="a" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#222"/></marker>
</defs></svg>
</body>
</html>
"""


for _b in BAGS:
    (R / f"kalip-{_b['key']}.html").write_text(page(_b))

if __name__ == "__main__":
    for b in BAGS:
        print(b["title"])
        for row in mats(b):
            print("  ", " | ".join(row))
