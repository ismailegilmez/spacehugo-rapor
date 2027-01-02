"""Builds konum.html: Spacehugo pets-only positioning + the corrected carrier design.
Images: originals in ~/Downloads/spacehugo-tum-gorseller-jpg, corrected PNGs in ~/dev/spacehugo/photos/carrier-v3."""
import sys as _sys
_sys.exit("Arşiv: bu betiğin sayfası old/ altında donduruldu. Yeni rapor: python3 marka_build.py")
from pathlib import Path
from PIL import Image
import glob, os
HERE = Path(__file__).parent
SRC = Path.home() / "Downloads/spacehugo-tum-gorseller-jpg"
FIX = Path.home() / "dev/spacehugo/photos/carrier-v3"
V4 = Path.home() / "dev/spacehugo/photos/carrier-v4"   # text-only logo, belt loops, plate, new shots
OUT = HERE / "img/carrier-v3"

def jpg(src, name, w=900):
    dst = OUT / f"{name}.jpg"
    im = Image.open(src).convert("RGB")
    im.resize((w, round(im.height * w / im.width)), Image.LANCZOS).save(dst, quality=80, optimize=True, progressive=True)
    return f"img/carrier-v3/{name}.jpg"

def fixed(stem):
    p = V4 / f"{stem}.png"
    if p.exists():
        return p
    p = FIX / f"{stem}.png"
    return p if p.exists() else None

pairs = []
for stem in ["01_zumrut_yesili_on_sol_capraz_hero", "02_zumrut_yesili_on_sag_yuksek_capraz", "09_zumrut_yesili_ustten_kapali"]:
    o = next(SRC.glob(f"*/{stem}.jpg"))
    f = fixed(stem)
    if f:
        pairs.append((jpg(o, stem + "-once", 700), jpg(f, stem, 700), stem))
gallery = []
stems = sorted({f.stem for f in FIX.glob("*.png")} | {f.stem for f in V4.glob("[0-9]*.png")})
# dropped 1 Ocak 2027: bed, gifts, card and the colours other than zümrüt and siyah
stems = [s for s in stems if not any(k in s for k in ("yatak", "gift", "orijinallik", "pasaport")) and s[:2] not in ("21", "22", "23", "24", "25", "27", "28")]
for f in (fixed(st) for st in stems):
    gallery.append((jpg(f, f.stem + "-g", 600), f.stem.split("_", 1)[1].replace("_", " ")))

pair_html = "".join(f'<div class="pair"><figure><img src="{a}" alt="Önceki görsel" loading="lazy"><figcaption>Önce: fermuar üst kenardan yana dönüyor</figcaption></figure>'
                    f'<figure><img src="{b}" alt="Düzeltilmiş görsel" loading="lazy"><figcaption>Sonra: her yüz kendi çerçevesinde</figcaption></figure></div>' for a, b, s in pairs)
gal_html = "".join(f'<figure><img src="{a}" alt="{t}" loading="lazy"><figcaption>{t}</figcaption></figure>' for a, t in gallery)

page = open(HERE / "konum_template.html").read().replace("{{PAIRS}}", pair_html).replace("{{GALLERY}}", gal_html).replace("{{N}}", str(len(gallery)))
(HERE / "konum.html").write_text(page)
print("pairs", len(pairs), "gallery", len(gallery))
