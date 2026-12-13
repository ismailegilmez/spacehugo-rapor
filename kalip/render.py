"""Draws pattern pieces 1:1 into SVG, a full-size PDF (plotter), a tiled A4 PDF and DXF.

All drawing goes through one list of primitives in millimetres (y down, page coordinates), so the four
outputs always show the same thing.
"""
import math
from pathlib import Path

import fitz
import ezdxf

FONT = "/System/Library/Fonts/Supplemental/Arial.ttf"
FONT_B = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"
MM = 72 / 25.4
SHEET_W = 880          # usable plotter width in mm (91.4 cm roll, margins left over)
GAP = 18


# ---------- primitives ----------------------------------------------------------------------------

class Canvas:
    def __init__(self):
        self.items = []     # (kind, layer, data)

    def poly(self, pts, layer, closed=True, dash=False, width=0.35):
        self.items.append(("poly", layer, dict(pts=pts, closed=closed, dash=dash, width=width)))

    def text(self, p, s, size, layer="TEXT", bold=False, rot=0, anchor="start"):
        self.items.append(("text", layer, dict(p=p, s=s, size=size, bold=bold, rot=rot, anchor=anchor)))

    def circle(self, c, r, layer):
        self.items.append(("circle", layer, dict(c=c, r=r)))


# layer -> (colour for SVG/PDF, AAMA layer name used in DXF)
LAYERS = {
    "CUT": ((0, 0, 0), "1"),          # boundary (cutting line)
    "SEW": ((0.45, 0.45, 0.45), "14"),  # sewing line
    "NOTCH": ((0, 0, 0), "4"),          # notches (çıt)
    "GRAIN": ((0.1, 0.3, 0.7), "7"),    # grain line
    "DRILL": ((0.7, 0.1, 0.1), "13"),   # drill holes
    "MARK": ((0.75, 0.35, 0.05), "8"),  # internal lines / placements
    "TEXT": ((0, 0, 0), "15"),          # annotation
    "FRAME": ((0.6, 0.6, 0.6), "FRAME"),
}


# ---------- one piece -----------------------------------------------------------------------------

