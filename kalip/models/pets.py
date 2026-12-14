"""Spacehugo Pets: two dog carriers (owner's request 2026-12-14; research in research/pets/competitors.md).

v2 (owner, 2026-12-15): the premium doctor-bag form of the Walkyone Duovera reference with its two openings,
one at the side and one on top, plus the approved climate ideas 1, 3, 4 and 5 (concept images in
~/dev/spacehugo/photos/pets-kapak):
  side door   one whole end panel is a mesh door in a leather frame; a zip runs over the top and down both
              sides to 50 mm above the floor, so the door drops down like a ramp (hinged at the bottom band)
  top lid     an oval mesh lid on top, zipped round three quarters, hinged on the fourth
v4 (owner, 2026-12-15, "aynen buradaki gibi"): the exterior now follows the Duovera construction read off its four
product photos (https://walkyone.com.tr/tr/urun/duovera): a two-tone duffel, light nubuck-look body with dark leather
overlays (top band, two vertical straps per long side carrying the handles, end straps with studs, D-rings and
buckles, a horizontal strap on the back side, dark base); a mesh side door framed in the body colour that unzips on
three sides and drops down; a second zip round each end (read here as a 60 mm expansion gusset); an oval mesh panel
in the top band that zips open; a zipped pocket along the top of the front panel; rolled handles; a luggage tag.
Our own: no Walkyone logo (Spacehugo patch), oat signature lining instead of red, light-gold hardware throughout.
The earlier climate ideas (season cover, awning, gauge, twin leather doors) are removed; only the inner winter
nest stays (inside, it does not change the look).
  5 winter nest    a removable quilted thermal wall liner, a teddy blanket flap on the cushion and a climate
                   pad pocket under the cushion (cooling gel pad in summer, insulating pad in winter)
The back end panel keeps a mesh window that is never covered, so air always has a way in.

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


def _duovera(p, W, H, D, RT, door, back_end, up, info, body, trim, pieces, strips, hardware, sequence, lid_wl):
    """Duovera construction on our ring: mesh door end, fixed mesh end, expansion gussets, top band with an oval
    zipped mesh panel, leather overlays (vertical straps, end straps, back strap), front zip pocket."""
    a = H - RT - HZ                      # straight run of each long side on the gusset (ring)
    lw, ll = lid_wl
    Lu = info["upper"]
    top_mid = Lu / 2
    band_drop = 55                       # the dark top band comes this far down each long side
    door.box_mark("kapı filesi (kesilip açılır)", FRAME, FRAME + 15, W - 2 * FRAME, H - 2 * FRAME - 15)
    door.note = (f"YAN KAPI: gövde renginde {FRAME} mm çerçeve, ortası kesilip koyu file takılır. Üç kenardan fermuar "
                 f"(üstten iki yana {HZ} mm'ye kadar); alt bant menteşe, kapı aşağı iner")
    back_end.box_mark("uç filesi (kesilip açılır)", FRAME, FRAME + 15, W - 2 * FRAME, H - 2 * FRAME - 15)
    back_end.note = f"ARKA UÇ: kapı ile aynı görünüm, {FRAME} mm çerçeve + file; açılmaz (sürekli havalandırma)"
    door_mesh = flat_piece(f"{p}5", "Kapı filesi", W - 2 * FRAME + 30, H - 2 * FRAME + 15, [("petmesh", 1)],
                           note="Boşluktan 15 mm taşar, içeriden çift dikiş; iç kenar deri biyeli")
    end_mesh = flat_piece(f"{p}6", "Arka uç filesi", W - 2 * FRAME + 30, H - 2 * FRAME + 15, [("petmesh", 1)],
                          note="Kapı filesiyle aynı")
    exp = flat_piece(f"{p}7", "Genişleme körüğü (iki uç)", round(info["zip_seam"] + 2 * HZ), 80, [(body, 2), ("lining", 2)],
                     note="Her uçta bir tane: uç paneli ile gövde arasına girer; dış fermuar kapalıyken içe katlanır, "
                          "açılınca uç 60 mm dışarı çıkar (köpek dinlenirken). Uçakta kapalı tutulur")
    up.box_mark("üst file açıklığı (kesilir)", top_mid - lw / 2, (D - ll) / 2, lw, ll)
    top_w = round(W - 2 * RT + 3.1416 * RT + 2 * band_drop)
    band = flat_piece(f"{p}8", "Üst bant (koyu deri kaplama)", top_w, D, [(trim, 1)],
                      note=f"Gövdenin üstünü kaplar, iki uzun yanda {band_drop} mm aşağı iner; alt kenarı ön cep fermuarına ve "
                           "arka yanda kenar dikişine girer; ortasındaki oval açıklık file ile birlikte kesilir")
    band.box_mark("oval file açıklığı", (top_w - lw) / 2, (D - ll) / 2, lw, ll)
    lid = stadium(f"{p}9", "Üst file panel (açılır)", ll, lw, [("petmesh", 1)],
                  note="Kenarı koyu deri biyeli; 3/4 çevresi fermuar, bir uzun kenarı menteşe; köpek üstten alınır, "
                       "kapalıyken üstten hava girer")
    pieces += [door_mesh, end_mesh, exp, band, lid]
    for x in (a - 30, Lu - a + 30):
        for y in (D / 2 - 95, D / 2 + 95):
            up.box_mark("dikey kayış (sap kökü)", x - a + 30, y - 15, a, 30)
        for y in (22, D - 52):
            up.box_mark("uç kayışı (perçinli)", x - a + 30, y, a, 30)
    lid_zip = 0.75 * (2 * (ll - lw) + 3.1416 * lw)
    strip_len = a + band_drop + 60
    strips += [dict(name="Dikey kayış (sap kökü)", material=f"Koyu vegan deri, iki kat, kenar boyalı", size=f"30 × {strip_len} mm",
                    qty=4, note="Her uzun yanda iki; üst banttan tabana iner, iki kenardan çıkılır; üst ucunda sapın "
                                "geçtiği toka. Duovera'daki siyah dikey şeritler"),
               dict(name="Uç kayışı (perçinli)", material="Koyu vegan deri, iki kat, kenar boyalı", size=f"30 × {strip_len} mm",
                    qty=4, note="Her uzun yanın iki ucunda; 4 dekoratif perçin, üstte D halka, altta toka"),
               dict(name="Arka yatay kayış (bavul geçişi)", material="Koyu vegan deri, iki kat, kenar boyalı",
                    size=f"30 × {round(D * 0.55)} mm", qty=1,
                    note="Arka yanda iki dikey kayış arasında, yalnız uçlarından dikilir: bavul kolu altından geçer"),
               dict(name="Uç çerçeve biyesi", material="Koyu vegan deri biye 20 mm",
                    size=f"20 × {round(4 * info['zip_seam'] + 4 * (W - 2 * 20)):.0f} mm", qty=1,
                    note="İki ucun çevresi, kapı ve genişleme fermuarlarının iki yanı"),
               dict(name="File biyesi", material="Koyu vegan deri biye 20 mm",
                    size=f"20 × {round(2 * 2 * (W + H) + 2 * (2 * (ll - lw) + 3.1416 * lw)):.0f} mm", qty=1, note="")]
    hardware += [dict(name="Kapı fermuarı", spec=f"#8 YKK metal diş, açık altın, {zipper(info['zip_seam']):.0f} mm, 2 sürgü",
                      qty=1, note="Kapı / gövde dikişinde, üç kenar"),
                 dict(name="Genişleme fermuarı", spec=f"#8 YKK metal diş, açık altın, {zipper(info['zip_seam'] + 2 * HZ):.0f} mm, 1 sürgü",
                      qty=2, note="Her uçta dış fermuar (Duovera'daki ikinci fermuar çizgisi)"),
                 dict(name="Üst file fermuarı", spec=f"#5 YKK metal diş, açık altın, {zipper(lid_zip):.0f} mm, 2 sürgü", qty=1,
                      note="Oval file panelin 3/4 çevresi"),
                 dict(name="Sap tokası", spec="25 mm, çinko alaşım, açık altın (mat)", qty=4, note="Dikey kayışların üst ucunda"),
                 dict(name="Uç kayışı tokası", spec="25 mm, çinko alaşım, açık altın (mat)", qty=4, note=""),
                 dict(name="Dekoratif perçin", spec="Ø7 mm kubbe perçin, açık altın (mat)", qty=16, note="Her uç kayışında 4"),
                 dict(name="D halka", spec="25 mm, açık altın (mat)", qty=4, note="Uç kayışlarında; ikisi omuz askısı için"),
                 dict(name="Fırdöndü kanca", spec="25 mm, açık altın (mat)", qty=2, note="Omuz askısı")]
    sequence[:0] = ["Uçlar: kapı ve arka uç panelin ortasını kesin, fileleri içeriden çift dikin, boşlukları deri biyeyle sarın.",
                    "Üst bant: oval açıklığı kesin, file paneli biyeleyip 3/4 fermuarla takın, bandı gövdenin üstüne yerleştirip "
                    "kenarlarından çıkın.",
                    "Kaplamalar: dikey kayışları, uç kayışlarını (perçin, D halka, toka) ve arka yatay kayışı işaretlere "
                    "çift dikişle dikin; sapları tokalardan geçirin.",
                    "Genişleme körükleri: körüğü uç panel ile gövde arasına, iç ve dış fermuarlarla birlikte dikin."]
    return a


def _body(p, W, H, D, RT, RB, s, end_cuts, ring_cuts):
    pieces, info = boxed_body(p, W, H, D, RT, RB, HZ, "edge", end_cuts, end_cuts, ring_cuts, s,
                              front_name="Yan kapı (uç panel)", back_name="Arka uç panel")
    pieces[2].name = "Gövde (iki uzun yan + üst)"
    pieces[2].note = ("Açık renk gövde, tek parça: iki uzun yan ve üst; üstüne koyu deri üst bant ve kayışlar dikilir. "
                      "Kayış, cep ve üst file yerleri işaretli")
    pieces[3].name = "Alt körük (taban + kapı menteşesi)"
    return pieces, info


def _model(p, W, H, D, RT, RB, lid, body, trim, tether, pocket_w):
    s = Seams()
    pieces, info = _body(p, W, H, D, RT, RB, s, [(body, 1), ("lining", 1)], [(body, 1), ("lining", 1)])
    door, back_end, up, lo = pieces
    pieces[3].cuts = [(trim, 1), ("lining", 1)]
    strips, hardware = [], []
    sequence = ["Kesim: gövde ve uçlar açık renk dış yüz + astar; alt körük koyu deri + astar; gövdeye tela.",
                "Ön cep: fermuarı üst bandın alt kenarına, cep torbasını içe dikin.",
                "Halka: gövde ile alt körüğü birleştirin; kapı fermuarını gövdenin kapı kenarına dikin.",
                "Uç panelleri takın, iç dikiş paylarını astar renginde biyeyle kapatın.",
                "Kontrol: ölçüler, kapının aşağı inmesi, fermuar akışı, genişleme körüklerinin açılıp kapanması, sap ve "
                "kayış punterizleri, perçinlerin sağlamlığı."]
    a = _duovera(p, W, H, D, RT, door, back_end, up, info, body, trim, pieces, strips, hardware, sequence, lid)
    up.box_mark("ön cep (fermuar üst bandın altında)", 55, (D - pocket_w) / 2, a - 60, pocket_w)
    up.box_mark("marka", a / 2 - 11, D / 2 - 22, 22, 45)
    pocket = self_lined_pocket(f"{p}17", "Ön cep (fermuarlı)", pocket_w, a - 60, [("lining", 1)], zip_bag=True,
                               note="Gövdenin içine asılı torba; fermuar ön yanın üstünde, üst bandın alt kenarında")
    tela = foam(f"{p}18", "Gövde telası", up, [("tela", 1)], note="Gövde dik dursun; üst file açıklığı teladan da kesilir")
    pieces += [pocket, tela]
    strips += [dict(name="Sap", material="Koyu vegan deri 50 mm, içine Ø10 mm PE kordon (yuvarlak sap)", size="50 × 460 mm",
                    qty=2, note="Uçları dikey kayışların tokalarından geçip kendi üstüne perçinlenir"),
               dict(name="Omuz askısı", material="Koyu vegan deri, iki kat, kenar boyalı, bitmiş 25 mm", size="25 × 1300 mm",
                    qty=1, note="Çıkarılabilir, ayarlanabilir"),
               dict(name="Bagaj etiketi", material="Koyu vegan deri, iki kat, kenar boyalı", size="60 × 100 mm", qty=1,
                    note="Ön sağ uç kayışının D halkasından sarkar; içine köpeğin adı ve telefon kartı girer")]
    hardware += [dict(name="Ön cep fermuarı", spec=f"#5 YKK metal diş, açık altın, {pocket_w:.0f} mm", qty=1, note=""),
                 dict(name="Marka", spec="Ön yanın ortasında logo (seçenek L1/L2/L3)", qty=1, note="")]
    return s, pieces, info, lo, back_end, strips, hardware, sequence


def sirius():
    W, H, D = 270, 225, 390          # width (end panel), height, length of the carrier
    RT, RB = 50, 20
    s, pieces, info, lo, back_end, strips, hardware, sequence = _model("S", W, H, D, RT, RB, (150, 240), "nubuck", "pu", 260, 220)
    hardware.append(dict(name="Bakım ve içerik etiketi", spec="Saten baskı, Türkçe; max. köpek ağırlığı 6 kg yazılı", qty=1, note=""))
    pom = [("Uzunluk (genişleme kapalı)", D, 5), ("Genişlik (uç panel)", W, 5), ("Yükseklik (taban → üst, saplar hariç)", H, 5),
           ("THY kabin sınırı (U × G × Y)", "400 × 300 × 230", "—"), ("Uzunluk (iki uç genişlemiş)", D + 120, 10),
           ("Kapı fermuarı (dikiş boyu)", round(info["zip_seam"]), 10), ("Üst file (uzunluk × genişlik)", "240 × 150", 3),
           ("Emniyet kordonu (kanca dahil)", 260, 10), ("En fazla köpek ağırlığı", "6 kg", "—")]
    assumptions = [
        "Ölçüler THY kabin sınırından 10 mm (uzunluk), 30 mm (genişlik) ve 5 mm (yükseklik) pay bırakır; genişleme "
        "körükleri uçakta kapalı tutulur. Numune doluyken ölçülür.",
        "6 kg köpek + ≤ 1,5 kg çanta = THY 8 kg toplam sınırının altında; çanta numunede tartılır.",
        "Duovera'daki uçlardaki ikinci fermuar çizgisi fotoğraftan genişleme körüğü olarak yorumlandı; ürün sayfasında açıklama yok.",
        "Evcil file tedarikçisi ve yırtılma dayanımı: bulunamadı, numuneyle test (pençe ve diş).",
        "Kaza/çarpışma testi standardı yok; araçta emniyet kemeri geçişi bu sürümde yok.",
    ]
    data = dict(pieces=pieces, seams=s, info=info, strips=strips, hardware=hardware, pom=pom,
                sequence=sequence, assumptions=assumptions)
    _common("S", W, D, H, strips, hardware, pieces, sequence, 260, "nubuck")
    return signature.apply(data, "S", W, RB, D, lo, "pu", kind="pet", base_trim=False, weight_g=1500, zips=8, H=H,
                           back=back_end, trolley=False)


def lyra():
    W, H, D = 250, 280, 420
    RT, RB = 60, 25
    s, pieces, info, lo, back_end, strips, hardware, sequence = _model("Y", W, H, D, RT, RB, (140, 260), "nubuck", "pu", 220, 250)
    hardware.append(dict(name="Bakım ve içerik etiketi", spec="Saten baskı, Türkçe; max. köpek ağırlığı 4 kg yazılı", qty=1, note=""))
    pom = [("Uzunluk (genişleme kapalı)", D, 5), ("Genişlik (uç panel)", W, 5), ("Yükseklik (saplar hariç)", H, 5),
           ("Pegasus kabin sınırı (U × G × Y)", "500 × 320 × 320", "—"), ("Uzunluk (iki uç genişlemiş)", D + 120, 10),
           ("Kapı fermuarı (dikiş boyu)", round(info["zip_seam"]), 10), ("Üst file (uzunluk × genişlik)", "260 × 140", 3),
           ("En fazla köpek ağırlığı", "4 kg", "—")]
    assumptions = [
        "Yükseklik 280 mm THY kabin sınırını (230) aşar; Lyra şehir çantasıdır, Pegasus kabin ölçüsüne sığar.",
        "4 kg sınırı yuvarlak saplı yapı için öneri; numunede 6 kg ile çekme testi yapılır.",
        "Duovera'daki uçlardaki ikinci fermuar çizgisi fotoğraftan genişleme körüğü olarak yorumlandı.",
    ]
    data = dict(pieces=pieces, seams=s, info=info, strips=strips, hardware=hardware, pom=pom,
                sequence=sequence, assumptions=assumptions)
    _common("Y", W, D, H, strips, hardware, pieces, sequence, 220, "nubuck")
    return signature.apply(data, "Y", W, RB, D, lo, "pu", kind="pet", base_trim=False, weight_g=1600, zips=8, H=H,
                           back=back_end, trolley=False)
