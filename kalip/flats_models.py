"""Per-model technical drawings. Every number comes from the model module, so drawings and patterns agree."""
from flats import View, edge_from, handle, d_ring, patch, strap_back, SOFT, INK, ACC
import orbit, luna, nova, vega, atlas, pets


def _side(v, x, y, D, H, hz, zip_mode, rt_note=""):
    v.rrect(x, y, D, H, 8, 8)
    v.stitch(x, y, D, H, 8, 8)
    if zip_mode == "split":
        v.zip_line([(x + D / 2, y + H - hz), (x + D / 2, y)])
    elif zip_mode == "edge":
        v.zip_line([(x + 3, y + H - hz), (x + 3, y + 2)])
    v.line([(x, y + H - hz), (x + D, y + H - hz)], stroke=SOFT, width=0.6)


def orbit_flats(lux=False):
    W, H, D, RT, RB, HZ = orbit.W, orbit.H, orbit.D, orbit.RT, orbit.RB, orbit.HZ
    pw, ph, pb = orbit.POCKET
    fw, fh, fr = orbit.FLAP
    f = View("Önden", W + 80, H + 140)
    x, y = 40, 130
    handle(f, x + W / 2 - 55, x + W / 2 + 55, y + 6, 100, tube=lux)
    f.rrect(x, y, W, H, RT, RB)
    f.stitch(x, y, W, H, RT, RB)
    f.rrect(x + (W - pw) / 2, y + H - pb - ph, pw, ph, 0, 6)
    f.rrect(x + (W - fw) / 2, y + H - pb - ph - 12, fw, fh, 0, fr, width=1.6)
    patch(f, x + (W + pw) / 2 - 60, y + H - pb - 34)
    for sx, sgn in ((x - 4, -1), (x + W + 4, 1)):
        d_ring(f, sx, y + H - orbit.HZ + 25, sgn)
        f.line([(sx + 10 * sgn, y + H - HZ), (sx + 40 * sgn, y + H + 30)], width=4, stroke=INK)
    f.dim((x, y + H + 12), (x + W, y + H + 12), f"{W}", 10)
    f.dim((x + W + 46, y), (x + W + 46, y + H), f"{H}", 0, vertical=True)
    f.call(1, (x + W / 2, y + H - pb - ph - 12 + fh - 2), (x + W / 2 - 70, y + H - 40))
    f.call(2, (x + (W - pw) / 2 + 5, y + H - pb - 20), (x - 25, y + H - 10))
    f.call(3, (x + W / 2 - 55, y - 60), (x + W / 2 - 110, y - 80))
    f.call(4, (x - 4, y + H - HZ), (x - 25, y + H - HZ - 40))
    f.call(5, (x + (W + pw) / 2 - 38, y + H - pb - 23), (x + W - 20, y + H - 5))
    s = View("Yandan", D + 80, H + 140)
    sx, sy = 40, 130
    _side(s, sx, sy, D, H, HZ, "split")
    d_ring(s, sx + D / 2, sy + H - HZ + 25, 1)
    s.dim((sx, sy + H + 12), (sx + D, sy + H + 12), f"{D}", 10)
    s.dim((sx + D + 30, sy + H - HZ), (sx + D + 30, sy + H), f"{HZ}", 0, vertical=True)
    s.call(6, (sx + D / 2, sy + 40), (sx + D + 25, sy + 20))
    calls = [(1, "Cep kapağı, yan ve alt kenarı gövde rengi biyeli, altında gizli mıknatıs"), (2, "Ön cep (kendinden astarlı)"),
             (3, "Saplar" + (" (vegan deri, içi kordon)" if lux else " (kolon, tutma yerinde vegan deri sargı)")),
             (4, "D halka, alt körüğün yüzünde birleşim dikişinin 15 mm altında; omuz askısı kancalı"),
             (5, "Marka etiketi"), (6, "#5 YKK metal fermuar, açık altın, iki sürgü, üstten yanlara iner")]
    return [f.svg(), s.svg()], calls


