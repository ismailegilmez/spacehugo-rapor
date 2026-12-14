"""Spacehugo signature (v2 premium): the details every model shares.
Decisions and their sources: ~/dev/spacehugo/research/premium/upgrade-plan.md.

apply(data, ...) adds to a model's build result:
  - four metal feet (drill marks on the base of the lower gusset),
  - the set: padded changing mat with memory foam (diaper bags), stroller straps, key leash,
  - a natural cotton dust bag cut from two panels,
  - the premium hardware wording (YKK metal light-gold zips, engraved pulls, metal buckles),
  - the extra sewing steps, the packaging list and the target weight row.
v2.1 (owner's list, 2026-12-14) adds the family features every bag must have, only where the model lacks them:
  - a luggage sleeve on the back, stroller straps (lunch bags too),
  - an insulated bottle pocket, a separate hygienic pacifier pocket, a removable wet bag for used nappies,
  - a charging sleeve behind the phone pocket for a magnetic wireless power bank (Qi2 / MagSafe type),
  - the logo and zip-pull options by cost (data["options"])."""
import math

from core import Piece, rect
from parts import SA, flat_piece

# hardware wording upgrades, applied to every hardware spec of every model
SPEC_UPGRADES = [
    ("#8 spiral", "#8 YKK metal diş, açık altın (fırçalanmış)"),
    ("#5 metal dişli, altın", "#5 YKK metal diş, açık altın (fırçalanmış)"),
    ("#5 spiral", "#5 YKK metal diş, açık altın (fırçalanmış)"),
    ("#3 metal, altın", "#3 YKK metal diş, açık altın"),
    ("#3 spiral", "#3 YKK spiral, krem şerit (iç cep)"),
    ("plastik, siyah", "metal (çinko alaşım), açık altın"),
    ("25 mm plastik", "25 mm metal (çinko alaşım), açık altın"),
    ("25 mm, plastik", "25 mm metal (çinko alaşım), açık altın"),
    ("metal, nikel", "metal, açık altın (mat)"),
    (", nikel", ", açık altın (mat)"),
    ("altın", "açık altın"),
]

FEET = dict(name="Taban ayağı", spec="Metal çanta ayağı Ø12 mm, vidalı, açık altın (mat)", qty=4,
            note="Taban levhası ile birlikte takılır; delikler alt körükte işaretli")
PULL = dict(name="Fermuar çekeceği (imza)",
            spec="Çinko alaşım, açık altın (mat), \"spacehugo\" gravürlü + 12 mm vegan deri kuyruk", qty=0,
            note="Her sürgüye bir; aşağıdaki fermuar sayısı kadar")
PACKAGING = [
    "Toz torbası: doğal pamuk, büzgülü, tek renk logo baskı (kalıbı bu föyde).",
    "Hediye kutusu: kum rengi sert kutu, kapağında kabartma (blind deboss) logo; kutu ölçüsü çanta + 20 mm.",
    "İpek kâğıt: krem, logolu çıkartmayla kapatılır.",
    "Bakım kartı: Türkçe; silme, kurutma, saklama; fermuar ve askı bağlantılarına 5 yıl ücretsiz onarım (öneri).",
    "Teşekkür kartı ve çantanın cep haritası (her cebin önerilen kullanımı).",
    "Kutu içinde çanta, toz torbasına konmuş; set parçaları (ped, puset askıları) ayrı küçük kesede.",
]


