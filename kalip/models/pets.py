"""Spacehugo Pets: two dog carriers (owner's request 2026-12-14; research in research/pets/competitors.md).

v2.5 (owner, 2026-12-15): the Spacehugo design language stays (monochrome body, light-gold metal, tone-on-tone
stitching); ONLY the two openings copy the Walkyone Duovera covers in material and shape
(https://walkyone.com.tr/tr/urun/duovera):
  side door  the whole end panel: a ~35 mm frame in the body material round a large panel of dark square-grid pet
             screen, rounded top corners; a metal zip round three sides, the door drops down flat (hinged at the
             bottom band); the other end carries the same framed mesh panel, fixed
  top        an oval panel of the same pet screen, bound in leather, set in the top and zipped round so it opens
No season cover, awning, gauge or leather doors. Inside stays the winter nest (thermal wall liner on the long sides,
blanket flap, climate pad pocket).

Built with boxed_body turned round: the two "panels" are the two END panels (door and back end), the gusset
ring is the long body: its upper part makes both long sides and the top, its lower part the base.

Sirius  cabin carrier, 390 L x 270 W x 225 H mm, under the Turkish Airlines in-cabin box 400 x 300 x 230
        (soft case, ventilation on at least three sides, pet + carrier <= 8 kg). Nylon twill body, vegan-leather
        frames and trims, a luggage sleeve on the back long side whose zipped ends make it a document pocket.
Lyra    city carrier, 420 L x 250 W x 280 H mm, all vegan leather, higher domed doctor-bag top, rolled handles.
        Fits Pegasus' cabin box 500 x 320 x 320, not Turkish Airlines' (taller than 230 mm).

Both: removable base board under a washable teddy cushion, inner safety tether, lockable zip pulls."""
import signature
from core import Piece, rect
from parts import SA, Seams, boxed_body, flat_piece, foam, panel, self_lined_pocket, zipper

HZ = 50          # the door zip stops 50 mm above the floor on both sides: the bottom band is the door's hinge
FRAME = 35       # leather frame round the door mesh


def stadium(code, name, w, h, cuts, note="", sa=SA):
    r = min(w, h) / 2 - 15
    return Piece(code, name, rect(w, h, rb=r, rt=r), cuts, sa, note=note)