def luna_flats(lux=False):
    W, H, DM, DP, RT, RB, HZ = luna.W, luna.H, luna.DM, luna.DP, luna.RT, luna.RB, luna.HZ
    PW, PH, PRT, PRB, PX, PY = luna.PW, luna.PH, luna.PRT, luna.PRB, luna.PX, luna.PY
    f = View("Önden", W + 120, H + 120)
    x, y = 60, 110
    handle(f, x + W / 2 - 25, x + W / 2 + 25, y + 2, 60, tube=True)
    for sx in (x - 28, x + W - 2):
        f.rrect(sx, y + H - 160, 30, 160, 4, 10, width=1)
    f.rrect(x, y, W, H, RT, RB)
    f.line(edge_from(x, y, W, H, RT, HZ), width=2.2, stroke=ACC if lux else SOFT)
    f.zip_line(edge_from(x + 5, y + 5, W - 10, H - 5, RT - 5, HZ))
    fx, fy = x + PX, y + H - PY - PH
    f.rrect(fx, fy, PW, PH, PRT, PRB, width=1.6)
    f.zip_line(edge_from(fx + 5, fy + 5, PW - 10, PH - 5, PRT - 3, luna.PHZ))
    f.zip_line([(fx + (PW - 180) / 2, fy + PH - 110), (fx + (PW + 180) / 2, fy + PH - 110)], width=3)
    patch(f, fx + PW - 70, fy + PH - 40)
    f.dim((x, y + H + 12), (x + W, y + H + 12), f"{W}", 6)
    f.dim((x + W + 60, y), (x + W + 60, y + H), f"{H}", 0, vertical=True)
    f.call(1, (x + W / 2, y + 6), (x + W / 2 + 90, y - 30))
    f.call(2, (fx + PW / 2, fy + 4), (x - 40, fy - 10))
    f.call(3, (fx + PW / 2, fy + PH - 110), (x - 40, fy + PH - 100))
    f.call(4, (x - 14, y + H - 120), (x - 45, y + H - 60))
    f.call(5, (x + W, y + H - HZ - 40), (x + W + 40, y + H - HZ - 80))
    f.call(6, (fx + PW - 50, fy + PH - 30), (fx + PW - 20, y + H + 40))
    s = View("Yandan", DM + DP + 90, H + 120)
    sx, sy = 40, 110
    s.rrect(sx, sy, DM, H, 10, 10)
    s.zip_line([(sx + 3, sy + H - HZ), (sx + 3, sy + 2)])
    s.rrect(sx - DP, sy + H - PY - PH, DP, PH, 10, 10)
    s.rrect(sx + 10, sy + H - 160, DM - 20, 160, 4, 4, width=0.9)
    s.dim((sx - DP, sy + H + 12), (sx + DM, sy + H + 12), f"{DM + DP} ({DP} + {DM})", 6)
    s.call(7, (sx + DM - 10, sy + 150), (sx + DM + 28, sy + 120))
    b = View("Arkadan", W + 80, H + 120)
    bx, by = 40, 100
    b.rrect(bx, by, W, H, RT, RB)
    b.rrect(bx, by + H - 270, W, 70, 0, 0, fill="#eee", width=0.8)
    b.rrect(bx, by + H - 170, W, 80, 0, 0, width=0.8)
    for cx in (W / 2 - 60, W / 2 + 60):
        strap_back(b, bx + cx - 35, by + 30, 70, 400 * 0.75)
    b.call(8, (bx + 20, by + H - 235), (bx - 25, by + H - 250))
    b.call(9, (bx + 20, by + H - 130), (bx - 25, by + H - 120))
    b.call(10, (bx + W / 2 - 60, by + 150), (bx + W / 2, by + 20))
    calls = [(1, "Ana fermuar, ön panel ile üst körük arasında, kordonlu biyeli; ön kapak gibi öne açılır"),
             (2, "Ön bölme: 70 mm derin, fermuarı üstten yanlara iner; içinde 2 termal biberon cebi + telefon"),
             (3, "Ön yüzde 180 mm fermuarlı cep"), (4, "Yan cepler (lastikli ağız)"),
             (5, "Gizli kablo çıkışı (Ø10, sağ körük); içte powerbank cebi; dışta USB yuvası yok"), (6, "Marka etiketi"),
             (7, "Ana körük 100 mm + ön bölme 70 mm = 170 mm"), (8, "3D hava filesi bandı"),
             (9, "Bavul kolu geçişi"), (10, "Dolgulu askılar, üstte klips toka (sökülebilir), altta ayar tokası")]
    return [f.svg(), s.svg(), b.svg()], calls


