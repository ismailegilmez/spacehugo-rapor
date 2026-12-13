"""Technical flat drawings (front, side, back) drawn from the same numbers as the patterns.
Units mm, y down. Each view returns SVG; numbered callouts match the callout list of the model."""
import math

INK = "#222"
SOFT = "#8a8a8a"
ACC = "#b45309"


class View:
    def __init__(self, title, w, h, pad=40):
        self.title, self.w, self.h, self.pad = title, w, h, pad
        self.el = []
        self.calls = []

    # basic shapes
    def path(self, d, stroke=INK, width=1.2, fill="none", dash=None):
        da = f' stroke-dasharray="{dash}"' if dash else ""
        self.el.append(f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{width}"{da} '
                       f'stroke-linejoin="round" stroke-linecap="round"/>')

    def rrect(self, x, y, w, h, rt=0, rb=0, **kw):
        self.path(rrect_d(x, y, w, h, rt, rb), **kw)

    def stitch(self, x, y, w, h, rt=0, rb=0, inset=4):
        self.rrect(x + inset, y + inset, w - 2 * inset, h - 2 * inset, max(rt - inset, 0), max(rb - inset, 0),
                   stroke=SOFT, width=0.6, dash="3 2")

    def line(self, pts, **kw):
        self.path("M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts), **kw)

    def zip_line(self, pts, width=4):
        """Zipper drawn as a teeth band along a polyline."""
        self.line(pts, stroke=INK, width=width, dash="1.2 1.2")
        self.line(pts, stroke=INK, width=0.5)

    def text(self, x, y, s, size=9, anchor="middle", fill=INK, weight="normal"):
        s = s.replace("&", "&amp;").replace("<", "&lt;")
        self.el.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" text-anchor="{anchor}" fill="{fill}" '
                       f'font-weight="{weight}">{s}</text>')

    def dim(self, a, b, label, off=0, vertical=False):
        """Dimension line with arrows, offset away from the drawing."""
        (x1, y1), (x2, y2) = a, b
        if vertical:
            x1 = x2 = x1 + off
        else:
            y1 = y2 = y1 + off
        self.line([(x1, y1), (x2, y2)], stroke=ACC, width=0.6)
        for (px, py), (qx, qy) in (((x1, y1), (x2, y2)), ((x2, y2), (x1, y1))):
            ang = math.atan2(qy - py, qx - px)
            for s in (0.4, -0.4):
                self.line([(px, py), (px + 5 * math.cos(ang + s), py + 5 * math.sin(ang + s))], stroke=ACC, width=0.6)
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        if vertical:
            self.el.append(f'<text x="{mx - 4:.1f}" y="{my:.1f}" font-size="9" fill="{ACC}" text-anchor="middle" '
                           f'transform="rotate(-90 {mx - 4:.1f} {my:.1f})">{label}</text>')
        else:
            self.text(mx, my - 3, label, 9, fill=ACC)

    def call(self, n, target, at):
        """Numbered callout: leader from 'at' (label position) to 'target'."""
        self.line([at, target], stroke=ACC, width=0.5)
        self.el.append(f'<circle cx="{target[0]:.1f}" cy="{target[1]:.1f}" r="1.6" fill="{ACC}"/>')
        self.el.append(f'<circle cx="{at[0]:.1f}" cy="{at[1]:.1f}" r="7" fill="#fff" stroke="{ACC}" stroke-width="0.8"/>')
        self.text(at[0], at[1] + 3.2, str(n), 9, fill=ACC, weight="bold")

    def svg(self):
        p = self.pad
        return (f'<figure class="flat"><svg viewBox="{-p} {-p} {self.w + 2 * p} {self.h + 2 * p}" '
                f'xmlns="http://www.w3.org/2000/svg" font-family="Arial, Helvetica, sans-serif">'
                + "".join(self.el) + f'</svg><figcaption>{self.title}</figcaption></figure>')


def rrect_d(x, y, w, h, rt=0, rb=0):
    """Rounded rectangle path, top corners rt, bottom corners rb (y down)."""
    return (f"M{x + rt:.1f},{y:.1f} L{x + w - rt:.1f},{y:.1f} "
            f"A{rt},{rt} 0 0 1 {x + w:.1f},{y + rt:.1f} L{x + w:.1f},{y + h - rb:.1f} "
            f"A{rb},{rb} 0 0 1 {x + w - rb:.1f},{y + h:.1f} L{x + rb:.1f},{y + h:.1f} "
            f"A{rb},{rb} 0 0 1 {x:.1f},{y + h - rb:.1f} L{x:.1f},{y + rt:.1f} "
            f"A{rt},{rt} 0 0 1 {x + rt:.1f},{y:.1f} Z")


def edge_from(x, y, w, h, rt, hz_from_bottom, n=40):
    """Points of the outline from the right side at hz, over the top, to the left side at hz (y down)."""
    pts = [(x + w, y + h - hz_from_bottom), (x + w, y + rt)]
    for i in range(1, n + 1):
        a = math.pi / 2 * i / n
        pts.append((x + w - rt + rt * math.cos(a), y + rt - rt * math.sin(a)))
    pts.append((x + rt, y))
    for i in range(1, n + 1):
        a = math.pi / 2 + math.pi / 2 * i / n
        pts.append((x + rt + rt * math.cos(a), y + rt - rt * math.sin(a)))
    pts.append((x, y + h - hz_from_bottom))
    return pts


def handle(v, x1, x2, ytop, drop, width=1.6, tube=False):
    d = f"M{x1:.1f},{ytop:.1f} C{x1:.1f},{ytop - drop * 1.3:.1f} {x2:.1f},{ytop - drop * 1.3:.1f} {x2:.1f},{ytop:.1f}"
    v.path(d, width=width * (5 if tube else 3), stroke=INK)
    v.path(d, width=width * (5 if tube else 3) - 1.6, stroke="#fff")


def d_ring(v, x, y, side=1):
    v.path(f"M{x:.1f},{y - 8:.1f} L{x:.1f},{y + 8:.1f} A10,8 0 0 {1 if side > 0 else 0} {x:.1f},{y - 8:.1f}",
           width=1.2)


def patch(v, x, y, w=45, h=22):
    v.rrect(x, y, w, h, 2, 2, width=0.8)
    v.text(x + w / 2, y + h / 2 + 3, "spacehugo", 6)


def strap_back(v, x, y, w, L, r=20):
    v.rrect(x, y, w, L, 10, r, width=1.1)
    v.stitch(x, y, w, L, 10, r, inset=4)