def _common(p, W, D, H, strips, hardware, pieces, sequence, tether_len, shell):
    """Base board, cushion with blanket flap and climate pad pocket, thermal wall liner, tether, lock tab."""
    iw, il = W - 14, D - 14
    board = flat_piece(f"{p}10", "Taban levhası (çıkarılabilir)", iw, il, [("board", 1)], r=12, sa=0.0, grain=None,
                       note="2 mm PP levha; yastığın altında, kendi kılıfında; dikiş payı yok")
    board_case = flat_piece(f"{p}11", "Taban levhası kılıfı", W - 4, 2 * (D - 4), [("lining", 1)],
                            note="Ortadan katlanır, bir ucu açık zarf; levha içine girer, yıkarken çıkar")
    cush = flat_piece(f"{p}12", "Yastık kılıfı (üst / alt)", W - 10, D - 10, [("teddy", 1), ("lining", 2)], r=15,
                      note="Üst yüz peluş, alt yüz silinebilir astar; ikinci astar kat altta İKLİM PEDİ CEBİ yapar "
                           "(arka kenarda kendi gizli fermuarı); makinede yıkanır")
    cush_f = flat_piece(f"{p}13", "Yastık dolgusu", W - 20, D - 20, [("memfoam", 1)], r=10, sa=0.0,
                        note="Hafızalı köpük 10 mm; dikiş payı yok")
    blanket = flat_piece(f"{p}14", "Battaniye kapağı (kış yuvası)", W - 20, int(D * 0.6), [("teddy", 1), ("lining", 1)], r=20,
                         note="Peluş + astar, kenarları deri biyeli; yastığın arka kenarına dikilir, köpeğin üstüne "
                              "yorgan gibi kapanır; yazın yastığın altına katlanır")
    liner_l = 2 * D - 40
    liner_h = H - 70
    liner = flat_piece(f"{p}15", "Termal iç duvar (çıkarılabilir)", liner_l, liner_h, [("lining", 2), ("thermo", 1)], r=10,
                       note="İki astar arasında ısı yalıtım vatkası, 50 mm baklava kapitone; yalnız iki uzun yanı sarar "
                            "(iki uçtaki file hep açık kalır); 8 çıtçıtla takılır, kışın takılır, yazın çıkarılır")
    winter_pad = flat_piece(f"{p}16", "Kış iklim pedi", W - 30, D - 30, [("foil", 1)], r=10, sa=0.0,
                            note="Folyolu EPE 5 mm, folyo yüzü yukarı (vücut ısısını geri yansıtır); yastığın altındaki "
                                 "cebe girer; dikiş payı yok")
    pieces += [board, board_case, cush, cush_f, blanket, liner, winter_pad]
    strips += [dict(name="Emniyet kordonu", material="Kolon 15 mm, gövde rengi", size=f"15 × {tether_len} mm", qty=1,
                    note="İç arka uca punterizle; ucunda 12 mm fırdöndü kanca, köpeğin göğüs tasmasına takılır. "
                         "Boy, başı üst kapaktan çıkabilsin ama atlayamasın diye kısa tutuldu"),
               dict(name="Fermuar kilit tırnağı", material="Vegan deri, iki kat, kenar boyalı", size="15 × 60 mm", qty=2,
                    note="Biri kapı fermuarının tepesinde, biri üst kapak fermuarının ucunda; sürgülerin çekeceği "
                         "çıtçıta girer, köpek burnuyla fermuarı açamaz"),
               dict(name="Battaniye ve termal duvar biyesi", material="Vegan deri biye 20 mm, gövde rengi",
                    size=f"20 × {2 * (W - 20 + int(D * 0.6)) + 2 * (liner_l + liner_h) + 60:.0f} mm", qty=1, note="")]
    hardware += [dict(name="Fırdöndü kanca (emniyet kordonu)", spec="12 mm, çinko alaşım, açık altın", qty=1, note=""),
                 dict(name="Çıtçıt (kilit tırnakları)", spec="12 mm metal, açık altın", qty=2, note=""),
                 dict(name="Çıtçıt (termal iç duvar)", spec="12 mm metal, astar tarafı plastik başlık", qty=8,
                      note="Gövdenin iç astarına 4'er çift karşılığı"),
                 dict(name="Yaz iklim pedi (hazır alım)",
                      spec=f"Basınçla aktive olan serinletici jel ped, ~{W - 40} × {D - 40} mm; buzdolabı ve elektrik "
                           "gerektirmez; toksik olmayan dolgu (tedarikçiden MSDS istenir)", qty=1,
                      note="Yastığın altındaki iklim pedi cebine girer; kışın yerine kış pedi konur"),
                 dict(name="Yastık cebi fermuarı", spec=f"#3 YKK spiral, krem şerit, {W - 40} mm", qty=1, note="İklim pedi cebi")]
    sequence.insert(len(sequence) - 1,
                    "İç takımlar: levhayı kılıfına koyun; yastığı (peluş + astar + iklim pedi cebi + gizli fermuarlar) "
                    "dikip köpüğü yerleştirin, battaniye kapağını arka kenarına dikin; termal iç duvarı kapitone edip "
                    "çevresini biyeleyin, çıtçıtlarını çakın; emniyet kordonunu iç arka uca punterizle dikin.")


