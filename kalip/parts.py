"""Reusable pattern parts. All sizes in mm on the seam line (finished), SA added by the renderer.

Drafting rules come from research/patterns/drafting-method.md ("Rules for code"):
gusset length from the panel perimeter, zip gusset halves = (D - chain)/2, foam = seam line,
base board = finished bottom - 12 mm, zipper = zipped seam + 40 mm, self-lined pocket = 2 x height.
"""
import math

from core import Piece, rect, strip

SA = 10.0          # one allowance for every sewn edge (textile and PU)
CHAIN = 5.0        # #5 zipper chain width taken out of a split zip gusset
ZIP_EXTRA = 40.0   # zipper length = zipped seam + 40 mm


class Seams:
    """Pairs of seams that are sewn together; each pair must match within 0.5 mm."""

    def __init__(self):
        self.rows = []

    def add(self, label, a, b, ease=0.0):
        self.rows.append((label, a, b, ease))

    def check(self):
        bad = [(l, a, b) for l, a, b, e in self.rows if abs(a - b - e) > 0.5]
        return bad


# ---------- the ring around a panel -----------------------------------------------------------------

def ring(W, H, rt, rb, hz):
    """Lengths along the panel seam line, split at height hz on both sides.
    upper: from the right side at hz, over the top, to the left side at hz.
    lower: from the left side at hz, under the bottom, to the right side at hz.
    Returns (upper length, lower length, upper events, lower events, panel notch points)."""
    q_t, q_b = math.pi * rt / 2, math.pi * rb / 2
    a = H - rt - hz
    up = [a, a + q_t, a + q_t + (W - 2 * rt) / 2, a + q_t + (W - 2 * rt), a + 2 * q_t + (W - 2 * rt)]
    Lu = up[-1] + a
    b = hz - rb
    lo = [b, b + q_b, b + q_b + (W - 2 * rb) / 2, b + q_b + (W - 2 * rb), b + 2 * q_b + (W - 2 * rb)]
    Ll = lo[-1] + b
    pts = [((W, hz), (1, 0)), ((0, hz), (-1, 0)), ((W / 2, H), (0, 1)), ((W / 2, 0), (0, -1))]
    if rt:
        pts += [((W, H - rt), (1, 0)), ((W - rt, H), (0, 1)), ((rt, H), (0, 1)), ((0, H - rt), (-1, 0))]
    if rb:
        pts += [((0, rb), (-1, 0)), ((rb, 0), (0, -1)), ((W - rb, 0), (0, -1)), ((W, rb), (1, 0))]
    return Lu, Ll, [e for e in up if e > 0.01 and e < Lu - 0.01], [e for e in lo if e > 0.01 and e < Ll - 0.01], pts


def panel(code, name, W, H, rt, rb, hz, cuts, note="", mirror=False):
    p = Piece(code, name, rect(W, H, rb=rb, rt=rt), cuts, SA, note=note, mirror=mirror)
    for pt, n in ring(W, H, rt, rb, hz)[4]:
        p.notches.append((pt, n))
    return p


def gusset_strip(code, name, L, w, events, cuts, notch_edges=("bottom", "top"), note="", grain="h"):
    """Strip laid along x; events are distances from x = 0 where notches go on the given long edges."""
    p = Piece(code, name, strip(L, w), cuts, SA, grain=grain, note=note)
    for e in events:
        if "bottom" in notch_edges:
            p.notches.append(((e, 0), (0, -1)))
        if "top" in notch_edges:
            p.notches.append(((e, w), (0, 1)))
    return p


def boxed_body(prefix, W, H, D, rt, rb, hz, zip_mode, cuts_panel_front, cuts_panel_back, cuts_gusset,
               seams, front_name="Ön panel", back_name="Arka panel", chain=CHAIN):
    """Front and back panel joined by a gusset loop: an upper (zip) part over the top down to hz and a
    lower part under the bottom.
      zip_mode "split": zipper in the middle of the upper gusset (two halves).
      zip_mode "edge":  zipper in the seam between the front panel and the upper gusset (lid opening).
      zip_mode None:    no zipper in the gusset (upper part is a plain strip).
    Returns (pieces, info dict)."""
    Lu, Ll, up_ev, lo_ev, _ = ring(W, H, rt, rb, hz)
    pieces = []
    pieces.append(panel(f"{prefix}1", front_name, W, H, rt, rb, hz, cuts_panel_front))
    pieces.append(panel(f"{prefix}2", back_name, W, H, rt, rb, hz, cuts_panel_back))
    info = dict(upper=Lu, lower=Ll, perimeter=Lu + Ll)
    if zip_mode == "split":
        hw = (D - chain) / 2      # chain = zipper chain width (#5 spiral 5, #5 metal 6.5, #8 spiral 9 mm)
        pieces.append(gusset_strip(f"{prefix}3", "Fermuar körüğü (yarım)", Lu, hw, up_ev, cuts_gusset,
                                   notch_edges=("bottom",),
                                   note="Üst kenar fermuara dikilir; iki yarım arasında #5 fermuar"))
        info["zip_seam"] = Lu
    elif zip_mode == "edge":
        pieces.append(gusset_strip(f"{prefix}3", "Üst körük (fermuarlı)", Lu, D, up_ev, cuts_gusset,
                                   note="Ön kenara fermuar dikilir, ön panel fermuarın öbür tarafına"))
        info["zip_seam"] = Lu
    else:
        pieces.append(gusset_strip(f"{prefix}3", "Üst körük", Lu, D, up_ev, cuts_gusset))
    pieces.append(gusset_strip(f"{prefix}4", "Alt körük (yanlar + taban)", Ll, D, lo_ev, cuts_gusset))
    seams.add(f"{front_name} çevresi = üst + alt körük", pieces[0].outline.length(), Lu + Ll)
    seams.add(f"{back_name} çevresi = üst + alt körük", pieces[1].outline.length(), Lu + Ll)
    po = pieces[0].outline
    seams.add("Üst körük = ön panelin üst bölgesi (çıttan çıta)", pieces[2].outline.length({"bottom"}),
              po.between((W, hz), (0, hz)))
    seams.add("Alt körük = ön panelin alt bölgesi (çıttan çıta)", pieces[3].outline.length({"bottom"}),
              po.between((0, hz), (W, hz)))
    up, lo = pieces[2], pieces[3]
    a = H - rt - hz
    up.label((Lu / 2, up.outline.bbox()[3] - 8), "↑ fermuar kenarı" if zip_mode == "split" else "↑ ön panel / fermuar kenarı")
    up.label((Lu / 2, 8), "arka panel kenarı ↓" if zip_mode == "edge" else "panel kenarı ↓")
    for x, t in ((a / 2 + 0.0, "sağ yan"), (Lu - a / 2, "sol yan")):
        if a > 40:
            up.label((x, D / 4 if zip_mode == "split" else D / 2), t)
    b = hz - rb
    for x, t in ((b / 2, "sol yan"), (Ll / 2, "taban"), (Ll - b / 2, "sağ yan")):
        if t == "taban" or b > 40:
            lo.label((x, D / 2 - 12), t)
    return pieces, info


