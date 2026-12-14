"""Spacehugo Pets: two dog carriers (owner's request 2026-12-14; research in research/pets/competitors.md).

Sirius  cabin carrier, 390 L x 270 W x 225 H mm: under the Turkish Airlines in-cabin limit 400 x 300 x 230
        (soft case, ventilation on at least three sides, pet + carrier <= 8 kg) and Pegasus 500 x 320 x 320.
        Nylon twill with vegan-leather trims; a mesh window on the front side with a roll-up privacy flap, a
        mesh top that opens with a two-way zip down both ends, a luggage sleeve on the back side whose
        zipped ends turn it into a document pocket, a padded shoulder strap.
Lyra    city carrier tote, 380 W x 270 H x 190 D mm, all vegan leather, rounded handbag top; a mesh top band
        that zips open so the dog can look out, a mesh window on the back, rolled leather handles, a
        detachable strap. Fits Pegasus' cabin box, not Turkish Airlines' (taller than 230 mm).

Both: a removable base board under a washable teddy cushion (the most common soft-carrier complaint is a
sagging floor), an inner safety tether with a swivel hook, lockable zip pulls, light-gold metal throughout.
Dog weight: Sirius up to 6 kg (carrier target <= 1.3 kg keeps the airline 8 kg total), Lyra up to 4 kg."""
import signature
from parts import Seams, boxed_body, flat_piece, foam, self_lined_pocket, zipper


def _common(prefix, W, D, strips, hardware, pieces, sequence, tether_len=260):
    board = flat_piece(f"{prefix}10", "Taban levhası (çıkarılabilir)", W - 14, D - 14, [("board", 1)], r=12, sa=0.0,
                       grain=None, note="2 mm PP levha; yastığın altında, kendi kılıfında; dikiş payı yok")
    board_case = flat_piece(f"{prefix}11", "Taban levhası kılıfı", W - 4, 2 * (D - 4), [("lining", 1)],
                            note="Ortadan katlanır, bir ucu açık zarf; levha içine girer, yıkarken çıkar")
    cush = flat_piece(f"{prefix}12", "Yastık kılıfı (üst / alt)", W - 10, D - 10, [("teddy", 1), ("lining", 1)], r=15,
                      note="Üst yüz peluş, alt yüz silinebilir astar; bir kenarda gizli fermuar; makinede yıkanır")
    cush_f = flat_piece(f"{prefix}13", "Yastık dolgusu", W - 20, D - 20, [("memfoam", 1)], r=10, sa=0.0,
                        note="Hafızalı köpük 10 mm; dikiş payı yok")
    pieces += [board, board_case, cush, cush_f]
    strips += [dict(name="Emniyet kordonu", material="Kolon 15 mm, gövde rengi", size=f"15 × {tether_len} mm", qty=1,
                    note="İç arka dikişe punterizle; ucunda 12 mm fırdöndü kanca, köpeğin göğüs tasmasına takılır. "
                         "Boy, başı dışarı çıkabilsin ama atlayamasın diye kısa tutuldu"),
               dict(name="Fermuar kilit tırnağı", material="Vegan deri, iki kat, kenar boyalı", size="15 × 60 mm", qty=1,
                    note="Üst ortada; iki sürgünün çekeceği bunun çıtçıtına girer, köpek burnuyla fermuarı açamaz")]
    hardware += [dict(name="Fırdöndü kanca (emniyet kordonu)", spec="12 mm, çinko alaşım, açık altın", qty=1, note=""),
                 dict(name="Çıtçıt (kilit tırnağı)", spec="12 mm metal, açık altın", qty=1, note="")]
    sequence.insert(len(sequence) - 1,
                    "İç takımlar: levhayı kılıfına koyun, yastığı (peluş + astar + gizli fermuar) dikip köpüğü içine "
                    "yerleştirin; emniyet kordonunu iç arka dikişe punterizle dikin.")


