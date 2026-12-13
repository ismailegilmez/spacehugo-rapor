"""Material library. Specs from research/patterns/techpack-bags.md; 'varsayım' marks a proposal that the
supplier or the first sample must confirm."""

M = {
    "shell": dict(short="Dış kumaş", label="Dış kumaş: 600D polyester, PU kaplı",
                  spec="600D polyester oxford, arkası PU kaplı, su itici; en 150 cm (varsayım: 230–320 g/m²)",
                  width=1500, unit="m"),
    "pu": dict(short="Suni deri", label="Suni deri (PU, vegan deri)",
               spec="PU suni deri 1,0–1,2 mm, dokuma veya kadife taban (çanta/sırt çantası için önerilen aralık); en 137–140 cm",
               width=1370, unit="m"),
    "lining": dict(short="Astar", label="Astar: 210D polyester",
                   spec="210D polyester astar, PU kaplı; marka baskılı ya da düz; en 150 cm",
                   width=1500, unit="m"),
    "foil": dict(short="Termal astar", label="Termal astar: alüminyum folyo + EPE köpük",
                 spec="Alüminyum folyo kaplı EPE köpük 5 mm (laminasyonlu); gıda ile temas eden yüzey PEVA ise "
                      "AB 10/2011 ve TGK 2019/44 uygunluk beyanı istenir; en 100–150 cm",
                 width=1000, unit="m"),
    "foam5": dict(short="PE köpük 5 mm", label="PE köpük 5 mm (sırt ve gövde dolgusu)",
                  spec="PE/EPE köpük 5 mm (KS 2660: dolgu en az 5 mm, en az 19 kg/m³)", width=1000, unit="m"),
    "eva8": dict(short="EVA 8 mm", label="EVA köpük 8 mm (askı dolgusu)",
                 spec="EVA köpük 8 mm, ~50 kg/m³ (askı dolgusu için 8–10 mm önerilir)", width=1000, unit="m"),
    "mesh": dict(short="Hava file", label="3D hava filesi (sırt)",
                 spec="3D air-mesh, 3–4 mm, renk gövdeye uygun", width=1500, unit="m"),
    "board": dict(short="Taban levhası", label="Taban sertliği: PE levha",
                  spec="PE/PP levha 1,5–2 mm (varsayım; kalınlık atölye ile seçilecek)", width=1000, unit="m²"),
    "tela": dict(short="Tela", label="Yapışkanlı tela",
                 spec="Orta kalın yapışkanlı tela (dokusuz); ön panel ve kapakta şekil için", width=1000, unit="m"),
    "tpu": dict(short="Su geçirmez kumaş", label="Su geçirmez kumaş (TPU kaplı polyester)",
                spec="TPU laminasyonlu polyester, alt açma pedi ve kirli çantası iç yüzü için; en 150 cm",
                width=1500, unit="m"),
}