def draw_piece(cv, pc, ox, oy, rot, model, materials):
    """Place piece pc with its cut-bbox top-left at (ox, oy); rot = 0 or 90 degrees."""
    x0, y0, x1, y1 = pc.cut_bbox()

    def T(p):
        x, y = p[0] - x0, p[1] - y0           # to bbox origin, y up
        if rot:
            x, y = y, (x1 - x0) - x           # rotate 90 degrees counter-clockwise
            h = x1 - x0
        else:
            h = y1 - y0
        return (ox + x, oy + (h - y))         # flip to page (y down)

    cut = pc.cut()
    cv.poly([T(p) for p in cut], "CUT", width=0.5)
    sew = pc.outline.pts
    if any(pc.sa(t) > 0 for t in set(pc.outline.tags)):
        cv.poly([T(p) for p in sew], "SEW", dash=True, width=0.25)

    for p, n in pc.notches:
        tag = _tag_at(pc, p)
        s = pc.sa(tag)
        a = (p[0] + n[0] * s, p[1] + n[1] * s)
        b = (p[0] + n[0] * (s - 5), p[1] + n[1] * (s - 5)) if s >= 5 else (p[0] - n[0] * 5, p[1] - n[1] * 5)
        cv.poly([T(a), T(b)], "NOTCH", closed=False, width=0.6)

    for d in pc.drills:
        cv.circle(T(d), 1.5, "DRILL")
        cv.poly([T((d[0] - 3, d[1])), T((d[0] + 3, d[1]))], "DRILL", closed=False, width=0.25)
        cv.poly([T((d[0], d[1] - 3)), T((d[0], d[1] + 3))], "DRILL", closed=False, width=0.25)

    for label, pts, closed in pc.marks:
        cv.poly([T(p) for p in pts], "MARK", closed=closed, dash=True, width=0.3)
        if label:
            if closed:
                mx = sum(p[0] for p in pts) / len(pts)
                my = sum(p[1] for p in pts) / len(pts)
                cv.text(T((mx, my)), label, 3.2, layer="MARK", anchor="middle", rot=rot)
            else:
                cv.text(T((pts[0][0] + 4, pts[0][1] + 3)), label, 3.2, layer="MARK", rot=rot)

    for p, s in pc.texts:
        cv.text(T(p), s, 3.4, layer="MARK", anchor="middle", rot=rot)

    # fold marking
    if pc.fold:
        e = [(a, b) for a, b, t in pc.outline.edges() if t == pc.fold]
        a, b = e[0][0], e[-1][1]
        m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
        cv.text(T(m), "◄ KUMAŞ KATI (FOLD) ►", 4, layer="MARK", anchor="middle", rot=rot)

    # grain line through the centre
    sx0, sy0, sx1, sy1 = pc.outline.bbox()
    cx, cy = (sx0 + sx1) / 2, (sy0 + sy1) / 2
    if pc.grain:
        if pc.grain == "v":
            L = min(0.6 * (sy1 - sy0), 300) / 2
            g = [(cx + 25, cy - L), (cx + 25, cy + L)] if (sx1 - sx0) > 140 else [(cx, cy - L), (cx, cy + L)]
        else:
            L = min(0.6 * (sx1 - sx0), 300) / 2
            g = [(cx - L, cy - 22), (cx + L, cy - 22)]
        a, b = T(g[0]), T(g[1])
        cv.poly([a, b], "GRAIN", closed=False, width=0.35)
        for tip, base in ((a, b), (b, a)):
            ang = math.atan2(base[1] - tip[1], base[0] - tip[0])
            for s in (0.35, -0.35):
                cv.poly([tip, (tip[0] + 6 * math.cos(ang + s), tip[1] + 6 * math.sin(ang + s))], "GRAIN",
                        closed=False, width=0.35)

    # label block
    small = (sx1 - sx0) < 110 or (sy1 - sy0) < 45
    size = 3.0 if small else 4.2
    lines = [(f"{model['name']} · {pc.code}", True),
             (pc.name, True),
             ] + [(f"{materials[m]['short']} × {q}", False) for m, q in pc.cuts] + [
             ("Çift kesilir: yarısı ters (sağ/sol)" if pc.mirror else "", False)]
    lines = [l for l in lines if l[0]]
    sas = sorted({pc.sa(t) for t in set(pc.outline.tags)})
    lines.append((("Dikiş payı dahil: " + "/".join(f"{s:g}" for s in sas) + " mm") if max(sas) else
                  "Dikiş payı yok", False))
    if pc.note:
        lines.append((pc.note, False))
    if small:
        lines = lines[:2] + [(", ".join(f"{materials[m]['short']}×{q}" for m, q in pc.cuts), False)]
    tx, ty = T((cx - 10 if pc.grain == "v" and (sx1 - sx0) > 140 else cx, cy))
    n = len(lines)
    for i, (s, b) in enumerate(lines):
        off = (i - (n - 1) / 2) * size * 1.35
        if rot:
            cv.text((tx + off, ty), s, size, bold=b, rot=90, anchor="middle")
        else:
            cv.text((tx, ty + off), s, size, bold=b, anchor="middle")


def _tag_at(pc, p):
    best, tag = 1e9, None
    for a, b, t in pc.outline.edges():
        d = _seg_dist(p, a, b)
        if d < best:
            best, tag = d, t
    return tag


def _seg_dist(p, a, b):
    dx, dy = b[0] - a[0], b[1] - a[1]
    L2 = dx * dx + dy * dy or 1
    t = max(0, min(1, ((p[0] - a[0]) * dx + (p[1] - a[1]) * dy) / L2))
    return math.hypot(p[0] - a[0] - t * dx, p[1] - a[1] - t * dy)


# ---------- layout ---------------------------------------------------------------------------------

def layout(pieces):
    """Shelf packing across a plotter roll SHEET_W wide; pieces wider than the roll are turned 90°."""
    placed = []
    items = []
    for pc in pieces:
        x0, y0, x1, y1 = pc.cut_bbox()
        w, h = x1 - x0, y1 - y0
        rot = 90 if w > SHEET_W else 0
        if rot:
            w, h = h, w
        items.append((pc, w, h, rot))
    items.sort(key=lambda it: -it[2])
    x = y = GAP
    shelf = 0
    for pc, w, h, rot in items:
        if x + w > SHEET_W + GAP:
            x = GAP
            y += shelf + GAP
            shelf = 0
        placed.append((pc, x, y, rot))
        x += w + GAP
        shelf = max(shelf, h)
    return placed, SHEET_W + 2 * GAP, y + shelf + GAP