def sirius():
    W, H, D = 390, 225, 270          # length, height, width of the carrier
    RT, RB, HZ = 40, 20, 110         # zip runs over the top and down both ends to 110 mm above the floor
    WIN = (240, 115, 55)             # side window width, height, height of its lower edge
    s = Seams()
    pieces, info = boxed_body("S", W, H, D, RT, RB, HZ, "split",
                              [("shell", 1), ("lining", 1)], [("shell", 1), ("lining", 1)],
                              [("petmesh", 2), ("lining", 0)], s, front_name="Yan panel (ön)", back_name="Yan panel (arka)")
    pieces[2].cuts = [("petmesh", 2)]
    pieces[2].note = ("File üst: iki yarım arasında #8 fermuar; file kenarları 20 mm vegan deri biyeyle sarılır "
                      "(fermuar ve körük dikişine girer)")
    pieces[3].cuts = [("shell", 1), ("lining", 1)]
    front, back, up, lo = pieces
    ww, wh, wy = WIN
    # window on the front side; the back side carries the luggage sleeve (THY wants ventilation on three
    # sides: this window, the mesh top and the mesh ends of the zip gusset down to HZ)
    front.box_mark("file pencere (kesilip açılır)", (W - ww) / 2, wy, ww, wh)
    front.box_mark("gizlilik perdesi üst dikişi", (W - ww) / 2 - 5, wy + wh + 8, ww + 10, 6)
    for p in (front, back):
        for x in (W / 2 - 115, W / 2 + 115):
            p.box_mark("sap", x - 12.5, H - 30, 25, 30)
    front.box_mark("etiket", W - 90, 20, 45, 22)
    window = flat_piece("S5", "Pencere filesi", ww + 30, wh + 30, [("petmesh", 1)],
                        note="Pencereden 15 mm taşar, içeriden çift dikiş; pencere kenarı vegan deri biyeyle temiz")
    curtain = flat_piece("S6", "Gizlilik perdesi", ww + 10, wh + 10, [("shell", 1), ("lining", 1)], r=10,
                         note="Kumaş + astar; yukarı sarılır, iki deri kayış ve gizli mıknatısla tutturulur; uyurken "
                              "indirilir (karanlık köpeği sakinleştirir)")
    foam_f = foam("S7", "Yan panel dolgusu", front, [("foam5", 2)],
                  note="Dikiş çizgisi boyutunda; ön panelin pencere boşluğu dolgudan da kesilir")
    pieces += [window, curtain, foam_f]
    strips = [
        dict(name="Sap", material="Vegan deri, iki kat + 6 mm EVA, kenar boyalı", size="30 × 380 mm", qty=2,
             note="Uçları 30 mm yan panellerin üst kenarına; iki sap üstte deri kuşakla birleşir"),
        dict(name="Sap birleşim kuşağı", material="Vegan deri, çıtçıtlı", size="70 × 110 mm", qty=1, note=""),
        dict(name="Pencere biyesi", material="Vegan deri biye 20 mm, gövde rengi",
             size=f"20 × {2 * (ww + wh) + 60:.0f} mm", qty=1, note=""),
        dict(name="File üst biyesi", material="Vegan deri biye 20 mm, gövde rengi", size=f"20 × {2 * info['upper'] + 80:.0f} mm",
             qty=1, note="File yarımlarının körük dikişi tarafı"),
        dict(name="Perde kayışı", material="Vegan deri, iki kat", size="20 × 180 mm", qty=2, note="Mıknatıslı"),
        dict(name="Omuz askısı", material="Kolon 38 mm gövde rengi, omuzda 60 × 220 mm dolgulu vegan deri ped",
             size="38 × 1350 mm", qty=1, note="Ayarlanabilir 800–1300 mm"),
        dict(name="D halka kulağı", material="Vegan deri 25 mm", size="25 × 80 mm", qty=2,
             note="Alt körüğün uç yüzlerinde, birleşim dikişinin 15 mm altı"),
    ]
    hardware = [
        dict(name="Ana fermuar", spec=f"#8 YKK metal diş, açık altın, {zipper(info['zip_seam']):.0f} mm, 2 sürgü kafa kafaya",
             qty=1, note="Köpek dişine dayanıklı metal diş"),
        dict(name="D halka", spec="38 mm, açık altın (mat)", qty=2, note=""),
        dict(name="Fırdöndü kanca", spec="38 mm, açık altın (mat)", qty=2, note="Omuz askısı"),
        dict(name="Ayar tokası", spec="38 mm, açık altın (mat)", qty=1, note=""),
        dict(name="Mıknatıslı çıtçıt", spec="14 mm gizli", qty=2, note="Perde kayışları"),
        dict(name="Bavul geçişi uç fermuarları", spec="#5 YKK metal diş, açık altın, 150 mm", qty=2,
             note="Geçişin iki ucu kapanınca evrak cebi olur (pasaport, aşı karnesi, dışkı torbası)"),
        dict(name="Marka etiketi", spec="Spacehugo vegan deri yama 45 × 22 mm, renksiz kabartma", qty=1, note="Ön yan panel"),
        dict(name="Bakım ve içerik etiketi", spec="Saten baskı, Türkçe; max. köpek ağırlığı 6 kg yazılı", qty=1, note=""),
    ]
    pom = [("Uzunluk (yan panel, alt kenar)", W, 5), ("Yükseklik (taban → üst, saplar hariç)", H, 5), ("Genişlik (körük)", D, 5),
           ("THY kabin sınırı (U × G × Y)", "400 × 300 × 230", "—"), ("Pencere (genişlik × yükseklik)", f"{ww} × {wh}", 3),
           ("Fermuar açıklığı (dikiş boyu)", round(info["zip_seam"]), 10), ("Emniyet kordonu (kanca dahil)", 260, 10),
           ("En fazla köpek ağırlığı", "6 kg", "—")]
    sequence = [
        "Kesim: dış kumaş + astar + dolgu; pencereleri yan panellerden, dolgudan ve astardan aynı işaretten kesin.",
        "Pencereler: fileyi içeriden çift dikişle yerleştirin, pencere kenarını vegan deri biyeyle sarın; perdenin üst "
        "kenarını pencerenin üstündeki işarete dikin, kayışları ve mıknatısları takın.",
        "Etiket; sapları üst kenar işaretlerine teyelleyin.",
        "File üst: iki file yarımının fermuar kenarını ve körük kenarını vegan deri biyeyle sarın, fermuarı dikin.",
        "Halka: file üst ile alt körüğü uçlardan birleştirin (fermuar uçları dikişe, punteriz); D halka kulaklarını takın.",
        "Halkayı yan panellere dikin, iç dikiş paylarını astar renginde biyeyle kapatın.",
        "Kontrol: ölçüler (THY sınırının altında), fermuar akışı, sap ve D halka punterizleri, pencere filesinde gerginlik.",
    ]
    assumptions = [
        "Ölçüler THY kabin sınırından 10 mm (uzunluk), 30 mm (genişlik) ve 5 mm (yükseklik) pay bırakılarak seçildi; yumuşak "
        "çanta dolunca şişer, numune doluyken ölçülmeli.",
        "6 kg köpek + ≤ 1,3 kg çanta = THY 8 kg toplam sınırının altında; çanta numunede tartılır.",
        "Evcil file tedarikçisi ve yırtılma dayanımı: bulunamadı, numuneyle test (pençe ve diş).",
        "Kaza/çarpışma testi standardı yok (araştırmada bulunan tek test Center for Pet Safety'nin kendi testi); araçta "
        "emniyet kemeri geçişi bu sürümde yok.",
    ]
    data = dict(pieces=pieces, seams=s, info=info, strips=strips, hardware=hardware, pom=pom,
                sequence=sequence, assumptions=assumptions)
    _common("S", W, D, strips, hardware, pieces, sequence)
    data = signature.apply(data, "S", W, RB, D, lo, "shell", kind="pet", base_trim=True, weight_g=1300, zips=3, H=H, back=back)
    for pc in data["pieces"]:
        if pc.name == "Bavul kolu geçişi":
            pc.note += "; iki ucuna 150 mm fermuar: kapatınca evrak cebi olur"
    return data


