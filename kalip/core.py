"""Pattern geometry: pieces drawn on their sewing line, seam allowance added by offsetting each edge.

Units are millimetres, y grows upwards. Every piece is a convex outline (all Spacehugo pieces are),
so the cutting line is found by moving each edge outwards by its own allowance and intersecting
neighbouring edges. Curves are sampled densely, which keeps the offset smooth.
"""
import math

ARC_STEP = 3.0  # mm between samples on curved edges


# ---------- outlines ----------------------------------------------------------------------------

class Outline:
    """Closed counter-clockwise polygon whose edges carry a tag (e.g. 'top', 'left')."""

    def __init__(self):
        self.pts = []
        self.tags = []          # tag of the edge that starts at pts[i]

    def move(self, p):
        self.pts.append(p)

    def line(self, p, tag):
        self.tags.append(tag)
        self.pts.append(p)

    def arc(self, c, r, a0, a1, tag, rx=None, ry=None):
        """Arc (or elliptical arc) from angle a0 to a1 in degrees, counter-clockwise if a1 > a0."""
        rx = rx or r
        ry = ry or r
        span = math.radians(a1 - a0)
        n = max(2, int(abs(span) * max(rx, ry) / ARC_STEP))
        for i in range(1, n + 1):
            a = math.radians(a0) + span * i / n
            self.line((c[0] + rx * math.cos(a), c[1] + ry * math.sin(a)), tag)

    def close(self):
        # the last point equals the first one; drop it so edges wrap around
        if dist(self.pts[0], self.pts[-1]) < 1e-6:
            self.pts.pop()
        else:
            raise ValueError("outline not closed")
        return self

    def edges(self):
        n = len(self.pts)
        for i in range(n):
            yield self.pts[i], self.pts[(i + 1) % n], self.tags[i]

    def length(self, tags=None):
        return sum(dist(a, b) for a, b, t in self.edges() if tags is None or t in tags)

    def bbox(self):
        xs = [p[0] for p in self.pts]
        ys = [p[1] for p in self.pts]
        return min(xs), min(ys), max(xs), max(ys)

    def area(self):
        s = 0.0
        n = len(self.pts)
        for i in range(n):
            x1, y1 = self.pts[i]
            x2, y2 = self.pts[(i + 1) % n]
            s += x1 * y2 - x2 * y1
        return s / 2

    def position(self, p):
        """Distance along the outline (from pts[0], counter-clockwise) of the point closest to p."""
        best, run, pos = 1e18, 0.0, 0.0
        for a, b, t in self.edges():
            dx, dy = b[0] - a[0], b[1] - a[1]
            L = math.hypot(dx, dy)
            f = max(0.0, min(1.0, ((p[0] - a[0]) * dx + (p[1] - a[1]) * dy) / (L * L))) if L else 0.0
            q = (a[0] + dx * f, a[1] + dy * f)
            d = dist(p, q)
            if d < best:
                best, pos = d, run + L * f
            run += L
        return pos

    def between(self, p, q):
        """Length along the outline going counter-clockwise from p to q."""
        a, b = self.position(p), self.position(q)
        return b - a if b >= a else self.length() - a + b

    def point_at(self, tags, d):
        """Point and outward normal at distance d along the edges carrying the given tags,
        walking in outline order from the first such edge."""
        run = 0.0
        for a, b, t in self._walk(tags):
            L = dist(a, b)
            if run + L >= d - 1e-9:
                f = (d - run) / L if L else 0
                p = (a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f)
                return p, out_normal(a, b)
            run += L
        raise ValueError(f"distance {d:.1f} beyond tagged length {run:.1f}")

    def _walk(self, tags):
        n = len(self.pts)
        idx = [i for i in range(n) if self.tags[i] in tags]
        if not idx:
            raise ValueError(f"no edge tagged {tags}")
        # start after a gap so a run that wraps around index 0 stays in order
        start = idx[0]
        for i in idx:
            if self.tags[(i - 1) % n] not in tags:
                start = i
                break
        for k in range(n):
            i = (start + k) % n
            if self.tags[i] in tags:
                yield self.pts[i], self.pts[(i + 1) % n], self.tags[i]
            elif k > 0 and self.tags[(i - 1) % n] in tags:
                break


def dist(a, b):
    return math.hypot(b[0] - a[0], b[1] - a[1])


def out_normal(a, b):
    dx, dy = b[0] - a[0], b[1] - a[1]
    L = math.hypot(dx, dy) or 1
    return (dy / L, -dx / L)     # right-hand normal = outward for a counter-clockwise outline