def build_canvas(pieces, model, materials):
    placed, W, H = layout(pieces)
    cv = Canvas()
    for pc, x, y, rot in placed:
        draw_piece(cv, pc, x, y, rot, model, materials)
    # 10 cm control square, title
    H += 150
    cv.poly([(GAP, H - 120), (GAP + 100, H - 120), (GAP + 100, H - 20), (GAP, H - 20)], "FRAME", width=0.4)
    cv.text((GAP + 50, H - 70), "10 × 10 cm", 5, anchor="middle")
    cv.text((GAP + 50, H - 62), "kontrol karesi", 3.5, anchor="middle")
    cv.text((GAP + 130, H - 100), f"Spacehugo · {model['name']} · kalıp v{model['version']} · ölçek 1:1", 7, bold=True)
    cv.text((GAP + 130, H - 88), "Düz çizgi: kesim çizgisi. Kesik çizgi: dikiş çizgisi. Kısa çentikler: çıt. "
                                 "Mavi ok: düz boy ipliği. Turuncu kesik: yerleşim işareti.", 4.2)
    cv.text((GAP + 130, H - 80), "Basmadan önce yazdırma ayarında 'gerçek boyut / %100' seçin; kontrol karesini "
                                 "cetvelle ölçün.", 4.2)
    return cv, W, H


# ---------- SVG ------------------------------------------------------------------------------------

def to_svg(cv, W, H, path):
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W:.0f}mm" height="{H:.0f}mm" '
           f'viewBox="0 0 {W:.1f} {H:.1f}" font-family="Arial, Helvetica, sans-serif">',
           '<rect width="100%" height="100%" fill="#fff"/>']
    for kind, layer, d in cv.items:
        col = "rgb(%d,%d,%d)" % tuple(int(c * 255) for c in LAYERS[layer][0])
        if kind == "poly":
            pts = " ".join(f"{x:.2f},{y:.2f}" for x, y in d["pts"])
            tagname = "polygon" if d["closed"] else "polyline"
            dash = ' stroke-dasharray="3 2"' if d["dash"] else ""
            out.append(f'<{tagname} points="{pts}" fill="none" stroke="{col}" stroke-width="{d["width"]}"{dash}/>')
        elif kind == "circle":
            x, y = d["c"]
            out.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{d["r"]}" fill="none" stroke="{col}" stroke-width="0.3"/>')
        else:
            x, y = d["p"]
            tr = f' transform="rotate({-d["rot"]} {x:.2f} {y:.2f})"' if d["rot"] else ""
            w = ' font-weight="bold"' if d["bold"] else ""
            s = d["s"].replace("&", "&amp;").replace("<", "&lt;")
            out.append(f'<text x="{x:.2f}" y="{y + d["size"] * 0.35:.2f}" font-size="{d["size"]}" fill="{col}" '
                       f'text-anchor="{d["anchor"]}"{w}{tr}>{s}</text>')
    out.append("</svg>")
    Path(path).write_text("\n".join(out))


# ---------- PDF ------------------------------------------------------------------------------------

def _draw_pdf(page, cv):
    page.insert_font(fontname="ar", fontfile=FONT)
    page.insert_font(fontname="arb", fontfile=FONT_B)
    sh = page.new_shape()
    for kind, layer, d in cv.items:
        col = LAYERS[layer][0]
        if kind == "poly":
            pts = [fitz.Point(x * MM, y * MM) for x, y in d["pts"]]
            if d["closed"]:
                pts.append(pts[0])
            sh.draw_polyline(pts)
            sh.finish(color=col, width=d["width"] * MM, dashes="[3 2] 0" if d["dash"] else None, closePath=False)
        elif kind == "circle":
            sh.draw_circle(fitz.Point(d["c"][0] * MM, d["c"][1] * MM), d["r"] * MM)
            sh.finish(color=col, width=0.3 * MM)
    sh.commit()
    for kind, layer, d in cv.items:
        if kind != "text":
            continue
        col = LAYERS[layer][0]
        fs = d["size"] * MM
        font = fitz.Font(fontfile=FONT_B if d["bold"] else FONT)
        tw = font.text_length(d["s"], fontsize=fs)
        x, y = d["p"][0] * MM, d["p"][1] * MM
        shift = tw / 2 if d["anchor"] == "middle" else 0
        if d["rot"] == 90:
            pt = fitz.Point(x + fs * 0.35, y + shift)
            page.insert_text(pt, d["s"], fontsize=fs, fontname="arb" if d["bold"] else "ar", color=col, rotate=90)
        else:
            page.insert_text(fitz.Point(x - shift, y + fs * 0.35), d["s"], fontsize=fs,
                             fontname="arb" if d["bold"] else "ar", color=col)