def nova_flats():
    W, H, D, RT, RB, HZ = nova.W, nova.H, nova.D, nova.RT, nova.RB, nova.HZ
    f = View("Önden", W + 120, H + 130)
    x, y = 60, 120
    for cx in (W / 2 - 50, W / 2 + 50):
        f.line([(x + cx, y + 8), (x + cx, y - 70)], width=6)
    f.line([(x + W / 2 - 50, y - 70), (x + W / 2 + 50, y - 70)], width=6)
    f.rrect(x + W / 2 - 30, y - 82, 60, 24, 6, 6, fill="#c79a6b", width=0.8)
    for sx in (x - 26, x + W - 2):
        f.rrect(sx, y + H - 200, 28, 200, 4, 8, width=1)
    f.rrect(x, y, W, H, RT, RB)
    f.zip_line(edge_from(x + 2, y + 2, W - 4, H - 2, RT - 2, HZ))
    px, py = x + nova.PX, y + H - nova.PY - nova.PH
    f.rrect(px, py, nova.PW, nova.PH, nova.PR, nova.PR, width=1.6)
    f.zip_line(edge_from(px + 4, py + 4, nova.PW - 8, nova.PH - 4, nova.PR - 3, nova.PHZ))
    patch(f, px + 15, py + nova.PH - 37)
    for sx, sgn in ((x - 4, -1), (x + W + 4, 1)):
        d_ring(f, sx, y + H - 330, sgn)
    f.dim((x, y + H + 12), (x + W, y + H + 12), f"{W}", 6)
    f.dim((x + W + 60, y), (x + W + 60, y + H), f"{H}", 0, vertical=True)
    f.call(1, (x + W - 2, y + 140), (x + W + 40, y + 120))
    f.call(2, (px + nova.PW / 2, py + 4), (x - 40, py + 30))
    f.call(3, (x + W / 2, y - 70), (x + W / 2 + 80, y - 95))
    f.call(4, (x - 12, y + H - 120), (x - 45, y + H - 60))
    f.call(5, (x + W + 4, y + H - 330), (x + W + 40, y + H - 300))
    s = View("Yandan", D + 90, H + 130)
    sx, sy = 40, 120
    _side(s, sx, sy, D, H, HZ, "edge")
    s.rrect(sx + 40, sy + H - 220, D - 40, 160, 4, 4, width=0.9)
    s.dim((sx, sy + H + 12), (sx + D, sy + H + 12), f"{D}", 6)
    s.call(6, (sx + 3, sy + 100), (sx - 25, sy + 80))
    calls = [(1, "Ana fermuar #8, ön panel ile körük arasında, tabandan 60 mm'ye kadar iner: tam açılır"),
             (2, "Ön cep 230 × 300 × 30 mm, fermuarı üstten yanlara"), (3, "Dolgulu konyak vegan deri saplar ve çıtçıtlı deri tutamak"),
             (4, "Yan biberon cepleri"), (5, "D halkalar (omuz askısı için), tabandan 330 mm"),
             (6, "Fermuar körüğün ön kenarında")]
    return [f.svg(), s.svg()], calls


