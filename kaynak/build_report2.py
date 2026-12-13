import html
E=html.escape
M=[ # name, city, district/address, phone, email, web, makes, fason, moq, note, tier
("Zanat Çanta","İstanbul","Bayrampaşa, Altıntepsi Mah. Ardaturan Cad. No 48-50A","+90 535 686 89 99 (WhatsApp)","alpergursoz@zanatcanta.com","zanatcanta.com · @zanatcanta","Suni/gerçek deri kadın çantası, sırt, bebek bakım çantası","Evet, yalnızca fason: tasarım, numune, seri","500/model (renklere bölünebilir)","Bebek çantası + suni deri; en uygun profil","A"),
("Bagworld Saraciye","İstanbul","Küçükçekmece, Kemalpaşa Mah. Bağlar Cad. 3. Can Sok. No 10-12B","+90 212 909 42 04","info@bagworld.com.tr","bagworld.com.tr","600D anne bebek çantası, laptop, termal","Özel üretim (ölçü, malzeme, logo)","200 adet, 15–20 gün","Numune ücreti siparişte iade (beyan)","A"),
("Viora Bags","İstanbul","Zeytinburnu, Çırpıcı Mah. Modabağ A Sok. No 7/A","0 553 019 58 01","bagsviora@gmail.com","cantaimalatci.com","Anne-bebek, sırt, laptop, termal","Evet, markalara fason","Belirtilmemiş","Ürün yelpazesi çok geniş","A"),
("Chepni Tekstil Tasarım","İstanbul","Avcılar, Gümüşpala Mah. Kaynata Sok. No 5/1","0212 671 61 33 · 0 532 067 32 81","info@chepni.com.tr","chepni.com.tr","Anne-bebek, sırt, laptop, taktik","Özel tasarım","Belirtilmemiş","Sırt çantası dikim tecrübesi","A"),
("PromosyonÇantam","Ankara","Ulus, Hisarparkı Cad. Çantacılar Sok. Kılıçay İş Hanı No 3-136","+90 553 324 35 86 (WhatsApp)","bulunamadı","promosyoncantam.com.tr","Sırt, termal, bez, fuar çantası","Evet: kalıp, numune, seri; sizin kumaşınızla da","100 (özel üretimde daha az), 7–15 iş günü","Ankara'daki en net fason teklifi; numune ücreti siparişte iade","A"),
("Mega Everest (Uçar Tekstil)","İstanbul","Zeytinburnu, Sümer Mah. 3. Sok. No 10","0 535 568 48 63 (WhatsApp)","mega.everest.@gmail.com (sayfada böyle)","megaeverest.com","Termal/soğutucu çanta, sırt, laptop","Evet, şartnameye göre","Belirtilmemiş","Orbit için en uygun aday","A"),
("Oceans Bag","İstanbul","Adres bulunamadı","bulunamadı","bulunamadı","europages kaydı","Suni/gerçek deri el ve sırt çantası","Evet, private label","Belirtilmemiş","1973'ten beri, 7.000 çanta/ay (beyan)","B"),
("Yedideri","İstanbul","İkitelli OSB, Aykosan 4'lü B Blok No 1 B Kat 2 İç Kapı 163","+90 552 626 88 07","bulunamadı","yedideri.com · @yedideri","Hakiki deri çanta, cüzdan, deri etiket","Evet, fason + private label","50+","Düşük MOQ; logolu deri etiket için de aday","B"),
("Gençler Çanta","İstanbul","Bayrampaşa, Terazidere Mah. Filiz Sok. No 195/A (197/A da geçiyor)","+90 212 567 92 65","gencler@genclercanta.com","genclercanta.com · @genclercanta","Promosyon anne-bebek, sırt, termal, laptop","Özel tasarım","200–500, 3–6 hafta","Promosyon ağırlıklı","B"),
("Net Bilişim","İstanbul","Adres bulunamadı","0850 259 41 01","bulunamadı (form)","netbilisim-tr.com","Sırt, laptop, evrak","Evet, markalara fason","“Düşük” (rakam yok)","Promosyon ağırlıklı","B"),
("Çanta Shop (EYE)","İstanbul","Zeytinburnu, Sümer Mah. Adnan Kahveci Sok. No 75/A","0212 529 23 24 · 0532 055 07 25","sayfada gizli","cantashop.net · @cantashopnet_","Sırt, laptop, termos, deri, seyahat","Evet, fason; Pantone eşleme","Belirtilmemiş","50.000/ay (beyan)","B"),
("Okyanus Çanta","İstanbul","Adres bulunamadı","0212 582 59 99 · 0553 853 24 33","okyanus@promosyoncantaimalati.com","promosyoncantaimalati.com","Sırt, laptop, termal, suni deri, anne-bebek","Evet, marka etiketi, gizlilik","“Esnek”","20+ yıl (beyan)","B"),
("Aras Çanta","İstanbul","Zeytinburnu, Sümer Mah. 9/2 Sok. No 4/A","0212 664 51 30","info@arascanta.com","arascanta.com","Sırt, laptop, anne-bebek, termal, öğle yemeği","Özel logo ve tasarım","Belirtilmemiş","1995'ten beri","B"),
("M&W (Marka Teknoloji)","İstanbul","Adres bulunamadı (0216 hattı)","0 554 542 24 25 · 0216 370 91 54","info@markateknoloji.com.tr","mw.com.tr","Anne-bebek el/sırt çantası, organizer","Özel üretim","1.000","MOQ yüksek","B"),
("Moye Çanta","Ankara","Altındağ, Zübeyde Hanım 643. Sok. No 6/G","0507 715 45 83 · 0530 579 45 83","sayfada gizli","moyecanta.com · @moyecanta","27 anne-bebek modeli (termo astarlı), sırt, termal","Fason belirtilmemiş; logo baskı","Belirtilmemiş","Ankara'da bebek çantası listeleyen tek firma","B"),
("Çanta Grup Deri (CantaCenter)","Ankara","Ulus, Hisarparkı Cad. Çantacılar Sok. 4/A","0312 310 56 76 · 0532 203 78 44","cantacenter@hotmail.com","cantacenter.com.tr","İş, kadın, sırt, laptop çantası","Belirtilmemiş","Belirtilmemiş","1992'den beri","B"),
("Bumink Çanta","İstanbul","Zeytinburnu, Çırpıcı Mah. Modabağ 1. Sok. No 37","+90 536 375 92 71","bulunamadı","cantaimalatcisi.com","Promosyon bebek bakım çantası","Belirtilmemiş","Belirtilmemiş","Toptan","C"),
("Anka Çanta","İstanbul","Esenler, Oruçreis Mah. Tekstilkent Cad. 10AK B03 Blok 105-52","0553 466 63 86","info@ankacanta.com.tr","ankacanta.com.tr · @ankacantatoptan","Bez, sırt, laptop, anne-bebek","Belirtilmemiş","Belirtilmemiş","Toptancı mı üretici mi belirsiz","C"),
("Nezni Tekstil","İstanbul","Bayrampaşa, İsmetpaşa Mah. Hisar Sok. Üstün İş Hanı No 20 D 7","+90 554 226 35 38","sales@nezni.com","nezni.com.tr","Termal/soğutucu çanta, bez, sırt","Özel üretim","Belirtilmemiş","Termal yedek aday","C"),
("TermBag","İstanbul","Ümraniye, Yukarı Dudullu Mah. 18 Mart Cad. No 9/13A","+90 216 208 44 32","info@termalcanta.com","termalcanta.com","20–52 L termal çanta","Belirtilmemiş","Belirtilmemiş","Büyük hacimli","C"),
("Acil Çanta","İstanbul","Zeytinburnu, Veliefendi 74/B Çıkmaz Sok. 5A","0212 664 99 10 · 0530 880 99 11","sayfada gizli","acilcanta.com · @acilcanta","Promosyon sırt, laptop, bez","Belirtilmemiş","Belirtilmemiş","Promosyon","C"),
("Glowleather Atelier","İstanbul","Adres bulunamadı","bulunamadı","bulunamadı (form)","glowleatheratelier.com","Hakiki deri çanta","Evet, numune + seri","Rakam yok","Yalnızca deri","C"),
("Hibo Çanta","İstanbul","Fatih, Aydın Saray İş Hanı 6/Z-23, Tiyatro Cd.","0 552 361 15 08","bulunamadı","hibocanta.com · @cantahibo","Suni deri kadın çantası","Fason yok, toptan","15","Toptancı","C"),
("Naturel Çanta","Ankara","Ulus, Çantacılar Sok. Kılıç Ay Çarşısı Alt Kat No 159","0507 735 01 40","bulunamadı","naturelcantatamiri.com","Teknik/özel üretim çanta, termal","Özel üretim","Belirtilmemiş","Teknik çanta ağırlıklı","C"),
("Kenan Çanta","Ankara","Ulus, Çantacılar Sok. No 12/1","+90 312 311 09 31","sayfada gizli","kenancanta.com.tr","Sırt, evrak, laptop","Belirtilmemiş","Belirtilmemiş","Üretici mi satıcı mı belirsiz","C"),
("Ankara Bez Çanta","Ankara","İvedik OSB, Matbaacılar Sit. 1515. Sok. No 22","0312 394 58 09 · 0532 386 86 29","info@ankarabezcanta.com","ankarabezcanta.com","Bez/kanvas çanta","Belirtilmemiş","Belirtilmemiş","Yalnızca toz torbası/bez için","C"),
("Başkent Çanta","Ankara","Hacıbayram (açık adres doğrulanamadı)","0312 311 91 35 (yalnız arama özetinde)","bulunamadı","baskentcanta.com","Perakende deri çanta, valiz","Yok","—","Düşük öncelik","C"),
("Mert Çanta","İstanbul","Güngören, Ahmet Kutsi Tecer Cad. No 8/B (dizin)","bulunamadı","bulunamadı","bulunamadı","Deri çanta, bavul (dizin)","Belirtilmemiş","—","Yalnızca dizin kaydı","C"),
("Akgül Çanta (Woys Bags)","Adana (bölge dışı)","Seyhan, Kocavezir Mah. Karacaoğlan Cad. Kocavezir İşhanı No 5/1002","+90 543 695 11 31","marketing@akgulcanta.com.tr","akgulcanta.com.tr · @akgultoptancanta","Anne-bebek çantası 630/670D, termal folyo, 24 renk","Evet, fason + ihracat","Teklifle","Bebek çantasında en uzman; referans","A"),
]
S=[
("Pala Suni Dericilik","İstanbul · Bayrampaşa","+90 212 674 01 07 · +90 533 020 83 48","international@palasunideri.com","palasunideri.com","Çantalık suni deri"),
("Şahin Suni Deri","İstanbul","0212 771 41 40 · 0212 517 11 85","info@sahinsunideri.com","sahinsunideri.com","Suni deri imalat + toptan (metalik PU sorulmalı)"),
("Sefa Fermuar (YKK bayii)","İstanbul · Merter","0212 637 44 70 · 0212 637 65 66","info@sefafermuar.com.tr","sefafermuar.com.tr · @sefa.fermuar","YKK metal/spiral fermuar, çıtçıt, perçin"),
("Ferpa Fermuar","İstanbul · Fatih (randevuyla)","+90 536 776 54 45 (WhatsApp)","form","ferpa.net","Fermuar, halka, toka, kanca, tela, astar"),
("VİP Çanta Aksesuar","İstanbul · Beyazıt, Tiyatro Cad. No 38","0541 654 06 89 · 0212 517 17 37","info@vipcantaksesuar.com","vipcantaksesuar.com","Kilit, halka, toka, zincir, fermuar, mıknatıs"),
("PNR Çanta & Aksesuar","İstanbul · Beylikdüzü","+90 553 344 00 09","bulunamadı","pnrcantaksesuar.com · @pnrcantaksesuar","Metal aksesuar, kulp, kordon, taban"),
("Erdal Dericilik","Ankara (0312 hattı; şehir sayfada yok)","0312 311 67 11","bulunamadı","cantamalzemeleri.com","Suni deri, tela, fermuar, metal/plastik aksesuar"),
("Çantayap","İzmir · Kemeraltı (yedek)","+90 533 595 54 84","bulunamadı","cantayap.com.tr","Suni deri, fermuar, kulp, zincir, toka"),
]
TIER={"A":"Önce bunlar","B":"İkinci tur","C":"Düşük öncelik / yalnız belirli iş"}
def mrows():
    out=[]
    for t in "ABC":
        out.append(f'<tr class="grp"><td colspan="8">{TIER[t]}</td></tr>')
        for r in M:
            if r[10]!=t: continue
            out.append("<tr>"+"".join(f"<td>{E(x)}</td>" for x in (r[0],r[1]+" · "+r[2],r[3],r[4],r[5],r[6],r[7]+(" · MOQ "+r[8] if r[8] not in ("Belirtilmemiş","—") else ""),r[9]))+"</tr>")
    return "\n".join(out)