def _openings(p, W, H, D, RT, door, back_end, up, info, shell, frame_mat, pieces, strips, hardware, sequence, lid_wl):
    """Duovera-type covers: framed mesh side door that drops down, the same framed mesh on the other end, an oval
    zipped mesh panel on top."""
    a = H - RT - HZ
    lw, ll = lid_wl
    top_mid = info["upper"] / 2
    for pnl, txt in ((door, "kapı"), (back_end, "uç")):
        pnl.box_mark(f"{txt} filesi (kesilip açılır)", FRAME, FRAME + 15, W - 2 * FRAME, H - 2 * FRAME - 15)
    door.note = (f"YAN KAPI (Duovera tipi): gövde malzemesinden {FRAME} mm çerçeve, ortası kesilip koyu kare gözlü evcil "
                 f"file takılır, iç kenar ton-sür-ton deri biyeli. Üç kenardan fermuar (üstten iki yana {HZ} mm'ye "
                 "kadar); alt bant menteşe, kapı düz yere iner")
    back_end.note = f"ARKA UÇ: kapı ile aynı görünüm ({FRAME} mm çerçeve + file); açılmaz, sürekli havalandırma"
    door_mesh = flat_piece(f"{p}5", "Kapı filesi", W - 2 * FRAME + 30, H - 2 * FRAME + 15, [("petmesh", 1)],
                           note="Boşluktan 15 mm taşar, içeriden çift dikiş")
    end_mesh = flat_piece(f"{p}6", "Arka uç filesi", W - 2 * FRAME + 30, H - 2 * FRAME + 15, [("petmesh", 1)],
                          note="Kapı filesiyle aynı")
    up.box_mark("üst file açıklığı (kesilir)", top_mid - lw / 2, (D - ll) / 2, lw, ll)
    lid = stadium(f"{p}8", "Üst oval file (açılır)", ll, lw, [("petmesh", 1)],
                  note="Kenarı ton-sür-ton deri biyeyle sarılır; çevresinin 3/4'ü fermuar, bir uzun kenarı menteşe; "
                       "köpek üstten alınır ya da başını çıkarır, kapalıyken üstten hava girer")
    pieces += [door_mesh, end_mesh, lid]
    lid_zip = 0.75 * (2 * (ll - lw) + 3.1416 * lw)
    strips += [dict(name="File biyesi", material="Vegan deri biye 20 mm, gövde rengi (ton-sür-ton)",
                    size=f"20 × {round(4 * (W + H) + 2 * (2 * (ll - lw) + 3.1416 * lw) + 80):.0f} mm", qty=1,
                    note="Kapı ve uç boşlukları, üst oval file")]
    hardware += [dict(name="Kapı fermuarı", spec=f"#8 YKK metal diş, açık altın, {zipper(info['zip_seam']):.0f} mm, 2 sürgü",
                      qty=1, note="Kapı / gövde dikişinde, üç kenar"),
                 dict(name="Üst file fermuarı", spec=f"#5 YKK metal diş, açık altın, {zipper(lid_zip):.0f} mm, 2 sürgü", qty=1,
                      note="Oval filenin 3/4 çevresi")]
    sequence[:0] = ["Uçlar: kapı ve arka uç panelin ortasını kesin, fileleri içeriden çift dikin, boşlukları deri biyeyle sarın.",
                    "Üst file: gövdedeki oval açıklığı kesip kenarını biyeyle temizleyin; fileyi biyeleyip 3/4 fermuarla "
                    "takın, kalan kenarı menteşe dikişiyle dikin."]
    return a


def _body(p, W, H, D, RT, RB, shell, frame_mat, s, door_cuts, ring_cuts):
    pieces, info = boxed_body(p, W, H, D, RT, RB, HZ, "edge", door_cuts, [(frame_mat, 1), ("lining", 1)], ring_cuts, s,
                              front_name="Yan kapı (uç panel)", back_name="Arka uç panel")
    pieces[2].name = "Gövde (iki uzun yan + üst)"
    pieces[2].note = ("Tek parça: iki uzun yan ve üst; kapı kenarına kapı fermuarı dikilir. Üstte kapak açıklığı, yanlarda "
                      "cep ve sap yerleri işaretli")
    pieces[3].name = "Alt körük (taban + kapı menteşesi)"
    return pieces, info


