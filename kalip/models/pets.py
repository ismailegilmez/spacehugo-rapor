"""Spacehugo Pets: two dog carriers (owner's request 2026-12-14; research in research/pets/competitors.md).

v2 (owner, 2026-12-15): the premium doctor-bag form of the Walkyone Duovera reference with its two openings,
one at the side and one on top, plus the approved climate ideas 1, 3, 4 and 5 (concept images in
~/dev/spacehugo/photos/pets-kapak):
  side door   one whole end panel is a mesh door in a leather frame; a zip runs over the top and down both
              sides to 50 mm above the floor, so the door drops down like a ramp (hinged at the bottom band)
  top lid     an oval mesh lid on top, zipped round three quarters, hinged on the fourth
  1 season cover   reversible, magnet-held cover over the side door: quilted insulated winter face, light
                   reflective perforated summer face
  3 sun awning     a leather visor hinged on the top lid: propped on two folding stays it shades the mesh and
                   lets air through (summer), laid flat it closes the top (winter)
  4 comfort gauge  a small dial thermometer on the long side whose stem reads the air inside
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
    liner_l = 2 * D + W - 40
    liner_h = H - 70
    liner = flat_piece(f"{p}15", "Termal iç duvar (çıkarılabilir)", liner_l, liner_h, [("lining", 2), ("thermo", 1)], r=10,
                       note="İki astar arasında ısı yalıtım vatkası, 50 mm baklava kapitone; iki uzun yan + arka uç "
                            "duvarını sarar (kapı ve arka file pencere açık kalır: pencere hizası kesilir); 8 çıtçıtla "
                            "takılır, kışın takılır, yazın çıkarılır")
    liner.box_mark("arka file pencere hizası (kesilir)", D - 20 + 50, liner_h - 120, W - 140, 90)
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
    """The side door (door panel), the top lid with its awning visor, the season cover, the back window."""
    a = H - RT - HZ                      # straight run of each long side on the gusset
    lw, ll = lid_wl                      # lid width across the bag, length along it
    top_mid = info["upper"] / 2
    # side door: mesh inside a leather frame; the zip sits in the door / ring seam over the top down to HZ
    door.box_mark("kapı filesi (kesilip açılır)", FRAME, FRAME + 15, W - 2 * FRAME, H - 2 * FRAME - 15)
    door.note = (f"YAN KAPI: dış {frame_mat} çerçeve {FRAME} mm, ortası kesilip file takılır. Üstten iki yana {HZ} mm'ye "
                 "kadar fermuar; alt bant menteşedir, kapı rampa gibi yere iner. Çerçevede 6 gizli mıknatıs (mevsim "
                 "kapağının karşılığı)")
    back_end.box_mark("arka file pencere (kesilip açılır, hiç örtülmez)", 70, H - 130, W - 140, 90)
    door_mesh = flat_piece(f"{p}5", "Kapı filesi", W - 2 * FRAME + 30, H - 2 * FRAME + 15, [("petmesh", 1)],
                           note="Kapı boşluğundan 15 mm taşar, içeriden çift dikiş; iç kenar deri biyeyle temiz")
    back_mesh = flat_piece(f"{p}6", "Arka pencere filesi", W - 110, 120, [("petmesh", 1)],
                           note="Pencereden 15 mm taşar; bu pencere hiçbir mevsimde örtülmez (sürekli hava girişi)")
    # 1 season cover: same outline as the door, a little smaller; two faces round an insulating core
    cover = panel(f"{p}7", "Mevsim kapağı (çift yüzlü)", W - 10, H - HZ - 5, max(RT - 5, 5), 8, 0,
                  [(frame_mat, 1), ("reflect", 1), ("thermo", 1)],
                  note="KIŞ yüzü: vegan deri/kumaş, 40 mm baklava kapitone, arasında ısı yalıtım vatkası. YAZ yüzü: açık "
                       "renk ısı yansıtan kumaş, Ø3 mm lazer delikli. Kenarlar deri biyeli; çevrede 6 gizli mıknatıs, "
                       "kapı çerçevesine iki yüzü de tutar; çıkarınca üst kapağın altındaki cebe yassı girer")
    # top lid: a mesh oval, zip round 3/4, hinged on the back long side; the visor hinges on the same edge
    up.box_mark("üst kapak açıklığı (kesilir)", top_mid - lw / 2, (D - ll) / 2, lw, ll)
    lid = stadium(f"{p}8", "Üst kapak filesi", ll, lw, [("petmesh", 1)],
                  note="Kenarı vegan deri biyeyle sarılır; 3/4 çevresine fermuar, bir uzun kenarı menteşe dikişi")
    visor = stadium(f"{p}9", "Güneş tentesi (üst kapak siperi)", ll + 10, lw + 10, [(frame_mat, 1), ("board", 1), ("lining", 1)],
                    note="Dış yüz vegan deri, arada 1,5 mm PP levha, iç yüz astar; kenarları deri biyeli. Üst kapağın "
                         "menteşe kenarına dikilir. YAZ: iki katlanır kolla ~110 mm yükselir, fileyi gölgeler, hava "
                         "her yandan girer. KIŞ: fileye yatar, 2 gizli mıknatısla kapanır")
    pieces += [door_mesh, back_mesh, cover, lid, visor]
    lid_zip = 0.75 * (2 * (ll - lw) + 3.1416 * lw)
    strips += [dict(name="Kapı ve pencere biyesi", material="Vegan deri biye 20 mm, gövde rengi",
                    size=f"20 × {2 * (W + H) + 2 * (W - 140 + 90) + 60:.0f} mm", qty=1, note="Kapı boşluğu ve arka pencere"),
               dict(name="Mevsim kapağı ve tente biyesi", material="Vegan deri biye 20 mm, gövde rengi",
                    size=f"20 × {2 * (W + H) + 2 * (2 * (ll - lw) + 3.1416 * lw) + 80:.0f} mm", qty=1, note=""),
               dict(name="Mevsim kapağı saklama cebi", material="Astar, tek kat, üst kenarı lastikli", size=f"{W} × {H - 60} mm",
                    qty=1, note="Üst kapak açıklığının arka kenarı altında, iç astara; kapak yassı girer")]
    hardware += [dict(name="Kapı fermuarı", spec=f"#8 YKK metal diş, açık altın, {zipper(info['zip_seam']):.0f} mm, 2 sürgü",
                      qty=1, note="Kapı / gövde dikişinde, üstten iki yana; köpek dişine dayanıklı metal diş"),
                 dict(name="Üst kapak fermuarı", spec=f"#5 YKK metal diş, açık altın, {zipper(lid_zip):.0f} mm, 2 sürgü", qty=1,
                      note="Kapağın 3/4 çevresi"),
                 dict(name="Gizli mıknatıs (mevsim kapağı)", spec="Ø15 mm neodim, kumaş içine dikilen kılıflı", qty=12,
                      note="6 kapı çerçevesinde, 6 kapakta; iki yüz de tutar (kutup sırası numunede)"),
                 dict(name="Katlanır tente kolu", spec="Kilitli kapak makası 120 mm, pirinç/çinko, açık altın (mat)", qty=2,
                      note="Tenteyi ~110 mm yukarıda tutar; kapanınca kapak kenarına yatar"),
                 dict(name="Gizli mıknatıs (tente)", spec="Ø12 mm neodim, kılıflı", qty=4, note="Tente kışın fileye yatınca"),
                 dict(name="Konfor göstergesi",
                      spec="Kadranlı bimetal termometre Ø35 mm, paslanmaz gövde, açık altın (mat) çerçeve; 40 mm sonda "
                           "gövdeden içeri girer; özel kadran: rakamsız üç bölge (soğuk / uygun / sıcak)", qty=1,
                      note="Bölge sınırları öneri: < 10 °C, 10–26 °C, > 26 °C; veteriner görüşüyle kesinleşir. Ø8 mm metal "
                           "kuşgözünden geçer, içte kauçuk contayla sıkılır")]
    sequence[:0] = ["Kapı: kapı panelinin ortasını kesin, fileyi içeriden çift dikin, boşluğu deri biyeyle sarın, çerçeveye 6 "
                    "mıknatısı yerleştirin. Arka uç panelin penceresini aynı şekilde yapın.",
                    "Üst kapak: körükteki açıklığı kesip kenarını biyeyle temizleyin; file kapağı biyeleyin, 3/4 fermuarı "
                    "takın, menteşe kenarına tenteyi birlikte dikin; katlanır kolları ve mıknatısları takın.",
                    "Mevsim kapağı: kış yüzünü vatkayla kapitone edin, yaz yüzünü lazer deldirin, iki yüzü mıknatıslarla "
                    "birlikte birleştirip çevresini biyeleyin."]
    return a


def _body(p, W, H, D, RT, RB, shell, frame_mat, s, door_cuts, ring_cuts):
    pieces, info = boxed_body(p, W, H, D, RT, RB, HZ, "edge", door_cuts, [(frame_mat, 1), ("lining", 1)], ring_cuts, s,
                              front_name="Yan kapı (uç panel)", back_name="Arka uç panel")
    pieces[2].name = "Gövde (iki uzun yan + üst)"
    pieces[2].note = ("Tek parça: iki uzun yan ve üst; kapı kenarına kapı fermuarı dikilir. Üstte kapak açıklığı, yanlarda "
                      "cep, gösterge ve sap yerleri işaretli")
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
        "Bavul geçişi ve ön cep; gösterge kuşgözü; sap ve D halka kulaklarını işaretlere teyelleyin.",
        "Halka: gövde ile alt körüğü birleştirin; kapı fermuarını gövdenin kapı kenarına dikin.",
        "Uç panelleri takın: arka uç düz dikiş, kapı fermuarın öbür tarafına ve alt körüğe (menteşe); iç dikiş "
        "paylarını astar renginde biyeyle kapatın.",
        "Kontrol: ölçüler (THY sınırının altında), kapının rampa gibi yere inmesi, fermuar akışı, sap punterizleri, "
        "mevsim kapağının iki yüzünün de mıknatısla oturması, tente kollarının kilitlenmesi, gösterge sızdırmazlığı.",
    ]
    a = _openings("S", W, H, D, RT, door, back_end, up, info, "shell", "pu", pieces, strips, hardware, sequence, (150, 240))
    Lu = info["upper"]
    # front long side (gusset start): zipped slip pocket, gauge, handle roots; back long side: luggage sleeve
    up.box_mark("ön cep (fermuarlı)", 20, 70, a - 45, D - 140)
    up.drill((a - 15, D / 2 + 120))
    up.label((a - 15, D / 2 + 135), "konfor göstergesi Ø8 kuşgözü")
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
           ("Kapı fermuarı (dikiş boyu)", round(info["zip_seam"]), 10), ("Üst kapak (uzunluk × genişlik)", "240 × 150", 3),
           ("Tente açıkken yükseklik", "~110", 10), ("Emniyet kordonu (kanca dahil)", 260, 10),
           ("En fazla köpek ağırlığı", "6 kg", "—")]
    assumptions = [
        "Ölçüler THY kabin sınırından 10 mm (uzunluk), 30 mm (genişlik) ve 5 mm (yükseklik) pay bırakır; tente açıkken çanta "
        "230 mm'yi geçer, uçakta tente kapalı taşınır. Numune doluyken ölçülür.",
        "6 kg köpek + ≤ 1,5 kg çanta = THY 8 kg toplam sınırının altında; çanta (pedler dahil) numunede tartılır.",
        "Konfor göstergesinin bölge sınırları ve iklim pedlerinin etkisi varsayım: numune içinde 30 °C ve 5 °C'de "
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
        "Ön cep ve logo; gösterge kuşgözü; sap ve D halka kulaklarını işaretlere teyelleyin.",
        "Halka: gövde ile alt körüğü birleştirin; kapı fermuarını gövdenin kapı kenarına dikin.",
        "Uç panelleri takın, iç dikiş paylarını biyeyle kapatın; ters çevirip elle şekillendirin (ütü yok).",
        "Kontrol: ölçüler, kapının rampa gibi inmesi, fermuar akışı, sap punterizleri, mevsim kapağı ve tente.",
    ]
    a = _openings("Y", W, H, D, RT, door, back_end, up, info, "pu", "pu", pieces, strips, hardware, sequence, (140, 260))
    Lu = info["upper"]
    up.box_mark("ön cep (gizli mıknatıslı)", 20, 80, a - 40, D - 160)
    up.box_mark("logo", a / 2 - 6, D / 2 - 25, 12, 50)
    up.drill((a - 15, D / 2 + 140))
    up.label((a - 15, D / 2 + 155), "konfor göstergesi Ø8 kuşgözü")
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
           ("Kapı fermuarı (dikiş boyu)", round(info["zip_seam"]), 10), ("Üst kapak (uzunluk × genişlik)", "260 × 140", 3),
           ("En fazla köpek ağırlığı", "4 kg", "—")]
    assumptions = [
        "Yükseklik 280 mm THY kabin sınırını (230) aşar; Lyra şehir çantasıdır, Pegasus kabin ölçüsüne sığar.",
        "4 kg sınırı yuvarlak saplı yapı için öneri; numunede 6 kg ile çekme testi yapılır.",
        "Konfor göstergesi bölgeleri ve iklim pedlerinin etkisi varsayım; numunede 30 °C ve 5 °C'de ölçülür.",
    ]
    data = dict(pieces=pieces, seams=s, info=info, strips=strips, hardware=hardware, pom=pom,
                sequence=sequence, assumptions=assumptions)
    _common("Y", W, D, H, strips, hardware, pieces, sequence, 220, "pu")
    return signature.apply(data, "Y", W, RB, D, lo, "pu", kind="pet", base_trim=False, weight_g=1600, zips=5, H=H,
                           back=back_end, trolley=False)
