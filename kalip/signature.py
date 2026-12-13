"""Spacehugo signature (v2 premium): the details every model shares.
Decisions and their sources: ~/dev/spacehugo/research/premium/upgrade-plan.md.

apply(data, ...) adds to a model's build result:
  - four metal feet (drill marks on the base of the lower gusset),
  - the set: padded changing mat with memory foam (diaper bags), stroller straps, key leash,
  - a natural cotton dust bag cut from two panels,
  - the premium hardware wording (YKK metal light-gold zips, engraved pulls, metal buckles),
  - the extra sewing steps, the packaging list and the target weight row."""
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


def feet_marks(lo, lower_len, W, rb, D):
    """Four feet on the flat base of the lower gusset, 30 mm in from the base corners."""
    half = W / 2 - rb - 30
    for dx in (-half, half):
        for y in (30, D - 30):
            lo.drill((lower_len / 2 + dx, y))
    lo.label((lower_len / 2, D - 14), "4 metal ayak (Ø12)")


def apply(data, prefix, W, rb, D, lo, shell, kind="backpack", mat=True, base_trim=False, weight_g=None,
          zips=1, H=None):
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
        strips.append(dict(name="Puset askısı", material="Vegan deri, iki kat, kenar boyalı", size="25 × 240 mm (bitmiş)",
                           qty=2, note="Uçlarında fırdöndü kanca; çantanın sap köklerindeki D halkalara takılır"))
        strips.append(dict(name="Anahtar kordonu", material="Kolon 15 mm, gövde rengi", size="15 × 300 mm", qty=1,
                           note="İç cebin yanına dikilir, ucunda küçük fırdöndü kanca"))
        hw += [dict(name="Fırdöndü kanca (puset askısı)", spec="20 mm, çinko alaşım, açık altın (mat)", qty=4,
                    note="Her askının iki ucuna"),
               dict(name="Küçük fırdöndü kanca", spec="12 mm, açık altın", qty=1, note="Anahtar kordonu"),
               dict(name="Mıknatıslı çıtçıt", spec="18 mm, gizli (kumaş içine)", qty=1,
                    note="Islak mendil cebi kapağı")]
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
    data["packaging"] = PACKAGING
    return data
