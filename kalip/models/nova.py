"""Nova (ex-Belem): diaper backpack that opens fully, 420 H x 300 W x 160 D.
v2 premium (2026-12-14): 2 cm wider and 1 cm deeper than the 2022 catalogue (42x28x15) for ~20 L; recycled
nylon twill with konyak vegan-leather handles, wrap, tabs and pulls; signature oat lining.
Construction from the catalogue and listing photos: box body; the main zipper runs in the seam between
the front panel and the gusset from 60 mm above the bottom on each side over the top ("tam açılır
kapak"); a zip-around front pocket with rounded corners; open side bottle pockets; two webbing top
handles joined by a leather-look grip; D-rings at the sides for a shoulder strap; backpack straps.
Inside (catalogue): 8 pockets, one hidden zip pocket, one thermal pocket."""
import signature
from core import Piece, rect
from parts import (SA, Seams, boxed_body, box_pocket, self_lined_pocket, flat_piece, foam, zipper)

W, H, D = 300, 420, 160
RT, RB, HZ = 40, 30, 60
PW, PH, PR, PD, PHZ = 230, 300, 30, 30, 40       # front pocket face, depth, zip down to 40 mm
PX, PY = 35, 40


def build():
    s = Seams()
    pieces, info = boxed_body("N", W, H, D, RT, RB, HZ, "edge",
                              [("shell", 1), ("lining", 1), ("tela", 1)], [("shell", 1), ("lining", 1)],
                              [("shell", 1), ("lining", 1)], s)
    front, back, up, lo = pieces
    up.name = "Üst körük (ana fermuar ön kenarda)"
    comp, comp_zip = box_pocket("NC", "Ön cep", PW, PH, PR, PR, PD, PHZ, PX, PY, front,
                                [("shell", 1), ("lining", 1)], [("shell", 1), ("lining", 1)], s)
    comp[0].box_mark("etiket", 15, 15, 45, 22)
    pieces += comp

    # side bottle pockets on the upper gusset, from its start (right side) and end (left side),
    # sitting on the back two thirds of the gusset so they stay clear of the zipper at the front edge
    side = self_lined_pocket("N5", "Yan biberon cebi", 100, 160, [("shell", 2)], pleat=15,
                             note="Ağızda 20 mm lastik kanalı")
    up.box_mark("yan cep (sağ)", 0, 0, 160, 100)
    up.box_mark("yan cep (sol)", info["upper"] - 160, 0, 160, 100)
    # D-ring tabs on both sides, 330 mm above the bottom -> 270 mm along the upper gusset from each end
    for x in (270, info["upper"] - 270):
        up.box_mark("D halka kulağı", x - 12.5, D / 2 - 15, 25, 30)
    pieces.append(side)

    # the main zipper runs in the front panel's top seam, so the front handle is box-X stitched onto the
    # front panel face below it; the back handle goes into the back panel's top seam
    for x in (W / 2 - 50, W / 2 + 50):
        front.box_mark("ön sap (yüzeye kutu-çarpı)", x - 19, H - 75, 38, 30)
        back.box_mark("arka sap", x - 19, H - 30, 38, 30)
    for x in (W / 2 - 55, W / 2 + 55):
        back.box_mark("askı üst", x - 12.5, H - 60, 25, 30)
    for x in (25, W - 50):
        back.box_mark("alt bağlantı", x, 0, 25, 30)

    back_foam = foam("N6", "Sırt dolgusu", back, [("foam5", 1)])
    strap = Piece("N7", "Sırt askısı", rect(65, 400, rb=30, rt=10), [("shell", 4)], SA, mirror=True,
                  note="Her askı için iki kat")
    strap_foam = Piece("N8", "Askı dolgusu", rect(65, 400, rb=30, rt=10), [("eva8", 2)], 0.0, note="Dikiş payı yok")
    board = flat_piece("N9", "Taban levhası", W - 12, D - 12, [("board", 1)], r=8, sa=0.0, grain=None,
                       note="Bitmiş taban − 12 mm")
    # interior, 8 pockets in all: organiser 3 + zip 1 on the back lining, 2 on the front lining
    # (one thermal), 2 elastic bottle pockets on the gusset lining
    organiser = flat_piece("N10", "İç organizer (3 bölme)", 360, 180, [("lining", 1)],
                           note="Arka astar; üstte 20 mm lastik, altta pliler")
    for x in (120, 240):
        organiser.mark("bölme dikişi", [(x, 0), (x, 180)], closed=False)
    hidden = self_lined_pocket("N11", "Gizli fermuarlı cep torbası", 220, 160, [("lining", 1)],
                               note="Arka astarın üstünde, 200 mm #3 fermuar", zip_bag=True)
    thermal = flat_piece("N12", "Termal cep", 200, 180, [("lining", 1), ("foil", 1)],
                         note="Ön astara; folyo kat içte, üstte lastik")
    slip = self_lined_pocket("N13", "Ön astar düz cep", 200, 160, [("lining", 1)])
    inner_bottle = self_lined_pocket("N14", "İç yan biberon cebi", 110, 160, [("lining", 2)], pleat=15,
                                     note="Körük astarının iki yanına")
    pieces += [back_foam, strap, strap_foam, board, organiser, hidden, thermal, slip, inner_bottle]

    strips = [
        dict(name="Sap", material="Konyak vegan deri, iki kat + 6 mm EVA, kenarları boyalı (bitmiş 30 mm)",
             size="70 × 380 mm", qty=2,
             note="Arka sap uçları 30 mm arka panel üst dikişine; ön sap uçları ön panelin yüzüne, fermuarın 35 mm altına"),
        dict(name="Sap tutamağı", material="Konyak vegan deri, kenarları boyalı", size="110 × 80 mm", qty=1,
             note="İki sapı sarar, 2 çıtçıtla kapanır"),
        dict(name="D halka kulağı", material="Konyak vegan deri, kenarları boyalı", size="25 × 80 mm", qty=2,
             note="Körüğün iki yanında"),
        dict(name="Omuz askısı", material="Kolon 38 mm, gövde rengi; uçlarda konyak vegan deri", size="38 × 1350 mm", qty=1,
             note="Ayarlanabilir 750–1300 mm"),
        dict(name="Askı ayar kolonu", material="Kolon 25 mm", size="25 × 450 mm", qty=2, note=""),
        dict(name="Alt bağlantı kolonu", material="Kolon 25 mm", size="25 × 80 mm", qty=2, note="Taban dikişine"),
        dict(name="Fermuar çekeceği", material="Vegan deri, taba", size="12 × 60 mm", qty=5,
             note="Her sürgüye bir (ana 2, ön cep 2, gizli cep 1)"),
        dict(name="Yan cep lastiği", material="Lastik 20 mm", size="20 × 80 mm", qty=2, note="0,6 × 130 mm"),
        dict(name="Organizer lastiği", material="Lastik 20 mm", size="20 × 325 mm", qty=1, note="0,9 × 360 mm"),
    ]
    hardware = [
        dict(name="Ana fermuar", spec=f"#8 spiral, {zipper(info['zip_seam']):.0f} mm, 2 sürgü", qty=1,
             note=f"Tam açılır; dikiş boyu {info['zip_seam']:.0f} mm"),
        dict(name="Ön cep fermuarı", spec=f"#5 spiral, {zipper(comp_zip):.0f} mm, 2 sürgü", qty=1,
             note=f"Dikiş boyu {comp_zip:.0f} mm"),
        dict(name="Gizli cep fermuarı", spec="#3 spiral, 240 mm", qty=1, note="Açıklık 200 mm"),
        dict(name="D halka", spec="25 mm metal, nikel", qty=2, note=""),
        dict(name="Fırdöndü kanca", spec="38 mm metal, nikel", qty=2, note="Omuz askısı"),
        dict(name="Ayar tokası (slider)", spec="38 mm metal", qty=1, note="Omuz askısı"),
        dict(name="Ayar tokası", spec="25 mm plastik", qty=2, note="Sırt askıları"),
        dict(name="Çıtçıt", spec="Metal, 12 mm", qty=2, note="Sap tutamağı"),
        dict(name="Marka etiketi", spec="Spacehugo etiket 45 × 22 mm", qty=1, note="Ön cep sol alt"),
        dict(name="Bakım ve içerik etiketi", spec="Saten baskı, Türkçe", qty=1, note=""),
    ]
    pom = [
        ("Yükseklik (taban → tepe, sap hariç)", H, 5),
        ("Genişlik", W, 5),
        ("Derinlik (körük)", D, 5),
        ("Ön cep (genişlik × yükseklik × derinlik)", f"{PW} × {PH} × {PD}", 3),
        ("Ana fermuar dikiş boyu", round(info["zip_seam"]), 10),
        ("Sap boşluğu", 110, 10),
        ("D halka yüksekliği (tabandan)", 330, 5),
        ("Yan cep yüksekliği", 160, 3),
        ("Omuz askısı en kısa / en uzun", "750 / 1300", 10),
    ]
    sequence = [
        "Kesim ve tela: ön panele tela; çıtları açın.",
        "Ön cep: ön yüze etiketi dikin; fermuarlı körüğe fermuarı, körükleri halkaya, halkayı ön yüze dikin; "
        "körüğün arka kenarını ön paneldeki yerleşime çevirme dikişle (6 mm) dikin. Ön cep astarını kapatın.",
        "Yan cepler: lastik kanalı, pliler; üst körükteki işaretlere teyel. D halka kulaklarını işaretlere dikin.",
        "Saplar: ön sabın uçlarını ön panelin yüzündeki işaretlere kutu-çarpı dikişle dikin (fermuar dikişine "
        "girmez); arka sabın uçlarını arka panel üst kenarına teyelleyin. Tutamak sonradan takılır.",
        "Arka panel: askı üst uçları ve alt bağlantı kolonları; sırt dolgusu astar ile panel arasına.",
        "Askılar: iki kat + EVA, çevre dikişi, ortada iki sıra dikiş, ayar kolonu, punteriz.",
        "Ana fermuar: üst körüğün ön kenarına ve ön panelin üst bölgesine dikin (60 mm'den 60 mm'ye).",
        "Körük halkası: üst ve alt körüğü birleştirip arka panele, sonra ön panele (alt bölge) dikin.",
        "Astar: organizer, gizli fermuarlı cep, termal cep, düz cep ve iç biberon ceplerini astar parçalarına "
        "dikin; astar gövdeyi dikip fermuar kenarlarından kapatın. Taban levhası astarın altına.",
        "Kontrol: ölçüler, fermuarın tam açılması, sap ve askı punterizleri.",
    ]
    assumptions = [
        "Köşe yarıçapları (üst 40, alt 30 mm) ve ana fermuarın 60 mm'ye kadar inmesi fotoğraftan tahmin.",
        "Ön cep 230 × 300 × 30 mm fotoğraf oranından; arka yüz ve askılar fotoğrafta net görünmüyor.",
        "8 iç cebin dağılımı katalogdaki sayıya göre önerildi; eski ürünün iç düzeni bilinmiyor.",
    ]
    assumptions.append("v2: gövde 42 × 30 × 16 cm (2022 kataloğu 42 × 28 × 15); saplar dokuma kolon yerine "
                       "dolgulu konyak vegan deri.")
    data = dict(pieces=pieces, seams=s, info=info, strips=strips, hardware=hardware, pom=pom,
                sequence=sequence, assumptions=assumptions)
    return signature.apply(data, "N", W, RB, D, lo, "shell", kind="backpack", base_trim=True, weight_g=1000,
                           zips=5, H=H, back=back)
