"""Rough Trendyol sales estimates per competitor brand, from public listing signals read 2026-12-14.
views = 'Son 24 saatte X kişi görüntüledi' (only shown above a threshold), ratings = rating count.
Method A: daily views x 30 x conversion (1% low, 2.7% high; ECDB puts Trendyol-wide at 2.7%, a bag at 800-2,500 TL likely converts lower).
Method B: lifetime ratings / rating share (assumed 5-10% of buyers rate) / months listed (assumed 24) -- all assumptions."""
D = {  # brand: list of (price, views24h or 0, ratings)
 "Lui Baby (+Elite Seal Luna)": [(782,863,4191),(1188,714,3372),(530,0,811),(594,0,1223),(594,0,324),(990,0,394),(782,0,475),(1188,0,698),(782,355,817),(782,0,751),(782,0,401),(782,0,414),(912,0,103),(782,0,150),(782,0,132)],
 "Little Baby (Miniş Bebe)": [(655,838,1564),(652,509,1176),(1261,354,212),(1240,724,347),(563,0,403),(551,0,105),(654,0,58),(613,0,96),(1221,0,176),(1881,0,159),(2107,0,260),(650,0,151)],
 "Northern Fashion": [(1099,653,1563),(393,803,503),(399,0,1778),(386,0,855),(420,0,43),(499,0,32)],
 "Lucina": [(2500,614,433),(2500,1800,184),(2500,531,194),(2500,452,153),(2500,0,160)],
 "Elele": [(1638,662,588),(1639,0,407),(1999,0,398)],
 "Focux / byhakan": [(669,0,354),(649,0,167),(694,0,203),(683,0,80),(649,0,69),(1335,0,35),(649,0,37)],
 "Kinder Baby Merlin": [(1479,0,383),(1479,0,140),(1479,0,96),(1479,0,63),(1479,0,45)],
 "USF": [(732,344,36)],
 "Özgün Baby / Disanuva (Avşar Baby)": [(2550,0,65),(2102,0,1),(699,0,40),(625,0,39),(1596,0,166),(1409,0,108)],
 "Skip Hop": [(5392,0,160),(5198,0,107),(5536,0,79),(4802,0,47),(5696,0,17),(5429,0,13),(6499,0,13)],
 "Lässig": [(12999,0,0),(10184,0,0)],
}
print("| Marka | İlan | Toplam puan | Görüntülenme/gün (görünen) | A: ay/adet | B: ay/adet | Ay ciro aralığı (TL) |")
for b, L in D.items():
    ratings = sum(r for _,_,r in L); views = sum(v for _,v,_ in L)
    avgp = sum(p*max(r,1) for p,_,r in L)/sum(max(r,1) for _,_,r in L)
    a = (views*30*0.01, views*30*0.027)
    bb = (ratings/0.10/24, ratings/0.05/24)
    lo = min(x for x in (a[0] or bb[0], bb[0])); hi = max(a[1], bb[1])
    print(f"| {b} | {len(L)} | {ratings} | {views or '—'} | {a[0]:.0f}–{a[1]:.0f} | {bb[0]:.0f}–{bb[1]:.0f} | {lo*avgp/1e6:.2f}–{hi*avgp/1e6:.2f} M (ort. fiyat {avgp:.0f}) |")