def sirius():
    W, H, D = 270, 225, 390          # width (end panel), height, length of the carrier
    RT, RB = 50, 20
    s = Seams()
    pieces, info = _body("S", W, H, D, RT, RB, "shell", "pu", s,
                         [("pu", 1), ("lining", 1)], [("shell", 1), ("lining", 1)])
    door, back_end, up, lo = pieces
    pieces[3].cuts = [("shell", 1), ("lining", 1)]
    strips, hardware, sequence = [], [], [
        "Kesim: gövde ve alt körük dış kumaş + astar + dolgu; kapı ve arka uç panel vegan deri + astar.",
        "Bavul geçişi ve ön cep; sap ve D halka kulaklarını işaretlere teyelleyin.",
        "Halka: gövde ile alt körüğü birleştirin; kapı fermuarını gövdenin kapı kenarına dikin.",
        "Uç panelleri takın: arka uç düz dikiş, kapı fermuarın öbür tarafına ve alt körüğe (menteşe); iç dikiş "
        "paylarını astar renginde biyeyle kapatın.",
        "Kontrol: ölçüler (THY sınırının altında), kapının rampa gibi yere inmesi, fermuar akışı, sap punterizleri, "
        "kapının düz yere inmesi, üst filenin fermuarla açılıp kapanması.",
    ]
    a = _openings("S", W, H, D, RT, door, back_end, up, info, "shell", "pu", pieces, strips, hardware, sequence, (150, 240))
    Lu = info["upper"]
    # front long side (gusset start): zipped slip pocket, handle roots; back long side: luggage sleeve
    up.box_mark("ön cep (fermuarlı)", 20, 70, a - 45, D - 140)
    up.box_mark("bavul kolu geçişi", Lu - a + 25, 0, 105, D)
    for x in (a - 25, Lu - a + 25):
        for y in (D / 2 - 95, D / 2 + 95):
            up.box_mark("sap", x - 25, y - 12.5, 30, 25)
    foam_f = foam("S17", "Gövde dolgusu", up, [("foam5", 1)], note="Gövde dikiş çizgisi boyutunda; kapak açıklığı dolgudan da kesilir")
    pocket = self_lined_pocket("S18", "Ön cep (fermuarlı)", D - 140, a - 45, [("shell", 1)], zip_bag=True,
                               note="Telefon, dışkı torbası, ödül maması")
    sleeve = flat_piece("S19", "Bavul kolu geçişi", D, 105, [("shell", 1)],
                        note="Arka uzun yana; üst ve alt kenarı kıvrılıp çıkılır, iki ucuna 150 mm fermuar: kapatınca evrak "
                             "cebi olur (pasaport, aşı karnesi)")
    pieces += [foam_f, pocket, sleeve]
    strips += [
        dict(name="Sap", material="Vegan deri, iki kat + 6 mm EVA, kenar boyalı", size="30 × 400 mm", qty=2,
             note="Uçları uzun yanların üst işaretlerine; iki sap üstte deri kuşakla birleşir"),
        dict(name="Sap birleşim kuşağı", material="Vegan deri, çıtçıtlı", size="70 × 110 mm", qty=1, note=""),
        dict(name="Omuz askısı", material="Kolon 38 mm gövde rengi, omuzda 60 × 220 mm dolgulu vegan deri ped",
             size="38 × 1350 mm", qty=1, note="Ayarlanabilir 800–1300 mm"),
        dict(name="D halka kulağı", material="Vegan deri 25 mm", size="25 × 80 mm", qty=2,
             note="Gövdenin üstünde, iki uçtan 25 mm içeride"),
    ]
    hardware += [
        dict(name="D halka", spec="38 mm, açık altın (mat)", qty=2, note=""),
        dict(name="Fırdöndü kanca", spec="38 mm, açık altın (mat)", qty=2, note="Omuz askısı"),
        dict(name="Ayar tokası", spec="38 mm, açık altın (mat)", qty=1, note=""),
        dict(name="Ön cep fermuarı", spec=f"#5 YKK metal diş, açık altın, {D - 140:.0f} mm", qty=1, note=""),
        dict(name="Bavul geçişi uç fermuarları", spec="#5 YKK metal diş, açık altın, 150 mm", qty=2, note="Evrak cebi"),
        dict(name="Marka etiketi", spec="Spacehugo vegan deri yama 45 × 22 mm, renksiz kabartma", qty=1, note="Ön cebin köşesi"),
        dict(name="Bakım ve içerik etiketi", spec="Saten baskı, Türkçe; max. köpek ağırlığı 6 kg yazılı", qty=1, note=""),
    ]
    pom = [("Uzunluk", D, 5), ("Genişlik (uç panel)", W, 5), ("Yükseklik (taban → üst, saplar hariç)", H, 5),
           ("THY kabin sınırı (U × G × Y)", "400 × 300 × 230", "—"),
           ("Kapı fermuarı (dikiş boyu)", round(info["zip_seam"]), 10), ("Üst oval file (uzunluk × genişlik)", "240 × 150", 3),
           ("Emniyet kordonu (kanca dahil)", 260, 10),
           ("En fazla köpek ağırlığı", "6 kg", "—")]
    assumptions = [
        "Ölçüler THY kabin sınırından 10 mm (uzunluk), 30 mm (genişlik) ve 5 mm (yükseklik) pay bırakır; numune "
        "doluyken ölçülür.",
        "6 kg köpek + ≤ 1,5 kg çanta = THY 8 kg toplam sınırının altında; çanta (pedler dahil) numunede tartılır.",
        "Termal iç duvarın ve iklim pedlerinin etkisi varsayım: numune içinde 30 °C ve 5 °C'de "
        "sıcaklık kaydıyla ölçülür. Tek pedde iki işlev (faz değiştiren malzeme, PCM) sonraki sürüm için araştırılır.",
        "Evcil file tedarikçisi ve yırtılma dayanımı: bulunamadı, numuneyle test (pençe ve diş).",
        "Kaza/çarpışma testi standardı yok; araçta emniyet kemeri geçişi bu sürümde yok.",
    ]
    data = dict(pieces=pieces, seams=s, info=info, strips=strips, hardware=hardware, pom=pom,
                sequence=sequence, assumptions=assumptions)
    _common("S", W, D, H, strips, hardware, pieces, sequence, 260, "shell")
    return signature.apply(data, "S", W, RB, D, lo, "shell", kind="pet", base_trim=True, weight_g=1500, zips=7, H=H,
                           back=back_end, trolley=False)