# ---------- pockets and small parts -------------------------------------------------------------------

def self_lined_pocket(code, name, w, h, cuts, note="", pleat=0.0, zip_bag=False):
    """Pocket cut double height, no separate lining. pleat = extra width per side.
    Open pocket: the fold is the finished mouth, the two raw ends go into the seam below.
    Zip pocket bag (zip_bag): the two ends are sewn to the two zipper tapes, so the fold is the bag bottom."""
    W = w + 2 * pleat
    p = Piece(code, name, rect(W, 2 * h), cuts, SA, note=note)
    fold = "katlama çizgisi (torba dibi); iki uç fermuar şeritlerine" if zip_bag else "katlama çizgisi (cep ağzı)"
    p.mark(fold, [(0, h), (W, h)], closed=False)
    if pleat:
        for x in (pleat, W - pleat):
            p.mark("pli", [(x, 0), (x, 2 * h)], closed=False)
    p.notch(("left",), h).notch(("right",), h)
    return p


def bound_flap(code, name, w, h, r, cuts, note=""):
    """Flap whose sides and bottom are finished with binding; only the top edge is sewn in (SA 10)."""
    p = Piece(code, name, rect(w, h, rb=r), cuts, lambda t: SA if t == "top" else 0.0, note=note)
    p.notch_mid(("top",))
    return p


def flat_piece(code, name, w, h, cuts, r=0.0, sa=SA, note="", grain="v"):
    return Piece(code, name, rect(w, h, rb=r, rt=r), cuts, sa, note=note, grain=grain)


def foam(code, name, outline_piece, cuts, shrink=0.0, note="Dikiş payı yok: dikiş çizgisi boyutunda"):
    """Foam / padding = seam-line outline of a sewn piece (drafting rule 12)."""
    x0, y0, x1, y1 = outline_piece.outline.bbox()
    o = outline_piece.outline
    p = Piece(code, name, o, cuts, 0.0, note=note)
    return p


def binding_length(*lengths):
    """Binding tape length: bound edges + 30 mm for turning the ends."""
    return sum(lengths) + 30


def zipper(seam):
    return round(seam + ZIP_EXTRA, -1)


def box_pocket(prefix, name, w, h, rt, rb, depth, hz, x, y, host, cuts_face, cuts_gusset, seams, zip_edge=True):
    """Zip-around box pocket sewn onto the face of a host panel: a face panel w x h, a gusset 'depth'
    wide whose front edge carries the zipper over the top and down to hz, and whose back edge is
    topstitched onto the host along the same outline (placement mark at x, y on the host)."""
    from core import rect as _rect
    face = Piece(f"{prefix}1", f"{name}: ön yüz", _rect(w, h, rb=rb, rt=rt), cuts_face, SA)
    for pt, n in ring(w, h, rt, rb, hz)[4]:
        face.notches.append((pt, n))
    Lu, Ll, up_ev, lo_ev, _ = ring(w, h, rt, rb, hz)
    g1 = gusset_strip(f"{prefix}2", f"{name}: fermuarlı körük", Lu, depth, up_ev, cuts_gusset,
                      note="Ön kenara fermuar, arka kenar panele çevirme dikişle")
    g2 = gusset_strip(f"{prefix}3", f"{name}: alt körük", Ll, depth, lo_ev, cuts_gusset)
    g1.label((Lu / 2, depth - 7), "↑ fermuar kenarı")
    g1.label((Lu / 2, 7), "panel kenarı ↓")
    host.mark(f"{name} yerleşimi", [(x + px, y + py) for px, py in face.outline.pts])
    seams.add(f"{name}: ön yüz çevresi = körükler", face.outline.length(), Lu + Ll)
    seams.add(f"{name}: fermuarlı körük = ön yüzün üst bölgesi", g1.outline.length({"bottom"}),
              face.outline.between((w, hz), (0, hz)))
    return [face, g1, g2], Lu