def vega_flats():
    W, H, D, RT, RB, HZ = vega.W, vega.H, vega.D, vega.RT, vega.RB, vega.HZ
    f = View("Önden", W + 120, H + 100)
    x, y = 60, 90
    handle(f, x + W / 2 - 25, x + W / 2 + 25, y + 2, 50, tube=True)
    for sx in (x - 26, x + W - 2):
        f.rrect(sx, y + H - 190, 28, 180, 4, 8, width=1)
    f.rrect(x, y, W, H, RT, RB)
    f.stitch(x, y, W, H, RT, RB)
    py = y + H - vega.POCKET_H
    f.line([(x, py), (x + W, py)], width=1.2)
    f.zip_line([(x + 30, py - 15), (x + W - 30, py - 15)], width=3)
    f.line([(x + 34, py - 15), (x + 34, py + 45)], width=3, stroke="#8b5a2b")
    f.rrect(x + W / 2 - 25, y + 120, 50, 15, 2, 2, width=0.6)
    f.text(x + W / 2, y + 131, "SPACEHUGO", 7)
    f.dim((x, y + H + 12), (x + W, y + H + 12), f"{W}", 6)
    f.dim((x + W + 60, y), (x + W + 60, y + H), f"{H}", 0, vertical=True)
    f.call(1, (x + W / 2, py - 15), (x + W / 2 + 60, py - 50))
    f.call(2, (x + 34, py + 30), (x - 40, py + 60))
    f.call(3, (x - 12, y + H - 100), (x - 45, y + H - 40))
    f.call(4, (x + W / 2, y + 127), (x + W / 2 + 70, y + 100))
    s = View("Yandan", D + 80, H + 100)
    sx, sy = 40, 90
    _side(s, sx, sy, D, H, HZ, "split")
    s.dim((sx, sy + H + 12), (sx + D, sy + H + 12), f"{D}", 6)
    s.call(5, (sx + D / 2, sy + 60), (sx + D + 25, sy + 40))
    t = View("Set", 760, 420, pad=20)
    t.rrect(0, 0, 340, 730 * 0.5, 20, 20)
    t.text(170, 190, "Alt açma pedi 730 × 340 (ölçek 1:2)", 10)
    t.rrect(400, 40, 160, 130, 0, 15)
    t.zip_line([(410, 48), (550, 48)], width=3)
    t.text(480, 190, "Mini el çantası 160 × 130", 10)
    t.rrect(400, 230, 270, 190 * 0.9, 0, 20)
    t.zip_line([(410, 238), (660, 238)], width=3)
    t.text(535, 410, "Kirli çantası 270 × 190", 10)
    calls = [(1, "Ön cep fermuarı, YKK metal diş, açık altın"), (2, "İnce vegan deri çekecek kuyruğu, gravürlü açık altın uç (püskül yok)"), (3, "Yan cepler"),
             (4, "Kabartma logo"), (5, "Ana fermuar körüğün ortasında, yanlarda tabandan 230 mm'ye iner")]
    return [f.svg(), s.svg(), t.svg()], calls


def atlas_flats():
    W, H, D, RT, RB, HZ = atlas.W, atlas.H, atlas.D, atlas.RT, atlas.RB, atlas.HZ
    f = View("Önden", W + 120, H + 100)
    x, y = 60, 90
    handle(f, x + W / 2 - 50, x + W / 2 + 50, y + 2, 25, tube=True)
    for sx in (x - 26, x + W - 2):
        f.rrect(sx, y + H - 175, 28, 170, 4, 8, width=1)
    f.rrect(x, y, W, H, RT, RB)
    f.stitch(x, y, W, H, RT, RB)
    zy = y + H - 325
    f.line([(x + 25, zy - 4), (x + 325, zy - 4)], stroke="#bbb", width=2.5)
    f.line([(x + 25, zy + 8), (x + 325, zy + 8)], stroke="#bbb", width=2.5)
    f.zip_line([(x + 25, zy + 2), (x + 325, zy + 2)], width=3)
    f.rrect(x + (W - 260) / 2, y + H - 30 - 150, 260, 150, 0, 6)
    f.rrect(x + (W - 270) / 2, y + H - 30 - 150 - 15, 270, 85, 0, 20, width=2.2)
    patch(f, x + (W + 260) / 2 - 60, y + H - 30 - 34)
    f.dim((x, y + H + 12), (x + W, y + H + 12), f"{W}", 6)
    f.dim((x + W + 60, y), (x + W + 60, y + H), f"{H}", 0, vertical=True)
    f.call(1, (x + W / 2, zy + 2), (x + W / 2 + 80, zy - 40))
    f.call(2, (x + W / 2, y + H - 115), (x - 40, y + H - 140))
    f.call(3, (x - 12, y + H - 80), (x - 45, y + H - 30))
    s = View("Yandan", D + 80, H + 100)
    sx, sy = 40, 90
    _side(s, sx, sy, D, H, HZ, "split")
    s.dim((sx, sy + H + 12), (sx + D, sy + H + 12), f"{D}", 6)
    s.call(4, (sx + D / 2, sy + 60), (sx + D + 25, sy + 40))
    b = View("Arkadan", W + 80, H + 100)
    bx, by = 40, 80
    b.rrect(bx, by, W, H, RT, RB)
    b.rrect(bx, by + H - 238, W, 38, 0, 0, fill="#333", width=0.5)
    b.rrect(bx + W / 2 - 50, by - 2, 100, 20, 8, 8, width=1.2)
    for cx in (W / 2 - 60, W / 2 + 60):
        strap_back(b, bx + cx - 32, by + 50, 65, 420 * 0.75)
    b.call(5, (bx + 15, by + H - 219), (bx - 25, by + H - 240))
    b.call(6, (bx + W / 2, by + 8), (bx + W / 2 + 80, by - 15))
    calls = [(1, "Üst cep: 300 mm #5 YKK metal fermuar, iki yanında ton sür ton biye"),
             (2, "Alt cep ve gövde rengi biyeli kapak (gizli mıknatıslı)"), (3, "Yan biberon cepleri, ağzı biyeli; biri termal"),
             (4, "Ana fermuar #8, körüğün ortasında; içeride 15,6 inç dolgulu laptop bölmesi + cırtlı kayış"),
             (5, "Sırt vegan deri bandı ve valiz geçişi"), (6, "Dolgulu tutma sapı; altında dolgulu askılar")]
    return [f.svg(), s.svg(), b.svg()], calls



