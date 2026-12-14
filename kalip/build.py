"""Builds every model's patterns: plotter PDF, tiled A4 PDF, DXF, SVG, plus data for the tech pack.

    python3 build.py            # all models
    python3 build.py orbit      # one model
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE / "models")]

import render                     # noqa: E402
from materials import M           # noqa: E402
import orbit, luna, nova, vega, atlas, pets   # noqa: E402

VERSION = "2.4"
MODELS = [
    dict(id="luna-lux", name="Luna Lux", old="Bosphore Elegante", type="Bebek bakım sırt çantası", size="400 × 300 × 170",
         colours="kum, kakao, siyah, gül kurusu", build=lambda: luna.build(lux=True)),
    dict(id="luna", name="Luna", old="Bosphore", type="Bebek bakım sırt çantası", size="400 × 300 × 170",
         colours="siyah, gece mavisi, adaçayı, kum", build=lambda: luna.build(lux=False)),
    dict(id="nova", name="Nova", old="Belem", type="Bebek bakım sırt çantası (tam açılır)", size="420 × 300 × 160",
         colours="adaçayı, gece mavisi, siyah, kum", build=nova.build),
    dict(id="vega", name="Vega", old="Mazarine", type="Bebek bakım sırt çantası + set", size="420 × 300 × 170",
         colours="konyak, krem, siyah, kakao", build=vega.build),
    dict(id="orbit", name="Orbit", old="Chef in the Bag", type="Termal yemek çantası", size="210 × 290 × 140",
         colours="gül kurusu, adaçayı, kum, gece mavisi", build=lambda: orbit.build(lux=False)),
    dict(id="orbit-lux", name="Orbit Lux", old="Chef in the Bag Elegante", type="Termal yemek çantası",
         size="210 × 290 × 140", colours="krem, konyak, kakao, siyah", build=lambda: orbit.build(lux=True)),
    dict(id="atlas", name="Atlas", old="Po'Bag", type="Laptop sırt çantası", size="420 × 400 × 140",
         colours="gece mavisi, siyah, kum, adaçayı", build=atlas.build),
    dict(id="sirius", name="Sirius", old="— (yeni, Spacehugo Pets)", type="Köpek taşıma çantası (kabin)", size="225 × 390 × 270",
         colours="kum + kakao, krem + siyah, krem + konyak", build=pets.sirius),
    dict(id="lyra", name="Lyra", old="— (yeni, Spacehugo Pets)", type="Köpek taşıma çantası (şehir)", size="280 × 420 × 250",
         colours="krem + siyah, kum + kakao, krem + konyak", build=pets.lyra),
]

MARKER_EFF = 0.80      # marker efficiency (unsourced planning value, see techpack-bags.md section 5)
WASTE = 0.05


def consumption(pieces):
    """Area per material (m²) incl. seam allowance x cut quantity, then running metres at fabric width."""
    area = {}
    for pc in pieces:
        a = pc.cut_area_m2()
        for m, q in pc.cuts:
            area[m] = area.get(m, 0) + a * q
    rows = []
    for m, a in area.items():
        mat = M[m]
        if mat["unit"] == "m²":
            rows.append(dict(material=m, area=a, amount=a * (1 + WASTE), unit="m²"))
        else:
            rows.append(dict(material=m, area=a, amount=a / MARKER_EFF / (mat["width"] / 1000) * (1 + WASTE), unit="m"))
    return rows


def build_one(meta):
    out = HERE / meta["id"]
    out.mkdir(exist_ok=True)
    data = meta["build"]()
    bad = data["seams"].check()
    if bad:
        raise SystemExit(f"{meta['id']}: seam lengths do not match: {bad}")
    model = dict(name=meta["name"], id=meta["id"], version=VERSION)
    cv, W, H = render.build_canvas(data["pieces"], model, M)
    render.to_svg(cv, W, H, out / "kalip.svg")
    render.to_pdf_full(cv, W, H, out / "kalip-plotter.pdf")
    pages = render.to_pdf_a4(out / "kalip-plotter.pdf", W, H, out / "kalip-a4.pdf", model)
    render.to_dxf(data["pieces"], model, M, out / "kalip.dxf")
    for pc in data["pieces"]:
        render.piece_thumb(pc, model, M, out / f"parca-{pc.code}.svg")
    data["sheet"] = (W, H)
    data["a4_pages"] = pages
    data["consumption"] = consumption(data["pieces"])
    return data


if __name__ == "__main__":
    want = sys.argv[1:]
    for meta in MODELS:
        if want and meta["id"] not in want:
            continue
        d = build_one(meta)
        print(f"{meta['id']:10s} parça {len(d['pieces']):2d}  sayfa A4 {d['a4_pages']:3d}  "
              f"plotter {d['sheet'][0]:.0f}×{d['sheet'][1]:.0f} mm  dikiş kontrolü {len(d['seams'].rows)} çift OK")
