import openpyxl,collections,re,json
wb=openpyxl.load_workbook('/Users/ismailegilmez/Downloads/SATIŞ RAPORU_Ocak.xlsx',data_only=True)
rows=[r for r in wb['Ocak'].iter_rows(min_row=4,max_row=687,values_only=True) if r[1] and r[0]]
def cat(n):
    l=n.lower()
    if 'yemek bedeli' in l or 'danica' in l: return 'Çanta dışı: yemek/gıda'
    if l in('hizmet bedeli','kapıda ödeme','vade farkı','6 taksit vade komisyonu'): return 'Ücret satırları'
    if 'bakım çantası' in l or 'anne bebek çantası' in l: return 'Bebek bakım çantası'
    if 'yemek çantası' in l: return 'Termal yemek çantası'
    if 'laptop' in l: return 'Laptop çantası'
    return 'Diğer anne-bebek ürünleri'
def fam(n):
    l=n.lower()
    for k in ['belem','bosphore elegante','bosphore','mazarine','dian','elegante termal','chef in the bag','laptop']:
        if k in l: return {'elegante termal':'Chef in the Bag Elegante (vegan deri)','chef in the bag':'Chef in the Bag (kumaş)'}.get(k,k.title())
    return 'Poadas Bebek Bakım (siyah)' if 'bakım çantası' in l else n
C=collections.defaultdict(lambda:[0,0,0]); F=collections.defaultdict(lambda:[0,0,0,[]])
for d,n,q,p,c in rows:
    k=cat(n); C[k][0]+=q; C[k][1]+=p*q; C[k][2]+=(c or 0)*q
    if k in('Bebek bakım çantası','Termal yemek çantası','Laptop çantası'):
        f=F[fam(n)]; f[0]+=q; f[1]+=p*q; f[2]+=(c or 0)*q; f[3]+= [p]*int(q)
for k,v in C.items(): print(k,[round(x) for x in v])
print()
for k,v in sorted(F.items(),key=lambda x:-x[1][1]):
    import statistics as s
    print(k,int(v[0]),round(v[1]),round(v[2]),'avg',round(v[1]/v[0],1),'median',s.median(v[3]),'unitcost',round(v[2]/v[0],1))
# 5 Jan
c5=collections.Counter(); 
for d,n,q,p,c in rows:
    if d=='05.01.2022': c5[(n[:50],p)]+=q
print(c5.most_common(8))
# yemek rows
for r in rows:
    if 'emek bedeli' in r[1] or 'Danica' in r[1]: print(r)

import datetime
bag=('Bebek bakım çantası','Termal yemek çantası','Laptop çantası')
D=collections.Counter(); W=collections.Counter(); COL=collections.Counter()
for d,n,q,p,c in rows:
    if cat(n) in bag:
        D[d]+=q; W[datetime.datetime.strptime(d,'%d.%m.%Y').strftime('%a')]+=q
        m=re.search(r'(Siyah|Gri|Kahve|Pudra|Turuncu|Mor|Altın|altın|Bakır|bakır|Mavi|Yeşil|Kırmızı|Pembe|Sarı|Lacivert|Vizon|Bordo|Taba)',n)
        COL[(m.group(1).capitalize() if m else 'belirsiz')]+=q
print(json.dumps(sorted(D.items(),key=lambda x:x[0][3:5]+x[0][:2]),ensure_ascii=False)); print(W); print(COL.most_common())
price=collections.Counter()
for d,n,q,p,c in rows:
    if fam(n)=='Belem': price[round(p)]+=q
print('belem prices',sorted(price.items()))