def to_pdf_full(cv, W, H, path):
    doc = fitz.open()
    page = doc.new_page(width=W * MM, height=H * MM)
    _draw_pdf(page, cv)
    doc.subset_fonts()
    doc.save(path, deflate=True, garbage=3)
    return doc


def to_pdf_a4(full_path, W, H, path, model):
    """A4 portrait tiles; 10 mm margin, tiles meet edge to edge on the dashed frame."""
    src = fitz.open(full_path)
    tw, th = 190, 277
    cols, rows = math.ceil(W / tw), math.ceil(H / th)
    doc = fitz.open()
    # cover page with the tile map
    cover = doc.new_page(width=210 * MM, height=297 * MM)
    cover.insert_font(fontname="ar", fontfile=FONT)
    cover.insert_font(fontname="arb", fontfile=FONT_B)
    cover.insert_text(fitz.Point(15 * MM, 22 * MM), f"Spacehugo · {model['name']} · A4 kalıp çıktısı", fontsize=16,
                      fontname="arb")
    info = [f"{cols} sütun × {rows} satır parça; yalnızca dolu sayfalar basılır.",
            "1. Yazdırırken 'Gerçek boyut' / '%100' seçin; 'sayfaya sığdır' KAPALI olsun.",
            "2. Her sayfadaki 5 cm kontrol çizgisini ve son sayfadaki 10 × 10 cm kareyi cetvelle ölçün.",
            "3. Sayfaları gri çerçeve çizgisinden kesin ya da üst üste koyun; kenardaki harf-rakam komşu sayfayı gösterir.",
            "4. Bantla birleştirip parçaları kesim (düz) çizgisinden kesin. Atölye için tercih: tam boy plotter PDF."]
    for i, s in enumerate(info):
        cover.insert_text(fitz.Point(15 * MM, (34 + i * 7) * MM), s, fontsize=10, fontname="ar")
    scale = min(180 / W, 200 / H)
    mx, my = 15, 75
    cover.show_pdf_page(fitz.Rect(mx * MM, my * MM, (mx + W * scale) * MM, (my + H * scale) * MM), src, 0)
    printed = []
    for r in range(rows):
        for c in range(cols):
            clip = fitz.Rect(c * tw * MM, r * th * MM, min(W, (c + 1) * tw) * MM, min(H, (r + 1) * th) * MM)
            if not _has_ink(src[0], clip):
                continue
            printed.append((r, c))
            x0, y0 = (mx + c * tw * scale) * MM, (my + r * th * scale) * MM
            cover.draw_rect(fitz.Rect(x0, y0, x0 + tw * scale * MM, y0 + th * scale * MM), color=(0.2, 0.4, 0.8),
                            width=0.4)
            cover.insert_text(fitz.Point(x0 + 1.5, y0 + 7), _tile_id(r, c), fontsize=6, fontname="ar",
                              color=(0.2, 0.4, 0.8))
    for r, c in printed:
        page = doc.new_page(width=210 * MM, height=297 * MM)
        clip = fitz.Rect(c * tw * MM, r * th * MM, (c + 1) * tw * MM, (r + 1) * th * MM)
        target = fitz.Rect(10 * MM, 10 * MM, 200 * MM, 287 * MM)
        page.show_pdf_page(target, src, 0, clip=clip)
        page.draw_rect(target, color=(0.6, 0.6, 0.6), width=0.4, dashes="[2 2] 0")
        page.insert_font(fontname="ar", fontfile=FONT)
        page.insert_text(fitz.Point(12 * MM, 7 * MM), f"{model['name']} · sayfa {_tile_id(r, c)}", fontsize=8, fontname="ar")
        for (dr, dc, x, y) in ((-1, 0, 100, 7), (1, 0, 100, 293), (0, -1, 2, 150), (0, 1, 202, 150)):
            if 0 <= r + dr < rows and 0 <= c + dc < cols:
                page.insert_text(fitz.Point(x * MM, y * MM), _tile_id(r + dr, c + dc), fontsize=8, fontname="ar",
                                 color=(0.2, 0.4, 0.8))
        # 5 cm control line
        page.draw_line(fitz.Point(150 * MM, 5 * MM), fitz.Point(200 * MM, 5 * MM), color=(0, 0, 0), width=0.6)
        page.insert_text(fitz.Point(160 * MM, 8.5 * MM), "5 cm kontrol", fontsize=6, fontname="ar")
    doc.subset_fonts()
    doc.save(path, deflate=True, garbage=3)
    return len(printed)


