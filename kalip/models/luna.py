"""Luna and Luna Lux (ex-Bosphore): diaper backpack, 400 H x 300 W x 170 D.
v2 premium (2026-12-14): taller than the 2022 catalogue size (35x30x16) to reach ~20 L like the premium
backpacks studied (39-44 cm high); the external USB jack is replaced by an inner power-bank pocket with a
hidden cable exit; Luna Lux in microfibre vegan leather, Luna in recycled nylon twill with leather trims.
Same body; Luna in 600D polyester, Luna Lux in PU. Construction from the listing photos:
- main body: back panel and front panel joined by a 90 mm gusset; the main zipper sits in the seam
  between the front panel and the upper gusset (piped), from 200 mm on each side over the top, so the
  front opens forwards (the lid look in the photos);
- front compartment: a 70 mm deep zip-around box pocket on the lower front, with two insulated bottle
  sleeves and a phone slot inside and a horizontal zip pocket on its face;
- open side pockets, a hidden cable exit on the right, padded back with an air-mesh band and a trolley
  sleeve, padded detachable straps (side-release buckles at the top), top handle.
Total depth 100 + 70 = 170 mm (70 mm so a Ø65 bottle fits the front compartment)."""
import signature
from core import Piece, rect, circle
from parts import (SA, Seams, boxed_body, box_pocket, self_lined_pocket, flat_piece, foam, binding_length, zipper,
                   gusset_strip)

W, H = 300, 400
DM, DP = 100, 70              # main gusset, front compartment depth
RT, RB, HZ = 90, 30, 230
PW, PH, PRT, PRB, PHZ = 280, 200, 25, 25, 30      # front compartment face
PX, PY = 10, 8


