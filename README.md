# Spacehugo · Tüm raporlar

Spacehugo için hazırlanan bütün çalışmaların tek sayfalık raporu: marka, ürünler, Ocak 2022 satış analizi, pazar ve rakipler, maliyet ve birim ekonomi, üreticiler, teknik dosya, plan.

- Yayın: GitHub Pages, `index.html`.
- Güncelleme: bölüm dosyalarını (`top.html`, `brand.html`, `sales2022.html`, `plan.html`) düzenleyip `python3 build.py` çalıştırın. Pazar-maliyet ve üretici-rakip bölümleri `kaynak/` klasöründeki iki rapordan alınır. Araştırma notları, hesap dosyaları (maliyet modeli, satış tahmini, 2022 analizi) de `kaynak/` altında.
- Arama motorlarına kapalıdır (`robots.txt`, `noindex`). Link bilen herkes görebilir; linki paylaşmayın.

## Kalıplar (`kalip/`)

Yedi modelin 1:1 kalıpları ve teknik föyleri. Ölçüler ve yapı `kalip/models/<model>.py` içinde; kurallar `kalip/parts.py`.
Yeniden üretmek için:

```
cd kalip && python3 techpack.py
```

Her model klasöründe: `kalip-plotter.pdf` (tam boy), `kalip-a4.pdf` (A4 parçalı), `kalip.dxf` (CAD, ASTM/AAMA katmanları),
`kalip.svg`, `teknik-foy.pdf` ve `index.html`. Gerekenler: Python 3, PyMuPDF, ezdxf, Google Chrome (föy PDF'i için).