def _tile_id(r, c):
    return f"{chr(65 + r)}{c + 1}"


def _has_ink(page, clip):
    pix = page.get_pixmap(clip=clip, dpi=10)
    return any(b < 250 for b in pix.samples)


# ---------- DXF (AAMA-style layers) ---------------------------------------------------------------

def to_dxf(pieces, model, materials, path):
    """One block per piece in piece coordinates, AAMA layer numbers, millimetres; blocks laid out like the PDF."""
    doc = ezdxf.new("R2000", setup=True)
    doc.units = ezdxf.units.MM
    msp = doc.modelspace()
    for kind, (col, name) in LAYERS.items():
        if name not in doc.layers:
            doc.layers.add(name)
    placed, W, H = layout(pieces)
    for pc, x, y, rot in placed:
        blk = doc.blocks.new(name=f"{model['id']}-{pc.code}".upper())
        blk.add_lwpolyline(pc.cut(), close=True, dxfattribs={"layer": "1"})
        blk.add_lwpolyline(pc.outline.pts, close=True, dxfattribs={"layer": "14"})
        for p, n in pc.notches:
            s = pc.sa(_tag_at(pc, p))
            a = (p[0] + n[0] * s, p[1] + n[1] * s)
            b = (p[0] + n[0] * max(s - 5, -5), p[1] + n[1] * max(s - 5, -5))
            blk.add_line(a, b, dxfattribs={"layer": "4"})
        for d in pc.drills:
            blk.add_point(d, dxfattribs={"layer": "13"})
        for label, pts, closed in pc.marks:
            blk.add_lwpolyline(pts, close=closed, dxfattribs={"layer": "8"})
        sx0, sy0, sx1, sy1 = pc.outline.bbox()
        cx, cy = (sx0 + sx1) / 2, (sy0 + sy1) / 2
        if pc.grain == "v":
            blk.add_line((cx, sy0 + 20), (cx, sy1 - 20), dxfattribs={"layer": "7"})
        elif pc.grain == "h":
            blk.add_line((sx0 + 20, cy), (sx1 - 20, cy), dxfattribs={"layer": "7"})
        th = max(1.5, min(4.0, (sx1 - sx0) / 45))
        for i, s in enumerate([f"PIECE NAME: {pc.code} {pc.name}", "MATERIAL: " + ", ".join(f"{materials[m]['short']} x{q}" for m, q in pc.cuts), f"STYLE NAME: {model['name']}"]):
            blk.add_text(s, height=th, dxfattribs={"layer": "15", "insert": (sx0 + 3, sy0 + 10 + i * th * 1.5)})
        x0, y0, x1, y1 = pc.cut_bbox()
        if rot:
            ins = (x + y1, -(y + (x1 - x0)) - x0)
        else:
            ins = (x - x0, -(y + (y1 - y0)) - y0)
        msp.add_blockref(blk.name, ins, dxfattribs={"rotation": rot})
    doc.saveas(path)


def piece_thumb(pc, model, materials, path):
    """One piece alone, for the cut list in the tech pack (scales to its container)."""
    x0, y0, x1, y1 = pc.cut_bbox()
    cv = Canvas()
    draw_piece(cv, pc, 2, 2, 0, model, materials)
    W, H = x1 - x0 + 4, y1 - y0 + 4
    to_svg(cv, W, H, path)
    s = Path(path).read_text().replace(f'width="{W:.0f}mm" height="{H:.0f}mm" ', "", 1)
    Path(path).write_text(s)