# logo and zip-pull options, cheapest first; prices come from the workshop's and suppliers' quotes
OPTIONS = [
    dict(feature="Logo", code="L1", name="Deri yama (standart, şu anki)",
         spec="Krem vegan deri yama 45 × 22 mm, renksiz kabartma (blind deboss) \"spacehugo\", dört kenardan dikiş",
         cost="En düşük. Bir kez kabartma klişesi.", where="Bütün modeller"),
    dict(feature="Logo", code="L2", name="Doğrudan baskı (Vikose tarzı)",
         spec="Gövde panelinin kendisine küçük logo: vegan deride açık altın ya da renksiz sıcak varak, kumaşta ton sür ton "
              "serigrafi; 50 × 12 mm. Kesimden sonra, dikimden önce panele basılır",
         cost="Düşük-orta. Varak klişesi ya da serigrafi kalıbı; fire riski (hatalı baskıda panel atılır).",
         where="Bütün modeller; vegan deri gövdede en şık sonuç"),
    dict(feature="Logo", code="L3", name="Metal logo plakası (MCD BAG tarzı)",
         spec="Çinko döküm plaka 40 × 10 mm, açık altın (mat), içi oyma \"spacehugo\"; arkasında 2 tırnak, gövdeye "
              "tela + pul ile kilitlenir. Plakanın arkasına 30 × 50 mm takviye tela",
         cost="En yüksek. Döküm kalıbı + en az sipariş adedi; adet fiyatı yüksek.", where="Lux modeller için önerilir"),
    dict(feature="Fermuar çekeceği", code="Z1", name="Standart sürgü + vegan deri kuyruk (şu anki görünüm)",
         spec="YKK metal sürgünün kendi çekeceği, açık altın; ucunda 12 × 70 mm vegan deri kuyruk, kenar boyalı",
         cost="Düşük. Kalıp yok.", where="Bütün modeller"),
    dict(feature="Fermuar çekeceği", code="Z2", name="Logolu metal çekecek (MCD BAG tarzı)",
         spec="Özel döküm çinko çekecek 35 × 10 mm, açık altın (mat), üzerinde gravür \"spacehugo\"; deri yok",
         cost="Orta-yüksek. Döküm kalıbı + en az sipariş adedi; çekecek başına adet fiyatı.",
         where="Lux modeller ve ana bölme fermuarları için önerilir"),
]
CHARGE_NOTE = ("Telefon cebinin çanta tarafındaki iç yüzüne, cebin dibinden 25 mm yukarıdan başlayarak dikilir; "
               "manyetik kablosuz powerbank (Qi2 / MagSafe tipi) buraya girer, telefon cebe konunca arkası ona yaslanır. "
               "Telefonla powerbank arasında yalnız 2 kat ince kumaş kalır (toplam ≤ 2 mm): burada folyo, köpük, tela, "
               "mıknatıs, metal YOK, çünkü kablosuz şarjı keser. Powerbank çanta ile satılmaz.")


def feet_marks(lo, lower_len, W, rb, D):
    """Four feet on the flat base of the lower gusset, 30 mm in from the base corners."""
    half = W / 2 - rb - 30
    for dx in (-half, half):
        for y in (30, D - 30):
            lo.drill((lower_len / 2 + dx, y))
    lo.label((lower_len / 2, D - 14), "4 metal ayak (Ø12)")