def lyra():
    W, H, D = 380, 270, 190
    RT, RB, HZ = 90, 25, 150
    s = Seams()
    pieces, info = boxed_body("Y", W, H, D, RT, RB, HZ, "split",
                              [("pu", 1), ("lining", 1)], [("pu", 1), ("lining", 1)], [("petmesh", 2)], s,
                              front_name="Ön panel", back_name="Arka panel")
    pieces[2].note = ("File üst bant: iki yarım arasında #8 fermuar; kenarlar vegan deri biyeli. Açılınca köpek başını "
                      "dışarı çıkarır, emniyet kordonu atlamasını önler")
    pieces[3].cuts = [("pu", 1), ("lining", 1)]
    front, back, up, lo = pieces
    back.box_mark("file pencere (kesilip açılır)", (W - 220) / 2, 60, 220, 110)
    for p in (front, back):
        for x in (W / 2 - 60, W / 2 + 60):
            p.box_mark("sap", x - 12.5, H - 25, 25, 25)
    front.box_mark("dış cep", (W - 240) / 2, 30, 240, 130)
    front.box_mark("logo", W / 2 - 25, 175, 50, 12)
    window = flat_piece("Y5", "Pencere filesi", 250, 140, [("petmesh", 1)], note="Pencereden 15 mm taşar, kenarı deri biyeli")
    pocket = self_lined_pocket("Y6", "Ön dış cep", 240, 130, [("pu", 1)],
                               note="Gizli mıknatıslı; telefon, dışkı torbası, ödül maması")
    tela = foam("Y7", "Panel telası", front, [("tela", 2)], note="Ön ve arka panel; çanta dik dursun")
    pieces += [window, pocket, tela]
    strips = [
        dict(name="Sap", material="Vegan deri 50 mm, içine Ø10 mm PE kordon (yuvarlak sap)", size="50 × 420 mm", qty=2,
             note="Sap boşluğu ~130 mm, omuza alınabilir"),
        dict(name="Pencere biyesi", material="Vegan deri biye 20 mm", size="20 × 800 mm", qty=1, note=""),
        dict(name="File üst biyesi", material="Vegan deri biye 20 mm", size=f"20 × {2 * info['upper'] + 80:.0f} mm", qty=1, note=""),
        dict(name="Omuz askısı", material="Vegan deri, iki kat, kenar boyalı, bitmiş 25 mm", size="25 × 1250 mm", qty=1,
             note="Çıkarılabilir, ayarlanabilir 750–1200 mm"),
        dict(name="D halka kulağı", material="Vegan deri 20 mm", size="20 × 70 mm", qty=2, note=""),
    ]
    hardware = [
        dict(name="Ana fermuar", spec=f"#8 YKK metal diş, açık altın, {zipper(info['zip_seam']):.0f} mm, 2 sürgü", qty=1, note=""),
        dict(name="D halka", spec="25 mm, açık altın (mat)", qty=2, note=""),
        dict(name="Fırdöndü kanca", spec="25 mm, açık altın (mat)", qty=2, note="Omuz askısı"),
        dict(name="Mıknatıslı çıtçıt", spec="14 mm gizli", qty=1, note="Ön cep"),
        dict(name="Marka", spec="Ön panelde logo (seçenek L1/L2/L3)", qty=1, note=""),
        dict(name="Bakım ve içerik etiketi", spec="Saten baskı, Türkçe; max. köpek ağırlığı 4 kg yazılı", qty=1, note=""),
    ]
    pom = [("Genişlik (alt kenar)", W, 5), ("Yükseklik (saplar hariç)", H, 5), ("Derinlik", D, 5),
           ("Pegasus kabin sınırı (U × G × Y)", "500 × 320 × 320", "—"), ("Sap boşluğu", 130, 10),
           ("Fermuar açıklığı (dikiş boyu)", round(info["zip_seam"]), 10), ("En fazla köpek ağırlığı", "4 kg", "—")]
    sequence = [
        "Kesim; ön ve arka panele tela.",
        "Arka pencere: fileyi içeriden dikin, kenarı deri biyeyle sarın. Ön cep ve mıknatıs, logo.",
        "Saplar: kordonu deri şeride sarıp alttan dikin, uçları üst kenar işaretlerine teyelleyin.",
        "File üst bant: biyeleri çekin, fermuarı dikin; alt körükle uçlardan birleştirin, D halka kulaklarını takın.",
        "Halkayı panellere dikin, iç dikiş paylarını biyeyle kapatın; ters çevirip elle şekillendirin (ütü yok).",
        "Kontrol: ölçüler, fermuar akışı, sap punterizleri.",
    ]
    assumptions = [
        "Yükseklik 270 mm THY kabin sınırını (230) aşar; Lyra şehir çantasıdır, Pegasus kabin ölçüsüne sığar.",
        "4 kg sınırı sap ve kordonlu yapı için öneri; numunede 6 kg ile çekme testi yapılır.",
    ]
    data = dict(pieces=pieces, seams=s, info=info, strips=strips, hardware=hardware, pom=pom,
                sequence=sequence, assumptions=assumptions)
    _common("Y", W, D, strips, hardware, pieces, sequence, tether_len=220)
    return signature.apply(data, "Y", W, RB, D, lo, "pu", kind="pet", base_trim=False, weight_g=1200, zips=1, H=H, back=back,
                           trolley=False)