def sirius_flats():
    W, H, D, RT, RB, HZ = 390, 225, 270, 40, 20, 110
    ww, wh, wy = 240, 115, 55
    f = View("Önden (yan uzun yüz)", W + 120, H + 150)
    x, y = 60, 130
    handle(f, x + W / 2 - 115, x + W / 2 + 115, y + 4, 90)
    f.rrect(x, y, W, H, RT, RB)
    f.stitch(x, y, W, H, RT, RB)
    f.rrect(x + (W - ww) / 2, y + H - wy - wh, ww, wh, 8, 8, fill="#e9e9e9", width=1.4)
    for i in range(1, 12):
        f.line([(x + (W - ww) / 2 + i * ww / 12, y + H - wy - wh), (x + (W - ww) / 2 + i * ww / 12, y + H - wy)], stroke=SOFT, width=0.4)
    f.rrect(x + (W - ww) / 2 - 5, y + H - wy - wh - 22, ww + 10, 16, 8, 8, width=1)
    f.rrect(x, y + H - 22, W, 22, 0, RB, fill="#ddd", width=0.8)
    patch(f, x + W - 90, y + H - 42)
    f.dim((x, y + H + 12), (x + W, y + H + 12), f"{W}", 6)
    f.dim((x + W + 40, y), (x + W + 40, y + H), f"{H}", 0, vertical=True)
    f.call(1, (x + W / 2, y + H - wy - wh / 2), (x - 35, y + H - wy - wh / 2))
    f.call(2, (x + W / 2 + 60, y + H - wy - wh - 14), (x + W / 2 + 130, y - 20))
    f.call(3, (x + W / 2 - 115, y - 40), (x + 20, y - 70))
    f.call(4, (x + W - 70, y + H - 32), (x + W + 30, y + H + 30))
    f.call(5, (x + 40, y + H - 10), (x - 30, y + H + 30))
    s = View("Yandan (uç)", D + 90, H + 150)
    sx, sy = 45, 130
    s.rrect(sx, sy, D, H, RT, RB)
    s.rrect(sx + 6, sy + 4, D - 12, H - HZ - 4, RT - 6, 0, fill="#e9e9e9", width=0.8)
    s.zip_line([(sx + D / 2, sy + H - HZ), (sx + D / 2, sy)])
    s.dim((sx, sy + H + 12), (sx + D, sy + H + 12), f"{D}", 6)
    s.dim((sx + D + 28, sy + H - HZ), (sx + D + 28, sy + H), f"{HZ}", 0, vertical=True)
    s.call(6, (sx + D / 2, sy + 30), (sx + D + 20, sy - 10))
    s.call(7, (sx + 30, sy + 40), (sx - 25, sy + 20))
    b = View("Arkadan", W + 100, H + 120)
    bx, by = 50, 100
    b.rrect(bx, by, W, H, RT, RB)
    b.rrect(bx, by + H - 60 - 105, W, 105, 0, 0, width=0.9)
    b.zip_line([(bx + 4, by + H - 150), (bx + 4, by + H - 70)], width=3)
    b.zip_line([(bx + W - 4, by + H - 150), (bx + W - 4, by + H - 70)], width=3)
    b.call(8, (bx + W / 2, by + H - 110), (bx + W / 2, by - 15))
    calls = [(1, "Evcil file pencere, kenarı vegan deri biyeli"), (2, "Gizlilik perdesi: yukarı sarılır, deri kayış + mıknatıs"),
             (3, "Vegan deri saplar (6 mm EVA), üstte çıtçıtlı birleşim kuşağı"), (4, "Marka yaması"),
             (5, "Taban deri kaplaması, altında 4 metal ayak"),
             (6, "#8 YKK metal fermuar, iki sürgü; üstten iki uca 110 mm'ye iner, çekecekler deri tırnağa kilitlenir"),
             (7, "File üst ve uçlar: üç yönden havalandırma (THY şartı)"),
             (8, "Bavul kolu geçişi; iki ucu fermuarla kapanınca evrak cebi")]
    return [f.svg(), s.svg(), b.svg()], calls


