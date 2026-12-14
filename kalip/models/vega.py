"""Vega (ex-Mazarine): PU leather dome backpack, 420 H x 300 W x 170 D (catalogue "30cm x 42cm x 17cm";
the photo proportions fit 42 high, 30 wide). Set: changing pad 730 x 340, mini clutch 160 x 130,
wet bag 270 x 190 (catalogue). Construction from the catalogue photos: dome front and back panels,
a split zip gusset over the top, a full-width front zip pocket on the lower front with a tassel puller,
open side pockets, a key hook on the right for the clutch. Back and straps are not visible in the photos."""
import signature
from core import Piece, rect
from parts import (SA, Seams, boxed_body, self_lined_pocket, flat_piece, foam, binding_length, zipper)

W, H, D = 300, 420, 170
RT, RB, HZ = 130, 40, 230
POCKET_H = 230


def build():
    s = Seams()
    pieces, info = boxed_body("V", W, H, D, RT, RB, HZ, "split",
                              [("pu", 1), ("lining", 1), ("tela", 1)], [("pu", 1), ("lining", 1)],
                              [("pu", 2), ("lining", 2)], s, chain=6.5)   # #5 metal chain
    front, back, up, lo = pieces
    lo.cuts = [("pu", 1), ("lining", 1)]

    # full-width front pocket: same outline as the lower front, sides and bottom caught in the gusset seam
    pocket = Piece("V5", "Ön cep paneli", rect(W, POCKET_H, rb=RB), [("pu", 1), ("lining", 1)], SA,
                   note="Yan ve alt kenarı gövde dikişine girer; üst kenarda fermuar")
    for pt, n in (((0, RB), (-1, 0)), ((RB, 0), (0, -1)), ((W / 2, 0), (0, -1)), ((W - RB, 0), (0, -1)),
                  ((W, RB), (1, 0))):
        pocket.notches.append((pt, n))
    front.mark("ön cep fermuar çizgisi", [(30, POCKET_H + 15), (W - 30, POCKET_H + 15)], closed=False)
    front.mark("", [(0, POCKET_H), (W, POCKET_H)], closed=False)
    s.add("Ön cep alt kısmı = ön panelin aynı bölgesi",
          pocket.outline.between((0, POCKET_H), (W, POCKET_H)),
          front.outline.between((0, POCKET_H), (W, POCKET_H)))
    front.box_mark("logo kabartma", W / 2 - 25, H - 120, 50, 15)

    side = self_lined_pocket("V6", "Yan cep", 150, 160, [("pu", 2)], pleat=15,
                             note="PU: ağız kenarı katlanıp 6 mm'den dikilir; lastik yok")
    side_len = HZ - RB
    lo.box_mark("yan cep", 12, 10, 160, 150)       # mouth 12 mm below the zip-gusset seam
    lo.box_mark("yan cep", info["lower"] - 172, 10, 160, 150)
    for x in (W / 2 - 35, W / 2 + 15):
        back.box_mark("üst sap", x, H - 30, 20, 30)
    up.box_mark("kanca kulağı (sağ)", 70, 10, 25, 30)

    for x in (W / 2 - 55, W / 2 + 55):
        back.box_mark("askı üst", x - 12.5, H - 70, 25, 30)
    for x in (30, W - 55):
        back.box_mark("alt bağlantı", x, 0, 25, 30)
    back_foam = foam("V7", "Sırt dolgusu", back, [("foam5", 1)])
    strap = Piece("V8", "Sırt askısı", rect(60, 380, rb=25, rt=10), [("pu", 4)], SA, mirror=True,
                  note="Her askı için iki kat")
    strap_foam = Piece("V9", "Askı dolgusu", rect(60, 380, rb=25, rt=10), [("eva8", 2)], 0.0, note="Dikiş payı yok")
    board = flat_piece("V10", "Taban levhası", W - 12, D - 12, [("board", 1)], r=10, sa=0.0, grain=None,
                       note="Bitmiş taban − 12 mm")
    organiser = flat_piece("V11", "İç organizer (3 bölme)", 380, 170, [("lining", 1)],
                           note="Arka astar; üstte lastik")
    for x in (127, 253):
        organiser.mark("bölme dikişi", [(x, 0), (x, 170)], closed=False)
    zip_bag = self_lined_pocket("V12", "İç fermuarlı cep torbası", 220, 150, [("lining", 1)],
                                note="Ön astara; 200 mm #3 fermuar", zip_bag=True)
    pieces += [pocket, side, back_foam, strap, strap_foam, board, organiser, zip_bag]

    # the set
    pad = Piece("V13", "Alt açma pedi", rect(340, 730, rb=40, rt=40), [("tpu", 1), ("pu", 1)], 0.0,
                note="Kenarlar 25 mm biye; üst yüz su geçirmez kumaş")
    pad_foam = Piece("V14", "Alt açma pedi dolgusu", rect(320, 710, rb=30, rt=30), [("memfoam", 1)], 0.0,
                     note="Ped − 10 mm her kenardan")
    for y in (243, 487):
        pad.mark("katlama", [(0, y), (340, y)], closed=False)
    clutch = Piece("V15", "Mini el çantası (ön/arka)", rect(160, 130, rb=15), [("pu", 2), ("lining", 2)], SA,
                   note="Üst kenarda 160 mm fermuar")
    wet = Piece("V16", "Kirli çantası (ön/arka)", rect(270, 190, rb=20), [("pu", 2), ("tpu", 2)], SA,
                note="İç yüz su geçirmez; üstte fermuar")
    pieces += [pad, pad_foam, clutch, wet]

    pad_bind = binding_length(pad.outline.length())
    strips = [
        dict(name="Üst sap", material="Vegan deri şerit, içi Ø8 kordon", size="50 × 300 mm", qty=1,
             note="Bitmiş Ø ~13 mm; uçları arka panelin tepesine, ortanın 25 mm iki yanına"),
        dict(name="Mini el çantası kulağı", material="Vegan deri", size="20 × 50 mm", qty=1,
             note="D halkadan geçip katlanır, mini el çantasının yan dikişine girer"),
        dict(name="Askı üst kolonu", material="Kolon 25 mm, gövde rengi", size="25 × 120 mm", qty=2, note=""),
        dict(name="Askı ayar kolonu", material="Kolon 25 mm, gövde rengi", size="25 × 450 mm", qty=2, note=""),
        dict(name="Çekecek deri kuyruğu", material="Vegan deri, kenarları boyalı", size="12 × 70 mm", qty=6,
             note="Püskül yerine; ucunda gravürlü açık altın metal kapak"),
        dict(name="Alt bağlantı kolonu", material="Vegan deri 25 mm", size="25 × 80 mm", qty=2, note="Taban dikişine"),
        dict(name="Kanca kulağı", material="Vegan deri", size="25 × 80 mm", qty=1, note="Sağ körükte, mini el çantası için"),
        dict(name="Püskül", material="Vegan deri, ince kesilmiş", size="100 × 120 mm", qty=4,
             note="Ana fermuar 2, ön cep 1, mini el çantası 1"),
        dict(name="Ped biyesi", material="Biye 25 mm, vegan deri ya da kumaş", size=f"25 × {pad_bind:.0f} mm", qty=1,
             note="Alt açma pedi çevresi"),
        dict(name="Ped kapama", material="Vegan deri kayış + gizli mıknatıs", size="20 × 180 mm", qty=1,
             note="Katlanmış pedi tutar (varsayım)"),
    ]
    hardware = [
        dict(name="Ana fermuar", spec=f"#5 metal dişli, altın, {zipper(info['zip_seam']):.0f} mm, 2 sürgü", qty=1,
             note=f"Dikiş boyu {info['zip_seam']:.0f} mm"),
        dict(name="Ön cep fermuarı", spec="#5 metal dişli, altın, 280 mm", qty=1, note="Açıklık 240 mm"),
        dict(name="İç cep fermuarı", spec="#3 spiral, 240 mm", qty=1, note=""),
        dict(name="Mini el çantası fermuarı", spec="#3 metal, altın, 200 mm", qty=1, note=""),
        dict(name="Kirli çantası fermuarı", spec="#5 spiral, 310 mm", qty=1, note=""),
        dict(name="Fırdöndü kanca", spec="20 mm, altın", qty=1, note="Mini el çantası körük kulağına takılır"),
        dict(name="D halka", spec="20 mm, altın", qty=1, note="Mini el çantası kulağında; kanca buna takılır"),
        dict(name="Ayar tokası", spec="25 mm metal, altın", qty=2, note="Sırt askıları"),
        dict(name="Marka", spec="Kabartma logo (sıcak baskı), ön panel üst", qty=1, note="Eski üründe de kabartma vardı"),
        dict(name="Kenar boyası", spec="PU kenar boyası, renge uygun", qty=1, note="Askı ve kulak kenarları"),
        dict(name="Bakım ve içerik etiketi", spec="Saten baskı, Türkçe", qty=1, note=""),
    ]
    pom = [
        ("Yükseklik (taban → tepe)", H, 5),
        ("Genişlik", W, 5),
        ("Derinlik (körük)", D, 5),
        ("Ön cep yüksekliği", POCKET_H, 3),
        ("Ana fermuar dikiş boyu", round(info["zip_seam"]), 10),
        ("Alt açma pedi", "730 × 340", 5),
        ("Mini el çantası", "160 × 130", 3),
        ("Kirli çantası", "270 × 190", 3),
    ]
    sequence = [
        "Kesim: PU parçaları tek kat kesilir (desen yönü aynı); ön panele tela. Askı ve kulak kenarlarına kenar boyası.",
        "Ön panel: kabartma logo; ön cep fermuarını ön cep panelinin üst kenarına ve ön paneldeki çizgiye dikin, "
        "cep astarını arkadan kapatın. Cep paneli yan ve alt kenarından ön panele teyellenir.",
        "Yan cepler: ağız kenarı katlanıp dikilir, pliler bastırılır, alt körükteki işaretlere teyellenir.",
        "Fermuar körüğü: metal fermuarı iki yarım arasına dikin; kanca kulağını sağ işarete.",
        "Körük halkası: fermuar körüğü ile alt körüğü uçlardan birleştirin.",
        "Arka panel: askı üst uçları, alt bağlantı kolonları, sırt dolgusu; askıları ayrıca hazırlayın (PU + EVA).",
        "Üst sap: uçlarını arka panelin tepesindeki işaretlere teyelleyin, punteriz.",
        "Gövde: halkayı ön panele (cep paneliyle birlikte), sonra arka panele dikin; köşe çıtlarını eşleyin.",
        "Astar: organizer ve iç fermuarlı cep; astar gövdeyi dikip fermuar kenarından kapatın.",
        "Set: alt açma pedi (TPU + köpük + PU, çevresi biye); mini el çantası (yan dikişe D halka kulağı alınır) ve kirli çantası fermuarlı torba.",
        "Kontrol: ölçüler, fermuar, punterizler, PU yüzeyde iz ve çizik.",
    ]
    assumptions = [
        "Arka yüz, askılar ve iç düzen fotoğrafta görünmüyor; standart sırt çantası düzeni önerildi.",
        "Kubbe üst köşe yarıçapı 130 mm ve fermuarın yanlarda 230 mm'ye inmesi fotoğraftan tahmin.",
        "Alt açma pedinin malzemesi (TPU yüz + 5 mm köpük) öneridir; eski ürünün pedi görülmedi.",
    ]
    assumptions.append("v2: püsküller kaldırıldı, yerine ince deri çekecek kuyrukları; alt açma pedi hafızalı köpüklü.")
    data = dict(pieces=pieces, seams=s, info=info, strips=strips, hardware=hardware, pom=pom,
                sequence=sequence, assumptions=assumptions)
    return signature.apply(data, "V", W, RB, D, lo, "pu", kind="backpack", mat=False, weight_g=1200, zips=6, H=H, back=back)