def apply(data, prefix, W, rb, D, lo, shell, kind="backpack", mat=True, base_trim=False, weight_g=None,
          zips=1, H=None, back=None, trolley=True):
    pieces, strips, hw, seq, pom = (data[k] for k in ("pieces", "strips", "hardware", "sequence", "pom"))

    for h in hw:
        for a, b in SPEC_UPGRADES:
            if a in h["spec"] and "açık altın" not in h["spec"]:
                h["spec"] = h["spec"].replace(a, b)
    hw[:] = [h for h in hw if h["name"] not in ("Fermuar çekeceği",)]
    strips[:] = [s for s in strips if s["name"] not in ("Fermuar çekeceği", "Püskül")]
    pull = dict(PULL, qty=zips)
    hw.append(pull)

    feet_marks(lo, data["info"]["lower"], W, rb, D)
    hw.append(dict(FEET))

    if base_trim:
        # vegan-leather base trim: covers the flat base and 30 mm up each corner curve
        L = W - 2 * rb + math.pi * rb + 60
        pieces.append(flat_piece(f"{prefix}21", "Taban deri kaplaması", L, D, [("pu", 1)],
                                 note="Alt körüğün taban bölgesine kenarından 3 mm'den üstten dikilir, "
                                      "körükle birlikte dikişe girer; ayak delikleri buradan da açılır"))
        lo.box_mark("taban deri kaplaması", data["info"]["lower"] / 2 - L / 2, 0, L, D)

    if kind == "backpack":
        if mat:
            top = Piece(f"{prefix}22", "Alt açma pedi", rect(600, 340, rb=40, rt=40), [(shell, 1), ("tpu", 1)], 0.0,
                        note="Kenarlar 25 mm biye (gövde rengi); üst yüz silinebilir TPU; dikiş payı yok")
            for y in (200, 400):
                top.mark("katlama (dikiş)", [(0, y), (340, y)], closed=False)
            foam = Piece(f"{prefix}23", "Alt açma pedi dolgusu", rect(580, 320, rb=30, rt=30), [("memfoam", 1)], 0.0,
                         note="Ped − 10 mm her kenardan; hafızalı köpük")
            pieces += [top, foam]
            strips.append(dict(name="Ped biyesi", material="Biye 25 mm, gövde rengi", size="25 × 1950 mm", qty=1,
                               note="Pedin çevresi + 30 mm"))
            pom.append(("Alt açma pedi (açık)", "600 × 340", 5))
        strips.append(dict(name="Anahtar kordonu", material="Kolon 15 mm, gövde rengi", size="15 × 300 mm", qty=1,
                           note="İç cebin yanına dikilir, ucunda küçük fırdöndü kanca"))
        hw += [dict(name="Küçük fırdöndü kanca", spec="12 mm, açık altın", qty=1, note="Anahtar kordonu"),
               dict(name="Mıknatıslı çıtçıt", spec="18 mm, gizli (kumaş içine)", qty=1,
                    note="Islak mendil cebi kapağı")]

    names = " ".join([pc.name.lower() for pc in pieces] + [x["name"].lower() for x in strips])
    has_foil = any(m == "foil" for pc in pieces for m, _ in pc.cuts)
    # stroller straps: every baby bag hangs on a pram (not the pet carriers)
    if kind != "pet":
      strips.append(dict(name="Puset askısı", material="Vegan deri, iki kat, kenar boyalı", size="25 × 240 mm (bitmiş)",
                         qty=2, note="Uçlarında fırdöndü kanca; çantanın sap köklerindeki D halkalara takılır"))
      hw.append(dict(name="Fırdöndü kanca (puset askısı)", spec="20 mm, çinko alaşım, açık altın (mat)", qty=4,
                     note="Her askının iki ucuna"))
    # luggage sleeve: every bag slides over a suitcase handle
    if trolley and "bavul" not in names:
        sh = 80 if kind == "lunch" else 105
        y0 = 50 if kind == "lunch" else 90
        if kind == "pet":
            y0 = 60
        pieces.append(flat_piece(f"{prefix}25", "Bavul kolu geçişi", W, sh, [(shell, 1)],
                                 note=f"Üst ve alt kenarı 10 mm kıvırıp çıkın; arka panele işaretten iki yatay dikişle, yanları "
                                      f"körük dikişine; içinden {sh - 25} mm yüksekliğinde açıklık kalır (bavul kolu girsin)"))
        if back is not None:
            back.box_mark("bavul kolu geçişi", 0, y0, W, sh - 25)
        seq.insert(1, "Bavul kolu geçişi: kenarlarını kıvırıp çıkın, arka paneldeki işarete üst ve alt kenardan dikin; "
                      "yan kenarlar körük dikişine girer.")
    if kind == "backpack":
        # insulated bottle pocket where the model has none
        if not has_foil:
            pieces.append(flat_piece(f"{prefix}26", "Termal biberon cebi (2 bölme)", 220, 180, [("lining", 1), ("foil", 1)],
                                     note="Astar + folyo üst kenardan birleştirilir, 20 mm lastik kanalı; ortadan bölme dikişi; "
                                          "arka astara dikilir"))
            strips.append(dict(name="Termal cep lastiği", material="Lastik 20 mm", size="20 × 150 mm", qty=1, note=""))
        # pacifier: its own hygienic pocket, apart from bottles and nappies
        pieces.append(flat_piece(f"{prefix}27", "Emzik cebi", 100, 250, [("lining", 1), ("tpu", 1)],
                                 note="Ortadan katlanır (100 × 120 cep + 10 mm pay); iç yüzü silinebilir TPU; ağzı vegan deri "
                                      "tırnak + mıknatıslı çıtçıtla kapanır; biberon ceplerinden uzakta, ön astara dikilir"))
        strips.append(dict(name="Emzik cebi tırnağı", material="Vegan deri, iki kat, kenar boyalı", size="20 × 60 mm", qty=1,
                           note="Cebin üst ortasına"))
        hw.append(dict(name="Mıknatıslı çıtçıt (emzik cebi)", spec="14 mm, gizli", qty=1, note="Tırnak ile cep arası"))
        # used nappies: a removable wet bag where the model has none
        if "kirli" not in names:
            pieces.append(Piece(f"{prefix}28", "Kirli bezi torbası (ön/arka)", rect(250, 200, rb=20), [(shell, 2), ("tpu", 2)], SA,
                                note="Dış kumaş + su geçirmez TPU iç kat; dikişler içeriden su geçirmez bantla kapatılır; "
                                     "üstte fermuar; yan dikişte 25 mm kulak + çıtçıt, çantanın içindeki D halkaya bağlanır"))
            hw += [dict(name="Kirli bezi torbası fermuarı", spec="#5 YKK metal diş, açık altın, 260 mm", qty=1, note=""),
                   dict(name="Dikiş bandı", spec="Su geçirmez TPU dikiş bandı 20 mm", qty=1, note="Torbanın iç dikişleri, ~800 mm")]
            pom.append(("Kirli bezi torbası", "250 × 200", 3))
            pull["qty"] += 1
            seq.insert(len(seq) - 1, "Kirli bezi torbası: fermuarı iki kata dikin, yan ve alt kenarları kapatın, iç dikişlere "
                                     "TPU dikiş bandını sıcak presle yapıştırın; kulağı ve çıtçıtı takın.")
        # charging sleeve behind the phone pocket
        pieces.append(flat_piece(f"{prefix}29", "Şarj cebi (powerbank kılıfı)", 85, 250, [("lining", 1)],
                                 note="Ortadan katlanır: 85 × 120 kılıf, 75 × 110 mm iç ölçü (çoğu manyetik powerbank "
                                      "~70 × 105 × 13 mm). " + CHARGE_NOTE))
        seq.insert(len(seq) - 1, "Şarj cebi: kılıfı katlayıp yanlarını dikin, telefon cebinin çanta tarafındaki iç yüzüne dibinden "
                                 "25 mm yukarıdan dikin. Araya tela ya da köpük koymayın.")
    data["options"] = OPTIONS
    cw = W + D + 60
    ch = (H or W) + D // 2 + 80
    dust = flat_piece(f"{prefix}24", "Toz torbası", cw, ch, [("cotton", 2)],
                      note="Üstte 30 mm büzgü kanalı, doğal pamuk kordon; logo baskısı ön yüzün ortasına")
    dust.mark("büzgü kanalı", [(0, ch - 30), (cw, ch - 30)], closed=False)
    dust.box_mark("logo baskı", cw / 2 - 40, ch / 2, 80, 20)
    pieces.append(dust)
    strips.append(dict(name="Toz torbası kordonu", material="Pamuk kordon Ø5 mm, natürel", size=f"{2 * cw + 300:.0f} mm",
                       qty=1, note="Büzgü kanalından geçer"))

    seq.insert(len(seq) - 1, "Ayaklar: taban levhasını yerleştirmeden önce alt körükteki 4 işaretten delip metal "
                             "ayakları levhayla birlikte vidalayın.")
    if kind == "backpack":
        seq.insert(len(seq) - 1, "Set: alt açma pedini (üst yüz + hafızalı köpük + alt yüz) çevreden biye ile kapatın, "
                                 "katlama dikişlerini atın; puset askılarını iki kat birleştirip kenar boyası sürün, "
                                 "kancaları takın.")
    seq.append("Paketleme: çantayı toz torbasına, set parçalarını küçük keseye koyup ipek kâğıtla hediye kutusuna "
               "yerleştirin; bakım ve teşekkür kartını kapağın altına koyun.")
    if weight_g:
        pom.append(("Ağırlık (hedef, numunede tartılır)", f"≤ {weight_g} g", "—"))
    data["packaging"] = PACKAGING if kind != "pet" else [
        x.replace("set parçaları (ped, puset askıları) ayrı küçük kesede", "yastık ve taban levhası çantanın içinde yerinde")
        .replace("Teşekkür kartı ve çantanın cep haritası (her cebin önerilen kullanımı).",
                 "Teşekkür kartı ve ilk yolculuk kartı (çantaya alıştırma, emniyet kordonu, havayolu ölçüleri).")
        for x in PACKAGING]
    return data
