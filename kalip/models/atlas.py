"""Atlas (ex-Po'Bag): laptop backpack, 420 H x 400 W x 140 D.
The listing said 350 wide, but a 15.6" laptop (~360 mm) does not fit a 350 mm body; the owner chose
400 mm and a 15.6" sleeve on 2026-12-14.
Construction from the listing photos: rounded box body with a split zip gusset; a horizontal zip pocket
across the upper front with reflective piping; a lower patch pocket with a bound flap; side bottle pockets
with bound tops (one insulated); a padded 15.6" laptop sleeve with a hook-and-loop strap inside against
the back; padded straps with ladder locks; a padded grab handle; a webbing band on the back."""
import signature
from core import Piece, rect
from parts import (SA, Seams, boxed_body, self_lined_pocket, bound_flap, flat_piece, foam, binding_length, zipper)

W, H, D = 400, 420, 140
RT, RB, HZ = 50, 40, 220
SLEEVE_H = 300


def build():
    s = Seams()
    pieces, info = boxed_body("T", W, H, D, RT, RB, HZ, "split",
                              [("shell", 1), ("lining", 1), ("tela", 1)], [("shell", 1), ("lining", 1)],
                              [("shell", 2), ("lining", 2)], s, chain=9.0)   # #8 spiral chain
    front, back, up, lo = pieces
    lo.cuts = [("shell", 1), ("lining", 1)]

    # upper horizontal zip pocket
    front.box_mark("fermuarlı cep ağzı 300 (iki yanında ton sür ton biye)", (W - 300) / 2, 325, 300, 8)
    upper_bag = self_lined_pocket("T5", "Üst fermuarlı cep torbası", 320, 150, [("lining", 1)],
                                  note="Ağız ön panelde y = 325 mm", zip_bag=True)
    # lower patch pocket and bound flap
    pw, ph, pb = 260, 150, 30
    front.box_mark("alt cep", (W - pw) / 2, pb, pw, ph)
    front.mark("kapak dikiş çizgisi", [((W - 270) / 2, pb + ph + 15), ((W + 270) / 2, pb + ph + 15)], closed=False)
    front.box_mark("etiket", (W + pw) / 2 - 60, pb + 12, 45, 22)
    pocket = self_lined_pocket("T6", "Alt cep", pw, ph, [("shell", 1)])
    flap = bound_flap("T7", "Alt cep kapağı", 270, 85, 20, [("shell", 2)], note="Yan ve alt kenar 20 mm biye, gövde rengi")
    pieces += [upper_bag, pocket, flap]

    # side bottle pockets on the lower gusset side regions (HZ - RB = 180 mm long)
    mouth_bound = lambda t: 0.0 if t == "top" else SA          # bound mouth: no seam allowance on top
    side = Piece("T8", "Yan biberon cebi", rect(D + 30, 160), [("shell", 2)], mouth_bound,
                 note="Ağız kenarı 20 mm biye (gövde rengi) + lastik (dikiş payı yok); alt kenarda iki pli")
    side_foil = Piece("T9", "Termal yan cep iç katı", rect(D + 30, 160), [("foil", 1)], mouth_bound,
                      note="Bir yan cebin içine; ağzı biyeye birlikte girer")
    side.texts.append(((D / 2 + 15, 150), "ağız kenarı biyeli"))
    lo.box_mark("yan cep", 12, 0, 160, D)          # mouth 12 mm below the zip-gusset seam
    lo.box_mark("yan cep", info["lower"] - 172, 0, 160, D)
    pieces += [side, side_foil]

    # laptop sleeve inside against the back: lower back outline, top edge bound
    sleeve = Piece("T10", "Laptop bölmesi ön katı", rect(W, SLEEVE_H, rb=RB), [("lining", 2)],
                   lambda t: 0.0 if t == "top" else SA, note="Üst kenar biyeli; yanlar ve alt gövde dikişine")
    sleeve_foam = Piece("T11", "Laptop bölmesi dolgusu", rect(W - 20, SLEEVE_H - 10, rb=RB - 10), [("foam5", 2)], 0.0,
                        note="İki kat 5 mm = 10 mm; dikiş payı yok")
    s.add("Laptop bölmesi alt kısmı = arka panelin aynı bölgesi",
          sleeve.outline.between((0, SLEEVE_H), (W, SLEEVE_H)), back.outline.between((0, SLEEVE_H), (W, SLEEVE_H)))
    back_foam = foam("T12", "Sırt dolgusu", back, [("foam5", 1)])
    for x in (W / 2 - 60, W / 2 + 60):
        back.box_mark("askı üst (38 mm kolon)", x - 19, H - 50, 38, 30)
    for x in (35, W - 60):
        back.box_mark("alt bağlantı", x, 0, 25, 30)
    back.box_mark("sırt kolonu bandı = bavul kolu geçişi", 0, 200, W, 38)
    back.box_mark("tutma sapı", W / 2 - 50, H - 20, 100, 20)
    strap = Piece("T13", "Sırt askısı", rect(65, 420, rb=30, rt=10), [("shell", 4)], SA, mirror=True,
                  note="Her askı için iki kat")
    strap_foam = Piece("T14", "Askı dolgusu", rect(65, 420, rb=30, rt=10), [("eva8", 2)], 0.0, note="Dikiş payı yok")
    handle = flat_piece("T15", "Tutma sapı", 50, 200, [("shell", 2)], note="İçine 8 mm EVA şerit 30 × 180")
    organiser = flat_piece("T16", "İç organizer (kalem/telefon)", 320, 160, [("lining", 1)],
                           note="Ön astara; 3 bölme")
    for x in (107, 213):
        organiser.mark("bölme dikişi", [(x, 0), (x, 160)], closed=False)
    pieces += [sleeve, sleeve_foam, back_foam, strap, strap_foam, handle, organiser]

    strips = [
        dict(name="Laptop kayışı", material="Kolon 30 mm + cırt", size="30 × 160 mm", qty=1, note="Bölmenin üstünde"),
        dict(name="Laptop bölmesi biyesi", material="Biye 20 mm", size=f"20 × {binding_length(W):.0f} mm", qty=1, note=""),
        dict(name="Cep biyesi", material="Kordonlu biye 3 mm, gövde rengi (ton sür ton)", size="10 × 660 mm", qty=1,
             note="Üst cep fermuarının iki yanı"),
        dict(name="Kapak biyesi", material="Biye 20 mm, gövde rengi", size=f"20 × {binding_length(flap.outline.length({'left', 'bl', 'bottom', 'br', 'right'})):.0f} mm",
             qty=1, note=""),
        dict(name="Yan cep biyesi", material="Biye 20 mm, gövde rengi", size=f"20 × {binding_length(2 * (D + 30)):.0f} mm",
             qty=1, note="İki cep ağzı"),
        dict(name="Yan cep lastiği", material="Lastik 15 mm", size="15 × 100 mm", qty=2, note="0,6 × 170 mm"),
        dict(name="Sırt kolonu (bavul kolu geçişi)", material="Vegan deri bant 38 mm, gövde rengi", size=f"38 × {W + 20} mm", qty=1, note="Arka panelde; yalnız iki ucundan dikilir, bavul kolu arasından geçer"),
        dict(name="Askı üst kolonu", material="Kolon 38 mm, gövde rengi", size="38 × 100 mm", qty=2, note=""),
        dict(name="Tutma sapı dolgusu", material="EVA 8 mm", size="30 × 180 mm", qty=1, note="T15'in içine"),
        dict(name="Askı ayar kolonu", material="Kolon 25 mm, gövde rengi", size="25 × 500 mm", qty=2, note=""),
        dict(name="Alt bağlantı kolonu", material="Vegan deri 25 mm, gövde rengi", size="25 × 80 mm", qty=2, note=""),
        dict(name="Fermuar çekeceği", material="Vegan deri, taba", size="12 × 60 mm", qty=3, note=""),
    ]
    hardware = [
        dict(name="Ana fermuar", spec=f"#8 spiral, {zipper(info['zip_seam']):.0f} mm, 2 sürgü", qty=1,
             note=f"Dikiş boyu {info['zip_seam']:.0f} mm"),
        dict(name="Üst cep fermuarı", spec="#5 spiral, 340 mm", qty=1, note="Açıklık 300 mm"),
        dict(name="Cırt bant", spec="30 × 60 mm", qty=1, note="Yalnızca laptop kayışı (içeride)"),
        dict(name="Ayar tokası", spec="25 mm plastik", qty=2, note=""),
        dict(name="Marka etiketi", spec="Spacehugo etiket 45 × 22 mm", qty=1, note="Alt cep sağ alt"),
        dict(name="Bakım ve içerik etiketi", spec="Saten baskı, Türkçe", qty=1, note=""),
    ]
    pom = [
        ("Yükseklik", H, 5),
        ("Genişlik (önce numuneden ölçün)", W, 5),
        ("Derinlik", D, 5),
        ("Laptop bölmesi (genişlik × yükseklik)", f"{W - 20} × {SLEEVE_H}", 5),
        ("Laptop: 15,6 inç sığmalı (yaklaşık 360 × 250 mm)", "bölme iç eni ~380", "—"),
        ("Ana fermuar dikiş boyu", round(info["zip_seam"]), 10),
        ("Alt cep / kapak", f"{pw} × {ph} / 270 × 85", 3),
        ("Askı (genişlik × dolgulu boy)", "65 × 420", 5),
    ]
    sequence = [
        "Kesim ve tela; çıtlar.",
        "Ön panel: üst fermuarlı cebi reflektör biyeyle açın; alt cebi ve biyeli kapağı dikin; etiket.",
        "Yan cepler: ağız kenarına biye + lastik, termal iç katı birine; alt körük işaretlerine teyel.",
        "Arka panel: sırt kolonu bandı, askı üst kolonları, alt bağlantı kolonları, tutma sapı; sırt dolgusu.",
        "Askılar: iki kat + EVA, ayar kolonu, punteriz.",
        "Fermuar körüğü ve halka; halkayı ön, sonra arka panele dikin.",
        "Astar: laptop bölmesi (iki kat astar + 10 mm dolgu, üst kenar biyeli, kayış) arka astara; organizer ön astara; "
        "astar gövdeyi fermuar kenarından kapatın.",
        "Kontrol: 15,6 inç laptop deneme, ölçüler, punterizler.",
    ]
    assumptions = [
        "Genişlik 400 mm: 15,6 inç laptop sığsın diye seçildi (eski ilan 350 mm diyordu). Gövde eski üründen "
        "5 cm geniş; ağırlık da eski 666 g'dan biraz fazla olur, numunede tartılır.",
        "Ana fermuarın yanlarda tabandan 220 mm'ye inmesi ve köşe yarıçapları tahmin.",
        "Laptop bölmesi dolgusu 10 mm (iki kat 5 mm) önerildi.",
        "Numunede 15,6 inç bir laptopla deneyin: bölmeye rahat girip çıkmalı, fermuar zorlanmadan kapanmalı.",
    ]
    hardware.append(dict(name="Mıknatıslı çıtçıt", spec="18 mm, gizli", qty=1, note="Alt cep kapağı; cırt yerine"))
    assumptions.append("v2: reflektör ve siyah biyeler yerine gövde rengi biye; tutma sapı, çekecek kuyrukları ve taban "
                       "kaplaması vegan deri; kapakta gizli mıknatıs.")
    data = dict(pieces=pieces, seams=s, info=info, strips=strips, hardware=hardware, pom=pom,
                sequence=sequence, assumptions=assumptions)
    return signature.apply(data, "T", W, RB, D, lo, "shell", kind="backpack", base_trim=True, weight_g=1050,
                           zips=3, H=H, back=back)