def srows(): return "\n".join("<tr>"+"".join(f"<td>{E(x)}</td>" for x in r)+"</tr>" for r in S)
C=[ # brand, seller, price, rating, ratings, est units/month, est revenue, adv, dis
("Lui Baby (+ alt marka Elite Seal Luna)","Lui Baby (kendi mağazası)","530–1.190","4,4–4,8","14.256","1.000–2.700","0,9–2,3 M","Pazarın en çok yorumlu markası; askı aparatı, alt açma matı, anahtarlık hediyeli setler; 15+ ilan, çok renk; düşük fiyat","Kumaş, sıradan görünüm; marka hikâyesi yok; düşük fiyat premium algıyı engelliyor"),
("Little Baby (Marla, Oysbella, Elsa, Style)","Miniş Bebe","550–2.110","4,3–4,7","4.707","1.000–2.800","0,9–2,4 M","Geniş fiyat merdiveni (550'den 2.100'e); termal model Oysbella; yüksek puan","Satış bayi mağazasından; marka kimliği zayıf; kumaş"),
("Northern Fashion (TİRVEM, Ksburda, Genel Markalar)","Northern Fashion, TİRVEM","385–1.100","3,2–3,9","4.774","1.000–2.700","0,6–1,7 M","En ucuz; yataklı model 1.563 puan; çok satıcı üzerinden yayılım","Pazarın en düşük puanları (3,2–3,9): kalite şikâyeti; ucuz görünüm"),
("Lucina (Days, Lily)","LUCINA (kendi mağazası); Hepsiburada'da da","2.000–2.600","4,5–4,8","1.124","~470–3.200 (iki yöntem çok farklı)","1,2–8,0 M","Premium bandın lideri; 5 ilanda günde ~3.400 görüntülenme; termal, su geçirmez; HB'de de güçlü","Tek ana model; kumaş, deri görünümü yok; fiyat tavanı 2.600"),
("Elele (Venice 3in1, Flora 2 4in1)","Elelebaby","1.640–2.000","4,7–4,8","1.393","470–1.270","0,8–2,2 M","3'ü/4'ü 1 arada setler; yüksek puan; bebek ürünleri markası güveni","Kumaş, bebeksi desen; anne stili zayıf"),
("Özgün Baby / Disanuva","Avşar Baby, Özgün Baby","500–2.550","3,0–4,7","419","~90–175 (puana göre); sepet sayıları çok yüksek","0,1–0,3 M","Suni deri, deri detay: bize en yakın görünüm; 107 bin favori, 15 bin sepet (Jumbo)","Puan sayısı az, fiyatlar tutarsız (500 ile 2.550 arası); sepet/favori ile satış arasında büyük fark"),
("Focux / byhakan","byHAKAN","650–1.335","4,3–4,9","945","200–400","0,1–0,3 M","Premium kumaş serisi (vizon, krem) sade ve şık","Düşük hacim; görünürlük az"),
("Kinder Baby Merlin","MINIMODA","1.479","4,0–4,8","727","150–300","0,2–0,45 M","Termal, orta-üst fiyat","Tek model; 5 renk ilanına bölünmüş"),
("Baby Home Urban","Ayhan Çocuk","1.799–1.999","—","0","bulunamadı","—","Suni deri, geniş hacim, çok cep: doğrudan Vega/Luna Lux rakibi","Hiç yorum yok, yeni"),
("USF","USF","732","4,4","36","100–280","0,1–0,2 M","Termal biberon gözlü el+sırt çantası","Az yorum"),
("Skip Hop (Forma)","MINIMODA, Minimoon, Minycenter, Yuumi","3.850–6.900","4,7–4,9","436","90–180","0,5–1,0 M","Uluslararası marka, organizer tasarımı, yüksek puan","Pahalı; distribütör mağazalarında; Türk annesine özel değil"),
("Lässig","Welcome Baby, Lamina Baby","4.000–13.000","—","0","bulunamadı (puan yok)","—","Avrupa markası, sürdürülebilir malzeme","Fiyat çok yüksek; Trendyol'da neredeyse satış yok"),
("Keçe organizer (mordesign, Babyjem, Hamur, Yunusoğlu, Evsella)","çeşitli","130–690","4,3–4,8","~6.500 (mordesign 5.805)","mordesign tek ilanda günde 964 görüntülenme","—","Çok satıyor, ucuz; hediye kategorisi","Doğrudan rakip değil: çanta içi düzenleyici. Bizim için set/aksesuar fırsatı"),
]
def crows(): return "\n".join("<tr>"+"".join(f"<td>{E(x)}</td>" for x in r)+"</tr>" for r in C)
T=open('report2_template.html').read()
open('rakip-uretici-raporu.html','w').write(T.replace('%%M%%',mrows()).replace('%%S%%',srows()).replace('%%C%%',crows()))
print(len(M),len(S),len(C))