def build(lux=False):
    sh = "pu" if lux else "shell"
    s = Seams()
    pieces, info = boxed_body("L", W, H, DM, RT, RB, HZ, "edge",
                              [(sh, 1), ("lining", 1), ("tela", 1)], [(sh, 1), ("lining", 1)],
                              [(sh, 1), ("lining", 1)], s)
    front, back, up, lo = pieces
    up.name = "Üst körük (ana fermuar ön kenarda)"

    # front compartment on the front panel
    comp, comp_zip = box_pocket("LC", "Ön bölme", PW, PH, PRT, PRB, DP, PHZ, PX, PY, front,
                                [(sh, 1), ("lining", 1)], [(sh, 1), ("lining", 1)], s)
    face = comp[0]
    face.box_mark("fermuarlı cep ağzı 180", (PW - 180) / 2, 110, 180, 8)
    face.box_mark("etiket", PW - 70, 18, 45, 22)
    pieces += comp

    pocket_bag = self_lined_pocket("L5", "Ön yüz fermuarlı cep torbası", 210, 95, [("lining", 1)],
                                   note="Fermuar ağzının arkasına; 180 mm #3 fermuar", zip_bag=True)
    sleeves = flat_piece("L6", "Biberon ve telefon cepleri (dış)", 400, 150, [("lining", 1)],
                         note="3 bölme: 2 biberon + telefon; alt kenarda pliler")
    sleeves_in = flat_piece("L7", "Biberon cepleri termal iç kat", 400, 150, [("foil", 1)],
                            note="L6 ile birlikte dikilir, folyo yüzü içe")
    for p in (sleeves, sleeves_in):
        for x in (130, 260):
            p.mark("bölme dikişi", [(x, 0), (x, 150)], closed=False)
    front.box_mark("biberon cepleri (ön bölme içinde)", PX + 10, PY + 15, 260, 130)
    pieces += [pocket_bag, sleeves, sleeves_in]

    # side pockets on the lower gusset ends (side region is HZ - RB = 170 mm long)
    side = self_lined_pocket("L8", "Yan cep", DM, 150, [(sh, 2)], pleat=15, note="Ağız kenarında 20 mm lastik kanalı")
    side_len = HZ - RB
    lo.box_mark("yan cep", 12, 0, 150, DM)          # mouth 12 mm below the zip-gusset seam
    lo.box_mark("yan cep", info["lower"] - 12 - 150, 0, 150, DM)
    pieces.append(side)

    # hidden cable exit from the inner power-bank pocket (no external USB jack in v2)
    up.drill((40, DM / 2))
    up.label((40, DM / 2 - 12), "kablo çıkışı Ø10")

    # back: foam, mesh band, trolley sleeve, strap anchors
    back_foam = foam("L9", "Sırt dolgusu", back, [("foam5", 1)])
    mesh = flat_piece("L10", "Sırt hava filesi bandı", W, 70, [("mesh", 1)], note="Arka panele y = 200 mm'de dikilir")
    sleeve = flat_piece("L11", "Bavul kolu geçişi", W, 105, [(sh, 1)],
                        note="Tek kat; üst ve alt kenar 10 mm kıvrılıp panele dikilir, ortası 12 mm kabarık kalır "
                             "(bavul kolu girsin); yanları körük dikişine")
    back.box_mark("hava filesi", 0, 200, W, 70)
    back.box_mark("bavul kolu geçişi", 0, 90, W, 80)
    for x in (W / 2 - 60, W / 2 + 60):
        back.box_mark("askı üst", x - 12.5, H - 30, 25, 30)
    for x in (30, W - 55):
        back.box_mark("alt bağlantı", x, 0, 25, 30)
    for x in (W / 2 - 40, W / 2 + 15):
        back.box_mark("üst sap", x, H - 30, 25, 30)
    strap = Piece("L12", "Sırt askısı", rect(70, 430, rb=30, rt=10), [(sh, 4)], SA, mirror=True,
                  note="Her askı için iki kat")
    strap_foam = Piece("L13", "Askı dolgusu", rect(70, 430, rb=30, rt=10), [("eva8", 2)], 0.0,
                       note="Dikiş payı yok")
    board = flat_piece("L14", "Taban levhası", W - 12, DM - 12, [("board", 1)], r=8, sa=0.0, grain=None,
                       note="Bitmiş taban − 12 mm")
    organiser = flat_piece("L15", "İç organizer cepleri", 380, 160, [("lining", 1)],
                           note="Arka astara; 3 bölme, üstte 20 mm lastik")
    for x in (127, 253):
        organiser.mark("bölme dikişi", [(x, 0), (x, 160)], closed=False)
    zip_bag = self_lined_pocket("L16", "İç fermuarlı cep torbası", 220, 140, [("lining", 1)],
                                note="Ön astara; 200 mm #3 fermuar", zip_bag=True)
    pieces += [back_foam, mesh, sleeve, strap, strap_foam, board, organiser, zip_bag]

    if not lux:
        body = Piece("L17", "Biberon taşıyıcı gövde", rect(230.6, 220), [(sh, 1), ("foil", 1)], SA,
                     note="Dikey kenarlar fermuara; Ø75 tabana dikilir (fermuar dişi 5 mm çevreyi tamamlar)")
        base = Piece("L18", "Biberon taşıyıcı taban", circle(75), [(sh, 1), ("foil", 1)], SA, grain=None)
        base.notch(("curve",), 0).notch(("curve",), 235.6 / 2)
        body.notch_mid(("bottom",))
        s.add("Biberon taşıyıcı: gövde alt kenarı + 5 mm fermuar = taban çevresi", body.outline.length({"bottom"}),
              base.outline.length(), -5.0)
        pieces += [body, base]

    pipe_len = front.outline.length() + face.outline.length() + 60
    col = "gövde renginde (ton sür ton)"
    strips = [
        dict(name="Biye (kordonlu)", material=f"3 mm kordonlu biye, {col}", size=f"{pipe_len:.0f} mm", qty=1,
             note="Ön panel ↔ körük dikişi ve ön bölme ön yüzünün çevresi"),
        dict(name="Üst sap", material="Vegan deri, dörde katlanır, içi 6 mm EVA", size="100 × 300 mm", qty=1,
             note="Bitmiş 25 mm, kenarları boyalı; uçları arka panelin üst kenarına"),
        dict(name="Askı üst kolonu", material="Kolon 25 mm", size="25 × 120 mm", qty=2,
             note="Üst dikişe girer; klips tokanın dişi tarafı"),
        dict(name="Askı klips kolonu", material="Kolon 25 mm", size="25 × 100 mm", qty=2,
             note="Askının tepesinde; klips tokanın erkek tarafı"),
        dict(name="Askı ayar kolonu", material="Kolon 25 mm", size="25 × 450 mm", qty=2,
             note="Askının alt ucundan ayar tokasına"),
        dict(name="Alt bağlantı kolonu", material="Kolon 25 mm", size="25 × 80 mm", qty=2,
             note="Arka panel alt kenarına, ayar tokasını tutar"),
        dict(name="Yan cep lastiği", material="Lastik 20 mm", size="20 × 85 mm", qty=2, note="0,6 × cep ağzı (140 mm)"),
        dict(name="Biberon cebi lastiği", material="Lastik 20 mm", size="20 × 240 mm", qty=1, note="0,6 × 400 mm; L6 üst kenarı"),
        dict(name="Organizer lastiği", material="Lastik 20 mm", size="20 × 340 mm", qty=1, note="0,9 × 380 mm; L15 üst kenarı"),
    ]
    metal = "açık altın"
    hardware = [
        dict(name="Ana fermuar", spec=f"#5 spiral, {zipper(info['zip_seam']):.0f} mm, 2 sürgü", qty=1,
             note=f"Ön panel ↔ üst körük, dikiş boyu {info['zip_seam']:.0f} mm"),
        dict(name="Ön bölme fermuarı", spec=f"#5 spiral, {zipper(comp_zip):.0f} mm, 2 sürgü", qty=1,
             note=f"Dikiş boyu {comp_zip:.0f} mm"),
        dict(name="Ön yüz cep fermuarı", spec="#3 spiral, 220 mm, 1 sürgü", qty=1, note="Açıklık 180 mm"),
        dict(name="İç cep fermuarı", spec="#3 spiral, 240 mm, 1 sürgü", qty=1, note="Açıklık 200 mm"),
        dict(name="Fermuar çekeceği", spec=f"Metal, {metal}, marka baskılı (varsayım)", qty=6 if lux else 7,
             note="Her sürgüye bir"),
        dict(name="Klips toka", spec="25 mm, plastik, siyah", qty=2, note="Askılar sökülebilir (puset askısı)"),
        dict(name="Ayar tokası", spec="25 mm, plastik", qty=2, note="Askı alt ucu"),
        dict(name="Kablo çıkışı", spec="Ø10 mm metal kuşgözü, açık altın", qty=1,
             note="İçteki powerbank cebinden telefon kablosu dışarı çıkar; dışarıda görünen USB yuvası yok"),
        dict(name="Marka etiketi", spec="Spacehugo etiket 45 × 22 mm", qty=1, note="Ön bölme sağ alt"),
        dict(name="Bakım ve içerik etiketi", spec="Saten baskı, Türkçe", qty=1, note="İç yan dikiş"),
    ]
    if not lux:
        hardware.append(dict(name="Biberon taşıyıcı fermuarı", spec="#3 spiral, 240 mm", qty=1, note="Dikey"))
        strips.append(dict(name="Biberon taşıyıcı askısı", material="Kolon 20 mm + çıtçıt", size="20 × 120 mm",
                           qty=1, note="Puset ya da çanta askısına takılır"))
    pom = [
        ("Yükseklik (taban → tepe, sap hariç)", H, 5),
        ("Genişlik (ön panel, en geniş)", W, 5),
        ("Derinlik toplam (ana körük + ön bölme)", DM + DP, 5),
        ("Ana körük genişliği", DM, 3),
        ("Ön bölme (genişlik × yükseklik × derinlik)", f"{PW} × {PH} × {DP}", 3),
        ("Ana fermuar dikiş boyu", round(info["zip_seam"]), 10),
        ("Yan cep (genişlik × yükseklik)", f"{DM} × 150", 3),
        ("Askı (genişlik × dolgulu boy)", "70 × 430", 5),
        ("Askı toplam boyu, en kısa / en uzun (varsayım)", "600 / 950", 10),
        ("Kablo çıkışı: tabandan yükseklik", HZ + 40, 5),
    ]
    sequence = [
        "Kesim: dış malzeme, astar, tela, köpük ve levha parçalarını kesin; çıtları açın. Ön panele telayı yapıştırın.",
        "Ön bölme ön yüzü: 180 mm fermuarlı cebi açın (cep torbası L5), marka etiketini sağ alta dikin.",
        "Ön bölme: ön yüzün çevresine kordonlu biye teyelleyin; fermuarlı körüğü fermuar ön kenarda olacak şekilde "
        "ön yüze, alt körüğü uçlardan birleştirip halkayı tamamlayın.",
        "Biberon cepleri: L6 ve L7'yi üst kenardan birleştirip lastik kanalını açın, bölme dikişlerini atın; ön "
        "paneldeki işarete yerleştirin.",
        "Ön bölmenin körük arka kenarını ön paneldeki yerleşim çizgisine çevirme dikişle (6 mm) dikin; köşelerde "
        "körüğün dikiş payına çentik atın. Ön bölme astarını içten kapatın.",
        "Yan cepler: ağız kenarına lastik kanalı, plileri bastırıp alt körükteki işaretlere teyelleyin.",
        "Arka panel: hava filesi bandını ve bavul kolu geçişini işaretlere dikin; askı üst kolonlarını ve alt "
        "bağlantı kolonlarını teyelleyin; sırt dolgusunu astarla arka panel arasına alın.",
        "Askılar: iki kat arasına EVA dolguyu koyup çevreden dikin, ortadan iki sıra çift dikiş; üstte klips toka "
        "kolonu, altta ayar kolonu, uçlara punteriz.",
        "Üst körük: ön kenara kordonlu biye ve ana fermuarı dikin; kablo çıkışı kuşgözünü "
        "takın. Üst ve alt körüğü uçlardan birleştirin.",
        "Gövde: körük halkasını önce arka panele (çıtları eşleyerek), sonra fermuar üzerinden ön panele dikin. "
        "Taban levhasını astar ile dış taban arasına koyun.",
        "Astar: organizer ve iç fermuarlı cebi astara dikin; astar gövdesini dikip dış gövdeye ters ters geçirin, "
        "fermuar kenarlarından astarı kapatın; iç birleşim paylarını biye ile temizleyin.",
        "Üst sapı arka panel üst dikişine, punteriz. Son ütü yok (PU ısıya dayanıksız); kontrol ölçüleri ve "
        "fermuar akışı.",
    ]
    if not lux:
        sequence.append("Biberon taşıyıcı: gövdeyi folyo astarla birlikte fermuara dikin, tabanı çevreden dikin, "
                        "askı kolonunu fermuar başına alın.")
    assumptions = [
        "v2: gövde 40 × 30 × 17 cm (yaklaşık 20 litre); 2022 kataloğundaki 35 × 30 × 16 cm'den yüksek, premium "
        "rakiplerin (39–44 cm) bandına çıkarıldı.",
        "Toplam derinlik 170 mm, ana gövde 100 + ön bölme 70: 70 mm, Ø65 biberonun ön bölmeye sığması için.",
        "Ana fermuarın yanlarda inebileceği yer tabandan 230 mm; köşe yarıçapları üst 90, alt 30 mm (tahmin).",
        "Askı boyu ve klips/ayar tokası düzeni fotoğraftan; ölçüler önerilen değer.",
        "Dış USB yuvası kaldırıldı (premium görünüm, arıza ve şikâyet riski); yerine iç powerbank cebi ve Ø10 kablo çıkışı.",
    ]
    pieces.append(flat_piece("L20", "Powerbank cebi", 120, 170, [("lining", 1)],
                             note="Sağ yan astarına, kablo çıkışının hizasına; üstte 15 mm lastik"))
    data = dict(pieces=pieces, seams=s, info=info, strips=strips, hardware=hardware, pom=pom,
                sequence=sequence, assumptions=assumptions)
    return signature.apply(data, "L", W, RB, DM, lo, sh, kind="backpack", base_trim=not lux,
                           weight_g=1150 if lux else 950, zips=6 if lux else 7, H=H)
