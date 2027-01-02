# Spacehugo · Marka raporu

Spacehugo markasının raporu: piyasa analizi, beş çantanın sayfaları, satış hesaplayıcı ve arşiv.

- Yayın: GitHub Pages. Arama motorlarına kapalıdır (`robots.txt`, `noindex`); linki bilen görür.
- Yeniden üretmek için: `python3 marka_build.py`.
  - `index.html`: ana sayfa, piyasa analizi (Trendyol verisi `../research_notes/Trendyol çanta satışları/data`).
  - `canta-yemek.html`, `canta-ilac.html`, `canta-makyaj.html`, `canta-bebek.html`, `canta-carrier.html`: çanta sayfaları (görseller, ürün kartı, yapı, kalıp, paketleme). Üreticiye gösterilir: fiyat, maliyet ve firma adı yazılmaz; betik bunu kontrol eder ve yasak kelimede durur.
  - Kalıplar `kalip_canta.py` ve `kalip_tasima.py`'den gelir (`kalip-*.html` olarak da yazdırılabilir).
  - `old.html`: arşiv dizini.
- `hesap.html`: beş çantalı satış hesaplayıcı, elle yazılır. İç kullanım içindir.
- `old/`: önceki sekmeler, olduğu gibi. Onları üreten eski betikler (`build.py`, `konum_build.py`, `tedarikciler.py`, `urun_build.py`) arşiv olarak kilitli; çalıştırılmaz.
- `kalip/`: yedi eski modelin 1:1 kalıpları ve teknik föyleri (`cd kalip && python3 techpack.py`).