def offset(outline, sa):
    """Cutting line: every edge moved outwards by sa(tag) mm; consecutive edges intersected."""
    lines = []
    for a, b, t in outline.edges():
        d = sa(t)
        nx, ny = out_normal(a, b)
        lines.append(((a[0] + nx * d, a[1] + ny * d), (b[0] + nx * d, b[1] + ny * d)))
    pts = []
    n = len(lines)
    for i in range(n):
        p = intersect(lines[i - 1], lines[i])
        pts.append(p if p else lines[i][0])
    return pts


def intersect(l1, l2):
    (x1, y1), (x2, y2) = l1
    (x3, y3), (x4, y4) = l2
    den = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
    if abs(den) < 1e-9:
        return None
    t = ((x1 - x3) * (y3 - y4) - (y1 - y3) * (x3 - x4)) / den
    return (x1 + t * (x2 - x1), y1 + t * (y2 - y1))


# ---------- shape builders ----------------------------------------------------------------------

def rect(w, h, rb=0.0, rt=0.0):
    """Rectangle w x h with bottom corner radius rb and top corner radius rt, origin bottom-left.
    Tags: bottom, br, right, tr, top, tl, left, bl."""
    o = Outline()
    o.move((rb, 0))
    o.line((w - rb, 0), "bottom")
    if rb:
        o.arc((w - rb, rb), rb, -90, 0, "br")
    o.line((w, h - rt), "right")
    if rt:
        o.arc((w - rt, h - rt), rt, 0, 90, "tr")
    o.line((rt, h), "top")
    if rt:
        o.arc((rt, h - rt), rt, 90, 180, "tl")
    o.line((0, rb), "left")
    if rb:
        o.arc((rb, rb), rb, 180, 270, "bl")
    return o.close()


def dome(w, h, rt, rb=0.0):
    """Panel with straight sides and a rounded top whose corners have radius rt (rt = w/2 gives a
    half circle). Same tags as rect()."""
    return rect(w, h, rb=rb, rt=rt)


def lid(w, h):
    """Half-ellipse 'lid' (flat edge at the bottom), tags: bottom, curve."""
    o = Outline()
    o.move((0, 0))
    o.line((w, 0), "bottom")
    o.arc((w / 2, 0), 0, 0, 180, "curve", rx=w / 2, ry=h)
    return o.close()


def strip(length, width):
    """Plain strip: tags bottom (=one long edge), right (end), top (other long edge), left (end)."""
    o = Outline()
    o.move((0, 0))
    o.line((length, 0), "bottom")
    o.line((length, width), "right")
    o.line((0, width), "top")
    o.line((0, 0), "left")
    return o.close()


# ---------- piece -------------------------------------------------------------------------------

class Piece:
    def __init__(self, code, name, outline, cuts, sa, mirror=False, grain="v", fold=None, note=""):
        self.code = code
        self.name = name
        self.outline = outline
        self.cuts = cuts                # [(material key, quantity), ...] cut from this one pattern
        self.sa_rule = sa if callable(sa) else (lambda t, s=sa: s)
        self.mirror = mirror
        self.grain = grain              # "v" vertical, "h" horizontal, None
        self.fold = fold                # tag of an edge cut on the fold
        self.note = note
        self.notches = []               # (point, normal) on the sewing line
        self.drills = []                # points
        self.marks = []                 # (label, polyline, closed)
        self.texts = []                 # (point, text): edge names such as "fermuar kenarı"

    def sa(self, tag):
        return 0.0 if tag == self.fold else self.sa_rule(tag)

    def cut(self):
        return offset(self.outline, self.sa)

    def notch(self, tags, d):
        self.notches.append(self.outline.point_at(tags, d))
        return self

    def notch_mid(self, tags):
        return self.notch(tags, self.outline.length(tags) / 2)

    def drill(self, p):
        self.drills.append(p)
        return self

    def mark(self, label, pts, closed=True):
        self.marks.append((label, pts, closed))
        return self

    def label(self, p, text):
        self.texts.append((p, text))
        return self

    def box_mark(self, label, x, y, w, h):
        return self.mark(label, [(x, y), (x + w, y), (x + w, y + h), (x, y + h)])

    def cut_bbox(self):
        c = self.cut()
        xs = [p[0] for p in c]
        ys = [p[1] for p in c]
        return min(xs), min(ys), max(xs), max(ys)

    def cut_area_m2(self):
        c = self.cut()
        s = 0.0
        for i in range(len(c)):
            x1, y1 = c[i]
            x2, y2 = c[(i + 1) % len(c)]
            s += x1 * y2 - x2 * y1
        return abs(s) / 2 / 1e6


def circle(d):
    """Circle of diameter d centred at (d/2, d/2); tag 'curve'."""
    o = Outline()
    r = d / 2
    o.move((d, r))
    o.arc((r, r), r, 0, 360, "curve")
    return o.close()