def lyra_flats():
    W, H, D, RT, RB, HZ = 380, 270, 190, 90, 25, 150
    f = View("Önden", W + 100, H + 160)
    x, y = 50, 140
    handle(f, x + W / 2 - 60, x + W / 2 + 60, y + 4, 105, tube=True)
    f.rrect(x, y, W, H, RT, RB)
    f.stitch(x, y, W, H, RT, RB)
    f.rrect(x + (W - 240) / 2, y + H - 160, 240, 130, 0, 10, width=1.5)
    f.text(x + W / 2, y + H - 175, "spacehugo", 9)
    f.dim((x, y + H + 12), (x + W, y + H + 12), f"{W}", 6)
    f.dim((x + W + 30, y), (x + W + 30, y + H), f"{H}", 0, vertical=True)
    f.call(1, (x + W / 2 - 60, y - 60), (x + 20, y - 90))
    f.call(2, (x + W / 2, y + H - 100), (x - 30, y + H - 100))
    f.call(3, (x + W / 2, y + H - 178), (x + W / 2 + 120, y + 40))
    s = View("Yandan", D + 90, H + 160)
    sx, sy = 45, 140
    s.rrect(sx, sy, D, H, 20, RB)
    s.rrect(sx + 6, sy + 4, D - 12, H - HZ - 4, 16, 0, fill="#e9e9e9", width=0.8)
    s.zip_line([(sx + D / 2, sy + H - HZ), (sx + D / 2, sy)])
    d_ring(s, sx + D / 2, sy + H - HZ + 20, 1)
    s.dim((sx, sy + H + 12), (sx + D, sy + H + 12), f"{D}", 6)
    s.call(4, (sx + D / 2, sy + 30), (sx + D + 20, sy - 10))
    s.call(5, (sx + D / 2, sy + H - HZ + 20), (sx + D + 20, sy + H - HZ + 40))
    b = View("Arkadan", W + 100, H + 120)
    bx, by = 50, 100
    b.rrect(bx, by, W, H, RT, RB)
    b.rrect(bx + (W - 220) / 2, by + H - 60 - 110, 220, 110, 8, 8, fill="#e9e9e9", width=1.4)
    b.call(6, (bx + W / 2, by + H - 115), (bx - 30, by + 40))
    calls = [(1, "Yuvarlak vegan deri saplar (içi Ø10 kordon)"), (2, "Ön dış cep, gizli mıknatıslı"),
             (3, "Logo (L1/L2/L3 seçeneği)"),
             (4, "File üst bant, #8 YKK metal fermuar; açılınca köpek başını çıkarır, emniyet kordonu atlamayı önler"),
             (5, "D halka, çıkarılabilir deri omuz askısı"), (6, "Arka file pencere, deri biyeli")]
    return [f.svg(), s.svg(), b.svg()], calls

FLATS = {
    "orbit": lambda: orbit_flats(False), "orbit-lux": lambda: orbit_flats(True),
    "luna": lambda: luna_flats(False), "luna-lux": lambda: luna_flats(True),
    "nova": nova_flats, "vega": vega_flats, "atlas": atlas_flats,
    "sirius": sirius_flats, "lyra": lyra_flats,
}
