"""Spacehugo unit-cost model. All money TL, KDV excluded unless noted.
BOM quantities are estimates for the assumed dimensions; prices are low/mid/high
from the sources in materials-labor.md and Trendyol material listings (13.12.2026).
Retail listings were converted to wholesale-ish with the factor below."""
# Two buying scenarios (assumptions, to be replaced by supplier quotes):
#  small batch 50-100 pcs: materials ~20% under single-unit Trendyol retail
#  series 300+ pcs: materials bought by the roll/box, ~45% under retail (imported 600D at 1-2.6 USD/m supports this)
SCEN = {"kucuk": 0.80, "seri": 0.55}
RETAIL_TO_WHOLESALE = SCEN["kucuk"]

# unit prices (low, mid, high) TL excl. KDV
PR = {
 "pu_std":     (177, 250, 354),   # TL/m, 140 cm: Trendyol döşemelik 177-320, kumasci 354
 "pu_metal":   (354, 472, 560),   # metallic/aynalı altın 472, hologram 561 (kumasci)
 "pu_suede":   (300, 400, 500),   # not found -> assumption between std and metallic
 "oxford":     (120, 170, 230),   # 600D PU-coated: TL price not found -> assumption
 "lining":     (80, 120, 160),    # taffeta not found; çanta telası 100-185 TL/m used as proxy
 "tela":       (100, 140, 185),   # Dünya Sünger / seyranat 100-185 TL/m
 "thermal":    (150, 250, 400),   # foil-EPE laminate not found; foil fabric listing -> assumption
 "foam":       (80, 120, 180),    # 3-5 mm sünger per m2: not found -> assumption
 "zip_m":      (45, 70, 110),     # metal No.5 per metre incl. slider share; angel 40 cm = 42-75 TL retail
 "webbing_m":  (20, 28, 55),      # ERDAL polyester 4 cm 28 TL/m; pamuklu kolon 42-55 TL/m
 "hw_plastic": (25, 40, 60),      # set of plastic buckles + D rings per bag
 "hw_metal":   (80, 140, 220),    # gold metal clips/carabiners + D rings + buckles per bag
 "usb":        (60, 100, 150),    # bag USB port module: not found -> assumption
 "patch":      (15, 25, 40),      # debossed PU patch at MOQ: not found -> assumption
 "trims":      (20, 30, 45),      # thread, glue, edge paint, woven label, elastic
 "pack":       (45, 70, 110),     # dust bag 35-90, kraft box 16-28, poşet 11
}
# labour per bag (fason cut+sew+finish) TL; Armut backpack quotes 150-525, min-wage maths 3.4 TL/min
LAB = {"kucuk": {"diaper": (350, 500, 700), "laptop": (300, 420, 600), "lunch": (120, 180, 260)},
       "seri":  {"diaper": (220, 320, 450), "laptop": (200, 280, 400), "lunch": (70, 110, 160)}}

MODELS = {
 # name: (outer fabric key, outer m, lining m, tela m, thermal m, foam m2, zip m, webbing m, hardware key, usb, labour key, desi)
 "Luna Lux":  ("pu_metal", 0.70, 0.70, 0.40, 0.12, 0.25, 1.9, 3.0, "hw_metal",   1, "diaper", 8),
 "Luna":      ("oxford",   0.70, 0.70, 0.30, 0.20, 0.25, 1.9, 3.0, "hw_plastic", 1, "diaper", 8),
 "Nova":      ("oxford",   0.75, 0.75, 0.30, 0.15, 0.25, 2.1, 3.2, "hw_metal",   0, "diaper", 8),
 "Vega":      ("pu_std",   0.60, 0.60, 0.40, 0.00, 0.20, 1.6, 2.5, "hw_metal",   0, "diaper", 6),
 "Orbit":     ("oxford",   0.30, 0.00, 0.15, 0.30, 0.00, 0.9, 1.6, "hw_plastic", 0, "lunch",  4),
 "Orbit Lux": ("pu_suede", 0.30, 0.00, 0.20, 0.30, 0.00, 0.9, 1.6, "hw_metal",   0, "lunch",  4),
 "Atlas":     ("oxford",   0.80, 0.80, 0.35, 0.00, 0.35, 2.0, 3.0, "hw_plastic", 1, "laptop", 8),
}
SHIP = {4: 107.20, 6: 125.60, 8: 142.32}   # Trendyol Express, KDV haric, 5.10.2026 table

def cost(m, i, sc="kucuk"):
    o, om, lm, tm, th, fo, zm, wm, hw, usb, lab, _ = MODELS[m]
    mat = (PR[o][i]*om + PR["lining"][i]*lm + PR["tela"][i]*tm + PR["thermal"][i]*th + PR["foam"][i]*fo
           + PR["zip_m"][i]*zm + PR["webbing_m"][i]*wm + PR[hw][i] + PR["usb"][i]*usb + PR["patch"][i] + PR["trims"][i])
    mat *= SCEN[sc]
    waste = 0.08 * mat                      # cutting waste/defects (assumption)
    L = LAB[sc][lab][i]; pk = PR["pack"][i]*SCEN[sc]
    return dict(material=mat, waste=waste, labour=L, pack=pk, total=mat + waste + L + pk)

def unit(m, price, comm=0.178, ret=0.08, ads=0.10, i=1, sc="kucuk"):
    """price = Trendyol sale price incl. KDV. comm = net commission share of the KDV-incl price."""
    net = price / 1.20
    c = cost(m, i, sc)["total"]
    ship = SHIP[MODELS[m][-1]]
    fees = dict(commission=comm*price, service=10.99, shipping=ship,
                returns=ret*(2*ship), ads=ads*net, stopaj=0.01*net)
    profit = net - c - sum(fees.values())
    return net, c, fees, profit

if __name__ == "__main__":
    for sc in SCEN:
        print(f"### {sc}")
        print("| Model | Malzeme | Fire | İşçilik | Ambalaj | Toplam düşük / orta / yüksek |")
        for m in MODELS:
            lo, mid, hi = (cost(m, i, sc) for i in range(3))
            print(f"| {m} | {mid['material']:.0f} | {mid['waste']:.0f} | {mid['labour']:.0f} | {mid['pack']:.0f} | {lo['total']:.0f} / {mid['total']:.0f} / {hi['total']:.0f} |")
    PRICES = {"Luna Lux": 2990, "Luna": 2190, "Nova": 2490, "Vega": 2690, "Orbit": 790, "Orbit Lux": 1290, "Atlas": 1990}
    for sc in SCEN:
        print(f"### unit {sc}")
        print("| Model | Fiyat | Net | Maliyet | Komisyon | Kargo | İade | Reklam | Stopaj+hizmet | Kâr | Kâr % net |")
        for m, p in PRICES.items():
            net, c, f, pr = unit(m, p, sc=sc)
            print(f"| {m} | {p} | {net:.0f} | {c:.0f} | {f['commission']:.0f} | {f['shipping']:.0f} | {f['returns']:.0f} | {f['ads']:.0f} | {f['stopaj']+f['service']:.0f} | {pr:.0f} | {pr/net*100:.0f}% |")
    print("### breakeven price (KDV dahil, profit=0, mid cost, 17.8% comm, 10% ads, 8% returns)")
    for sc in SCEN:
        row=[]
        for m in MODELS:
            p=100
            while unit(m,p,sc=sc)[3] < 0: p+=10
            row.append(f"{m} {p}")
        print(sc, " | ".join(row))
