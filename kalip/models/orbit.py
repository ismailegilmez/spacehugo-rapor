"""Orbit and Orbit Lux: insulated lunch bag, 210 H x 290 W x 140 D (listing photo with dimension lines;
catalogue 14 x 29 x 21 cm for Orbit Lux). Construction from the listing photos: front and back panels
with rounded top corners, a split zip gusset over the top and down the sides, a lower gusset, a patch
pocket with a bound flap, two handles, D-rings at the side joints and a detachable shoulder strap."""
import signature
from parts import (SA, Seams, boxed_body, self_lined_pocket, bound_flap, flat_piece, binding_length, zipper)

W, H, D = 290, 210, 140
RT, RB, HZ = 50, 15, 100            # corner radii; zip gusset reaches down to 100 mm above the bottom
POCKET = (210, 115, 25)             # finished width, height, bottom offset
FLAP = (220, 65, 15)                # finished width, height, corner radius


def build(lux=False):
    shell = "pu" if lux else "shell"
    s = Seams()
    pieces, info = boxed_body("A", W, H, D, RT, RB, HZ, "split",
                              [(shell, 1), ("foil", 1)], [(shell, 1), ("foil", 1)], [(shell, 2), ("foil", 2)], s,
                              front_name="Ön panel", back_name="Arka panel")
    # the lower gusset is cut once per material, the zip gusset halves twice
    pieces[3].cuts = [(shell, 1), ("foil", 1)]
    front, back, lo = pieces[0], pieces[1], pieces[3]
    # D-ring tabs sit on the face of the lower gusset 15 mm below each junction seam, not in it
    # (the zipper ends, foil and both gussets are already in that seam)
    tab_w = 38 if lux else 25
    lo.box_mark("D halka kulağı", 15, (D - tab_w) / 2, 30, tab_w)
    lo.box_mark("D halka kulağı", info["lower"] - 45, (D - tab_w) / 2, 30, tab_w)

    pw, ph, pb = POCKET
    px = (W - pw) / 2
    front.box_mark("ön cep", px, pb, pw, ph)
    fw, fh, fr = FLAP
    fy = pb + ph + 12
    front.mark("kapak dikiş çizgisi", [((W - fw) / 2, fy), ((W + fw) / 2, fy)], closed=False)
    front.box_mark("etiket", px + pw - 60, pb + 12, 45, 22)
    for p in (front, back):
        for x in (W / 2 - 55, W / 2 + 55):
            p.box_mark("sap", x - 12.5, H - 30, 25, 30)

    pocket = self_lined_pocket("A5", "Ön cep", pw, ph, [(shell, 1)],
                               note="Katlanır; üst kat cebin önü, alt kat içi")
    flap = bound_flap("A6", "Cep kapağı", fw, fh, fr, [(shell, 2)], note="Yan ve alt kenar 20 mm biye ile kapanır")
    board = flat_piece("A7", "Taban levhası", W - 12, D - 12, [("board", 1)], r=8, sa=0.0,
                       note="Bitmiş taban − 12 mm; dikiş payı yok", grain=None)
    pieces += [pocket, flap, board]

    if lux:
        inner = self_lined_pocket("A8", "İç cep", 180, 110, [("lining", 1)],
                                  note="Arka termal astara dikilir")
        pieces.append(inner)
        back.box_mark("iç cep (astar tarafı)", (W - 180) / 2, 40, 180, 110)

    handle_len = 420
    strips = [
        dict(name="Sap", material=("Vegan deri şerit 50 mm, içine Ø8 mm PE kordon" if lux
                       else "Kolon 25 mm gövde rengi, tutma yerinde vegan deri sargı 100 mm"),
             size=(f"50 × {handle_len} mm" if lux else f"25 × {handle_len} mm"), qty=2,
             note="Uçları 30 mm panelin üst kenarına girer; sap boşluğu ~125 mm" + (
                 "; vegan deri kordon üstüne sarılıp alttan dikilir" if lux else "")),
        dict(name="D halka kulağı", material="Kolon 25 mm" if not lux else "Kolon 38 mm",
             size="25 × 70 mm" if not lux else "38 × 80 mm", qty=2,
             note="Halkadan geçip ikiye katlanır; alt körüğün yüzüne, birleşim dikişinin 15 mm altına kutu-çarpı dikişle"),
        dict(name="Omuz askısı", material="Kolon 25 mm, gövde rengi" if not lux else "Vegan deri, iki kat, kenarları boyalı (bitmiş 30 mm)",
             size="25 × 1300 mm" if not lux else "38 × 1300 mm", qty=1, note="Ayarlanabilir 700–1250 mm"),
        dict(name="Kapak biyesi", material="Biye 20 mm (bitmiş 10 mm), gövde rengi (ton sür ton)",
             size=f"20 × {binding_length(flap.outline.length({'left', 'bl', 'bottom', 'br', 'right'})):.0f} mm",
             qty=1, note="Kapağın yan ve alt kenarı"),
        dict(name="İç dikiş biyesi", material="Biye 20 mm, astar rengine yakın",
             size=f"20 × {binding_length(2 * info['perimeter'], 2 * 2 * (D - 5)):.0f} mm", qty=1,
             note="Ön/arka panel ve körük birleşim dikiş payları içeride biye ile kapanır"),
    ]
    if lux:
        strips.append(dict(name="Sap birleşim kuşağı", material="Vegan deri, gövde rengi", size="20 × 70 mm", qty=1,
                           note="İki sapı üstte bir arada tutar (fotoğraftaki deri halka)"))
    hw = "açık altın (mat)"
    hardware = [
        dict(name="Fermuar", spec=f"#5 spiral, sürekli, {zipper(info['zip_seam']):.0f} mm, 2 sürgü (kafa kafaya)",
             qty=1, note=f"Fermuarlı dikiş {info['zip_seam']:.0f} mm + 40 mm"),
        dict(name="D halka", spec=f"{'38' if lux else '25'} mm metal, {hw}", qty=2, note="Yan birleşimlerde"),
        dict(name="Fırdöndü kanca", spec=f"{'38' if lux else '25'} mm metal, {hw}", qty=2, note="Omuz askısının uçları"),
        dict(name="Tokalı ayar (slider)", spec=f"{'38' if lux else '25'} mm, {hw}", qty=1, note="Omuz askısı"),
        dict(name="Mıknatıslı çıtçıt", spec="18 mm, gizli (kumaş içine)", qty=1, note="Kapak altı ve cep önü; cırt yerine"),
        dict(name="Marka etiketi", spec="Spacehugo vegan deri etiket, renksiz kabartma, 45 × 22 mm", qty=1, note="Cep sağ alt"),
        dict(name="Bakım ve içerik etiketi", spec="Saten baskı, Türkçe", qty=1, note="Alt körük iç dikişi"),
    ]
    pom = [
        ("Yükseklik (taban → üst dikiş, saplar hariç)", H, 5),
        ("Genişlik (ön panel, alt kenar)", W, 5),
        ("Derinlik (körük)", D, 5),
        ("Ön cep (genişlik × yükseklik)", f"{pw} × {ph}", 3),
        ("Cep kapağı (genişlik × yükseklik)", f"{fw} × {fh}", 3),
        ("Sap boşluğu (üst dikişten sapın tepesine)", 125, 10),
        ("Saplar arası (dıştan dışa)", 135, 5),
        ("Fermuar açıklığı (dikiş boyu)", round(info["zip_seam"]), 10),
        ("Omuz askısı (kancalar dahil, en kısa / en uzun)", "700 / 1250", 10),
    ]
    sequence = [
        "Kesim: dış malzeme ve termal astar parçalarını kalıptan kesin, çıtları (5 mm) açın. Dış parça ile termal astarı "
        "ters yüzleri birbirine gelecek şekilde kenardan 5 mm teyelleyin; bundan sonra iki kat tek parça gibi dikilir.",
        "Ön cep: cep parçasını katlama çizgisinden katlayın, ağız kenarını 6 mm'den çıkın. Cırt bandın dişi tarafını "
        "cep önüne dikin. Cebi ön paneldeki işarete yerleştirip yan ve alt kenarından 3 mm'den dikin.",
        "Kapak: iki katı ters ters üst üste koyun, mıknatısın bir yarısını alt kata gizli yerleştirin. Yan ve alt kenarlara 20 mm "
        "biye çekin. Kapağı ön paneldeki çizgiye ters çevirip dikin, aşağı katlayıp 6 mm'den çıkın.",
        "Marka etiketini cebin sağ alt köşesine dört kenardan dikin.",
        "Saplar: sap uçlarını ön ve arka panelin üst kenarındaki işaretlere 30 mm içeri girecek şekilde teyelleyin "
        "(sap ters yöne, panelin üstüne bakar).",
        "Fermuar körüğü: fermuarı iki yarım körük arasına dikin, iki kenarından 3 mm'den çıkın.",
        "D halkalar: kulakları halkadan geçirip ikiye katlayın, alt körüğün iki ucundaki işaretlere (birleşim "
        "dikişinin 15 mm altı) kutu-çarpı dikişle dikin.",
        "Halka: fermuar körüğünün iki ucunu alt körüğün uçlarına dikin; fermuar uçlarını dikişe alın, punteriz "
        "atın. Körük bir halka oldu.",
        "Halkayı ön panele dikin: önce orta çıtları, sonra köşe çıtlarını eşleyin; kavislerde körüğün dikiş payına "
        "5 mm çentik atın. Fermuarı yarıya kadar açıp arka paneli aynı şekilde dikin.",
        "İçteki tüm birleşim dikiş paylarını 20 mm biye ile kapatın. Taban levhasını termal astar parçasıyla "
        "kaplayıp tabana yerleştirin.",
        "Ters çevirin, ütü yok (folyo ve PU ısıya dayanıksız); köşeleri elle şekillendirin. Omuz askısını takın.",
        "Kontrol: ölçü tablosu, fermuar akışı, sap ve D halka dikişlerinde punteriz, iplik uçları.",
    ]
    if lux:
        sequence.insert(1, "İç cep (A8): katlama çizgisinden katlayın, ağzı 6 mm'den çıkın; arka panelin termal astar "
                           "parçasına işaretteki yere yan ve alt kenarından dikin. Sonra dış parça ile teyelleyin.")
    assumptions = [
        "Köşe yarıçapları (üst 50 mm, alt 15 mm) fotoğraftan tahmin; numunede kontrol edin.",
        f"Fermuarın yanlarda inebileceği yer tabandan {HZ} mm (fotoğrafta yarı yükseklik civarı).",
        "Termal astar: folyolu EPE 5 mm. Eski ürünün astar kalınlığı bilinmiyor.",
        "İç dikiş paylarını biye ile kapatma yöntemi seçildi (termal çantalarda yaygın); atölye ayrı astar torbası "
        "da önerebilir, kalıp değişmez.",
    ] + (["Sap yapısı (vegan deri + kordon) ve 38 mm kolon fotoğraftan tahmin."] if lux else [])
    assumptions.append("v2: siyah/zeytin biye yerine gövde rengi biye, cırt yerine gizli mıknatıs, açık altın donanım; "
                       "Orbit renkleri 8 canlı renkten 4 sakin renge indirildi.")
    data = dict(pieces=pieces, seams=s, info=info, strips=strips, hardware=hardware, pom=pom,
                sequence=sequence, assumptions=assumptions)
    return signature.apply(data, "A", W, RB, D, lo, shell, kind="lunch", weight_g=420 if lux else 330, zips=2, H=H, back=back)
