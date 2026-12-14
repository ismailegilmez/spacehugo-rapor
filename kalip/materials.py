"""Material library. Specs from research/patterns/techpack-bags.md; 'varsayım' marks a proposal that the
supplier or the first sample must confirm."""

M = {
    "shell": dict(short="Dış kumaş", label="Dış kumaş: geri dönüştürülmüş naylon twill, mat",
                  spec="Geri dönüştürülmüş naylon twill (420D–630D), mat, arkası PU kaplı, PFC içermeyen su itici "
                       "son işlem (tedarikçiden GRS ve PFC-free belgesi istenir); en 150 cm (varsayım: 200–260 g/m²)",
                  width=1500, unit="m"),
    "pu": dict(short="Vegan deri", label="Vegan deri: mikrofiber tabanlı PU, ince damarlı",
               spec="Mikrofiber tabanlı PU vegan deri 1,2–1,4 mm, ince damarlı (pebble), mat; sürtme haslığı ve "
                    "soyulma testi raporu istenir (REACH, DMF içermez); en 137–140 cm",
               width=1370, unit="m"),
    "lining": dict(short="Astar", label="İmza astar: açık yulaf rengi, silinebilir",
                   spec="Açık yulaf rengi (krem) 210D–300D polyester astar, TPU kaplı, silinebilir; ton sür ton küçük "
                        "\"s\" baskı; OEKO-TEX Standard 100 belgesi istenir; en 150 cm",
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
    "memfoam": dict(short="Hafızalı köpük 10 mm", label="Hafızalı köpük 10 mm (alt açma pedi)",
                    spec="Visko-elastik (hafızalı) köpük 10 mm, ~50 kg/m³; pedde yumuşak ve düz durur", width=1000, unit="m"),
    "cotton": dict(short="Pamuk kanvas", label="Toz torbası: doğal pamuk",
                   spec="Ağartılmamış doğal pamuk kanvas ~200 g/m², tek renk baskılı logo; en 150 cm", width=1500, unit="m"),
    "tpu": dict(short="Su geçirmez kumaş", label="Su geçirmez kumaş (TPU kaplı polyester)",
                spec="TPU laminasyonlu polyester, alt açma pedi ve kirli çantası iç yüzü için; en 150 cm",
                width=1500, unit="m"),
    "petmesh": dict(short="Evcil file", label="Evcil file: kare gözlü, tırnağa dayanıklı (Duovera tipi)",
                    spec="PVC kaplı polyester kare gözlü evcil file (pet screen), ~2–3 mm göz, sert ve düz durur, tırnak ve "
                         "dişe dayanıklı; koyu ton (kakao modelde koyu kahve, krem modelde koyu kahve/siyah); en 150 cm "
                         "(varsayım: tedarikçi numunesiyle yırtılma testi)", width=1500, unit="m"),
    "teddy": dict(short="Peluş", label="Yastık kılıfı: vegan kuzu yünü (teddy) peluş",
                  spec="Polyester teddy/sherpa peluş, krem; 30 °C makinede yıkanır; OEKO-TEX Standard 100 belgesi "
                       "istenir; en 150 cm", width=1500, unit="m"),
    "thermo": dict(short="Isı yalıtım vatkası", label="Isı yalıtım vatkası (mevsim kapağı, termal iç duvar)",
                   spec="İnce mikrolif ısı yalıtım vatkası ~100 g/m², 3–5 mm (Thinsulate tipi ya da muadili; tedarikçi ve "
                        "ısı direnci numunede seçilir, varsayım); 30 °C yıkamaya dayanıklı; en 150 cm", width=1500, unit="m"),
    "reflect": dict(short="Yaz yüzü kumaşı", label="Yaz yüzü: açık renk, ısı yansıtan kaplamalı kumaş",
                    spec="Açık bej/gümüşi, güneş ışığını yansıtan kaplamalı polyester (varsayım: tedarikçi yansıtma "
                         "değerini verir), Ø3 mm lazer delikli; en 150 cm", width=1500, unit="m"),
    "nubuck": dict(short="Nubuk görünümlü gövde", label="Gövde: süet/nubuk görünümlü mikrofiber vegan deri",
                   spec="Mikrofiber tabanlı, süet/nubuk dokulu vegan deri 1,0–1,2 mm, mat, açık ton (krem/kum); leke tutmaz "
                        "son işlem istenir (varsayım: tedarikçi test raporu); en 137–140 cm", width=1370, unit="m"),
}
