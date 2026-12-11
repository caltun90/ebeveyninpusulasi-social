# "Okul nasıldı?" yerine ne sorulur? (6-12 yaş, Cuma: Ekran, telefon, okul). Çizgi stili, kütüphane.
from motor import Karakter as K, Plan

SALON, COCUK, MUTFAK, YEMEK = 'salon.jpg', 'cocuk-odasi.jpg', 'mutfak.jpg', 'yemek-odasi.jpg'
GECE, OKUL, SINIF = 'gece-odasi.jpg', 'okul-onu.jpg', 'sinif.jpg'
YER = 1720
CX = 1720
SOKAK = 1640   # okul önünde kaldırım


def kur(s):
    W = s.W
    L = [ln['start'] for ln in s.lines]
    son = s.dur + .45
    c = [0.0] + [l - .05 for l in L[1:]] + [son]

    H = {'anne': {'cokme': 760, 'konus': 1120, 'dur': 1120, 'dusunceli': 1120},
         'baba': {'cokme': 780, 'dur': 1150},
         'okul': {'dur': 880, 'uzgun': 860}}

    def k(ad, poz, x, y=YER, **kw):
        p = poz if isinstance(poz, str) else poz[0][1]
        return K(ad, poz, x=x, y=y, h=kw.pop('h', H[ad][p]), **kw)

    P = []
    # 0) Kanca: okul çıkışı, anne soruyor, oğlan sırt çantasıyla.
    P.append(Plan(c[0], c[1], OKUL, [(0, CX - 30, 1006, 1.05), (c[1], CX - 30, 1000, 1.1)],
                  karakterler=[k('anne', 'konus', CX - 220, y=SOKAK), k('okul', 'dur', CX + 190, y=SOKAK)]))
    # 1) Bu soru çok büyük: oğlan yakın.
    P.append(Plan(c[1], c[2], OKUL, [(c[1], CX + 200, 1230, 1.5), (c[2], CX + 200, 1240, 1.58)],
                  karakterler=[k('okul', 'dur', CX + 200, y=SOKAK)]))
    # 2) Koca bir günü tek kelimeyle: sınıfta, oğlan başını tutuyor.
    P.append(Plan(c[2], c[3], SINIF, [(c[2], CX - 100, 1330, 1.35), (c[3], CX + 60, 1330, 1.42)],
                  karakterler=[k('okul', 'uzgun', CX, y=1800)]))
    # 3) Yorgun ve aç: mutfakta oğlan, yakın.
    P.append(Plan(c[3], c[4], MUTFAK, [(c[3], 1700, 1330, 1.5), (c[4], 1700, 1340, 1.58)],
                  karakterler=[k('okul', 'uzgun', 1700, y=1760)]))
    # 4) Önce yesin, dinlensin: mutfakta anne ve oğlan.
    P.append(Plan(c[4], c[5], MUTFAK, [(c[4], 1720, 1250, 1.1), (c[5], 1720, 1260, 1.16)],
                  karakterler=[k('anne', 'dur', 1460, y=1760), k('okul', 'dur', 1960, y=1760)]))
    # 5) Genel değil, somut soru: salonda anne anlatıyor.
    P.append(Plan(c[5], c[6], SALON, [(c[5], CX - 150, 1180, 1.3), (c[6], CX - 150, 1170, 1.4)],
                  karakterler=[k('anne', 'konus', CX - 150)]))
    # 6) İpucu 1: ne güldürdü? Anne diz çöker.
    P.append(Plan(c[6], c[7], SALON, [(c[6], CX, 1320, 1.12), (c[7], CX, 1330, 1.2)],
                  karakterler=[k('anne', 'cokme', CX - 220), k('okul', 'dur', CX + 200)]))
    # 7) İpucu 2: teneffüste kimle oynadın? Baba diz çöker.
    P.append(Plan(c[7], c[8], COCUK, [(c[7], CX, 1320, 1.12), (c[8], CX, 1330, 1.2)],
                  karakterler=[k('baba', 'cokme', CX - 230), k('okul', 'dur', CX + 200)]))
    # 8) İpucu 3: kim iyi davrandı? Çocuk odasında anne.
    P.append(Plan(c[8], c[9], COCUK, [(c[8], CX + 60, 1320, 1.2), (c[9], CX - 40, 1320, 1.2)],
                  karakterler=[k('anne', 'cokme', CX - 220), k('okul', 'dur', CX + 200)]))
    # 9) Önce sen anlat: mutfakta anne anlatıyor, oğlan dinliyor.
    P.append(Plan(c[9], c[10], MUTFAK, [(c[9], 1720, 1250, 1.1), (c[10], 1720, 1260, 1.16)],
                  karakterler=[k('anne', 'konus', 1460, y=1760), k('okul', 'dur', 1960, y=1760)]))
    # 10) Telefonu bırak, "sonra ne oldu?": salonda baba ve oğlan.
    P.append(Plan(c[10], c[11], SALON, [(c[10], CX, 1250, 1.08), (c[11], CX, 1260, 1.14)],
                  karakterler=[k('baba', 'dur', CX - 250), k('okul', 'dur', CX + 220)]))
    # 11) Akşam yemeği ya da yatmadan önce: yemek odası.
    P.append(Plan(c[11], c[12], YEMEK, [(c[11], CX - 40, 1250, 1.08), (c[12], CX - 40, 1260, 1.14)],
                  karakterler=[k('anne', 'dur', CX - 260), k('okul', 'dur', CX + 220)]))
    # 12) Bazı günler anlatmak istemez: gece odası, oğlan tek.
    P.append(Plan(c[12], c[13], GECE, [(c[12], CX, 1300, 1.22), (c[13], CX, 1310, 1.28)],
                  karakterler=[k('okul', 'uzgun', CX)]))
    # 13) Gönder: kancadaki kadraja dön.
    P.append(Plan(c[13], c[14], OKUL, [(c[13], CX - 20, 1006, 1.1), (c[14], CX - 20, 1006, 1.05)],
                  karakterler=[k('anne', 'dur', CX - 220, y=SOKAK), k('okul', 'dur', CX + 190, y=SOKAK)]))

    cues = [{'t': round(t, 3), 'type': 'whoosh'} for t in c[1:-1]]
    return {
        'planlar': P,
        'sure': son,
        'kapak': {'ust': '"okul', 'dev': 'nasıldı?"', 'alt': 'yerine bunu sor', 'until': W('bu') - .1, 'y': .52},
        'kartlar': [(W('koca') - .1, c[3] - .05, 'Koca bir gün', 'tek kelimeye sığmaz: "iyi"', .2),
                    (W('yorgun') - .2, c[4] - .05, 'Yorgun ve aç', 'okuldan yeni geldi', .2),
                    (W('önce') - .05, c[5] - .05, 'Önce atıştırma', 'sonra sohbet', .2),
                    (W('somut') - .2, c[6] - .05, 'Genel değil, somut sor', 'küçük sorular', .42),
                    (W('bir', 3) - .05, c[7] - .05, '1. Ne güldürdü?', '"Bugün seni en çok ne güldürdü?"', .2),
                    (W('iki') - .05, c[8] - .05, '2. Kimle oynadın?', '"Teneffüste kimle oynadın?"', .2),
                    (W('üç') - .05, c[9] - .05, '3. Kim iyi davrandı?', '"Sen kime iyi davrandın?"', .2),
                    (W('bazen') - .05, c[10] - .05, 'Önce sen anlat', '"Bil bakalım bugün ne oldu?"', .61),
                    (W('telefonu') - .1, c[11] - .05, 'Telefonu bırak', '"Sonra ne oldu?"', .61),
                    (W('sohbet') - .05, c[12] - .05, 'En iyi anlar', 'akşam yemeği, yatmadan önce', .61),
                    (W('bazı') - .05, c[13] - .05, 'Kaynak: Raising Children', 'SickKids, Children\'s Health', .17),
                    (W('bunu') - .05, son, 'Bir tanıdığına gönder', 'o da denesin', .11)],
        'altyazi_y': .8,
        'cues': cues,
    }