def lyra():
    W, H, D = 250, 280, 420
    RT, RB = 80, 25
    s = Seams()
    pieces, info = _body("Y", W, H, D, RT, RB, "pu", "pu", s, [("pu", 1), ("lining", 1)], [("pu", 1), ("lining", 1)])
    door, back_end, up, lo = pieces
    pieces[3].cuts = [("pu", 1), ("lining", 1)]
    strips, hardware, sequence = [], [], [
        "Kesim; gövdeye tela.",
        "Ön cep ve logo; sap ve D halka kulaklarını işaretlere teyelleyin.",
        "Halka: gövde ile alt körüğü birleştirin; kapı fermuarını gövdenin kapı kenarına dikin.",
        "Uç panelleri takın, iç dikiş paylarını biyeyle kapatın; ters çevirip elle şekillendirin (ütü yok).",
        "Kontrol: ölçüler, kapının rampa gibi inmesi, fermuar akışı, sap punterizleri, üst filenin açılıp kapanması.",
    ]
    a = _openings("Y", W, H, D, RT, door, back_end, up, info, "pu", "pu", pieces, strips, hardware, sequence, (140, 260))
    Lu = info["upper"]
    up.box_mark("ön cep (gizli mıknatıslı)", 20, 80, a - 40, D - 160)
    up.box_mark("logo", a / 2 - 6, D / 2 - 25, 12, 50)
    for x in (a - 25, Lu - a + 25):
        for y in (D / 2 - 75, D / 2 + 75):
            up.box_mark("sap", x - 25, y - 12.5, 30, 25)
    pocket = self_lined_pocket("Y17", "Ön dış cep", D - 160, a - 40, [("pu", 1)],
                               note="Gizli mıknatıslı; telefon, dışkı torbası, ödül maması")
    tela = foam("Y18", "Gövde telası", up, [("tela", 1)], note="Gövde dik dursun; kapak açıklığı teladan da kesilir")
    pieces += [pocket, tela]
    strips += [
        dict(name="Sap", material="Vegan deri 50 mm, içine Ø10 mm PE kordon (yuvarlak sap)", size="50 × 440 mm", qty=2,
             note="Sap boşluğu ~140 mm, omuza alınabilir"),
        dict(name="Omuz askısı", material="Vegan deri, iki kat, kenar boyalı, bitmiş 25 mm", size="25 × 1250 mm", qty=1,
             note="Çıkarılabilir, ayarlanabilir 750–1200 mm"),
        dict(name="D halka kulağı", material="Vegan deri 20 mm", size="20 × 70 mm", qty=2, note="Gövdenin üstünde, iki uçta"),
        dict(name="Bagaj etiketi", material="Vegan deri, iki kat, kenar boyalı", size="55 × 90 mm", qty=1,
             note="Sap köküne kayışla; içine kartvizit girer (köpeğin adı, telefon)"),
    ]
    hardware += [
        dict(name="D halka", spec="25 mm, açık altın (mat)", qty=2, note=""),
        dict(name="Fırdöndü kanca", spec="25 mm, açık altın (mat)", qty=2, note="Omuz askısı"),
        dict(name="Mıknatıslı çıtçıt", spec="14 mm gizli", qty=1, note="Ön cep"),
        dict(name="Marka", spec="Ön uzun yanda logo (seçenek L1/L2/L3)", qty=1, note=""),
        dict(name="Bakım ve içerik etiketi", spec="Saten baskı, Türkçe; max. köpek ağırlığı 4 kg yazılı", qty=1, note=""),
    ]
    pom = [("Uzunluk", D, 5), ("Genişlik (uç panel)", W, 5), ("Yükseklik (saplar hariç)", H, 5),
           ("Pegasus kabin sınırı (U × G × Y)", "500 × 320 × 320", "—"), ("Sap boşluğu", 140, 10),
           ("Kapı fermuarı (dikiş boyu)", round(info["zip_seam"]), 10), ("Üst oval file (uzunluk × genişlik)", "260 × 140", 3),
           ("En fazla köpek ağırlığı", "4 kg", "—")]
    assumptions = [
        "Yükseklik 280 mm THY kabin sınırını (230) aşar; Lyra şehir çantasıdır, Pegasus kabin ölçüsüne sığar.",
        "4 kg sınırı yuvarlak saplı yapı için öneri; numunede 6 kg ile çekme testi yapılır.",
        "Termal iç duvarın ve iklim pedlerinin etkisi varsayım; numunede 30 °C ve 5 °C'de ölçülür.",
    ]
    data = dict(pieces=pieces, seams=s, info=info, strips=strips, hardware=hardware, pom=pom,
                sequence=sequence, assumptions=assumptions)
    _common("Y", W, D, H, strips, hardware, pieces, sequence, 220, "pu")
    return signature.apply(data, "Y", W, RB, D, lo, "pu", kind="pet", base_trim=False, weight_g=1600, zips=5, H=H,
                           back=back_end, trolley=False)
