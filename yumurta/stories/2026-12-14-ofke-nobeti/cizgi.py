# Öfke nöbetinde bunu söyleme, bunu söyle (Pazartesi, 1-3 yaş). Çizgi stili, kütüphane.
from motor import Karakter as K, Plan

SALON, PARK, COCUK = 'salon.jpg', 'park.jpg', 'cocuk-odasi.jpg'
YER = 1720
CX = 1720


def kur(s):
    W = s.W
    L = [ln['start'] for ln in s.lines]
    son = s.dur + .45
    c = [0.0] + [l - .05 for l in L[1:]] + [son]

    H = {'anne': {'cokme': 760, 'konus': 1120, 'dur': 1120, 'dusunceli': 1120},
         'yurumeye': {'dur': 540, 'ofke': 540}}

    def k(ad, poz, x, y=YER, **kw):
        p = poz if isinstance(poz, str) else poz[0][1]
        return K(ad, poz, x=x, y=y, h=kw.pop('h', H[ad][p]), **kw)

    P = []
    # 0) Kanca: parkta çocuk öfkeden tepiniyor.
    P.append(Plan(c[0], c[1], PARK, [(0, CX, 1330, 1.45), (c[1], CX, 1340, 1.55)],
                  karakterler=[k('yurumeye', 'ofke', CX, hareket='titre')]))
    # 1) "Sus artık, sakin ol!" : anne ayakta, çocuk öfkeli.
    P.append(Plan(c[1], c[2], PARK, [(c[1], CX, 1180, 1.1), (c[2], CX, 1190, 1.16)],
                  karakterler=[k('anne', 'konus', CX - 250), k('yurumeye', 'ofke', CX + 230, hareket='titre')]))
    # 2) Genelde 18 ay civarında başlar, çok yaygın: salonda çocuk.
    P.append(Plan(c[2], c[3], SALON, [(c[2], CX + 80, 1320, 1.3), (c[3], CX - 20, 1330, 1.38)],
                  karakterler=[k('yurumeye', 'ofke', CX)]))
    # 3) Kelimelerle anlatamaz: daha yakın.
    P.append(Plan(c[3], c[4], SALON, [(c[3], CX, 1380, 1.6), (c[4], CX, 1390, 1.7)],
                  karakterler=[k('yurumeye', 'ofke', CX, hareket='titre')]))
    # 4) Seni üzmek için değil: anne düşünceli, çocuk öfkeli.
    P.append(Plan(c[4], c[5], SALON, [(c[4], CX - 40, 1180, 1.1), (c[5], CX + 20, 1180, 1.16)],
                  karakterler=[k('anne', 'dusunceli', CX - 250), k('yurumeye', 'ofke', CX + 230)]))
    # 5) Yanına çök: "Çok kızdın, buradayım."
    P.append(Plan(c[5], c[6], PARK, [(c[5], CX, 1330, 1.14), (c[6], CX, 1340, 1.22)],
                  karakterler=[k('anne', 'cokme', CX - 220), k('yurumeye', 'ofke', CX + 200)]))
    # 6) İpucu 1: önce sen sakin kal.
    P.append(Plan(c[6], c[7], SALON, [(c[6], CX + 60, 1330, 1.16), (c[7], CX - 40, 1330, 1.22)],
                  karakterler=[k('anne', 'cokme', CX - 220), k('yurumeye', 'ofke', CX + 200)]))
    # 7) İpucu 2: duyguya ad koy (parkta kalmak istiyordun).
    P.append(Plan(c[7], c[8], PARK, [(c[7], CX - 60, 1330, 1.16), (c[8], CX + 40, 1330, 1.22)],
                  karakterler=[k('anne', 'cokme', CX - 220), k('yurumeye', 'ofke', CX + 200)]))
    # 8) İpucu 3: sınırı koru, eve gidiyoruz.
    P.append(Plan(c[8], c[9], PARK, [(c[8], CX, 1000, 1.08), (c[9], CX, 1000, 1.1)],
                  karakterler=[k('anne', 'dur', CX - 250), k('yurumeye', 'ofke', CX + 230)]))
    # 9) Ağlayınca istediğini verme.
    P.append(Plan(c[9], c[10], SALON, [(c[9], CX, 1180, 1.1), (c[10], CX, 1190, 1.16)],
                  karakterler=[k('anne', 'dusunceli', CX - 250), k('yurumeye', 'ofke', CX + 230)]))
    # 10) Tehlikeliyse sakince sarıl: çocuk odası, çocuk sakinleşiyor.
    P.append(Plan(c[10], c[11], COCUK, [(c[10], CX, 1330, 1.16), (c[11], CX, 1340, 1.24)],
                  karakterler=[k('anne', 'cokme', CX - 190), k('yurumeye', 'dur', CX + 160)]))
    # 11) Kuralları sakinleşince anlat.
    P.append(Plan(c[11], c[12], COCUK, [(c[11], CX + 60, 1330, 1.16), (c[12], CX - 40, 1330, 1.22)],
                  karakterler=[k('anne', 'cokme', CX - 220), k('yurumeye', 'dur', CX + 200)]))
    # 12) Endişen varsa doktora: salon, anne anlatıyor.
    P.append(Plan(c[12], c[13], SALON, [(c[12], CX - 20, 1180, 1.1), (c[13], CX - 20, 1170, 1.14)],
                  karakterler=[k('anne', 'konus', CX - 250), k('yurumeye', 'dur', CX + 230)]))
    # 13) Gönder: kancadaki park kadrajına dön, çocuk artık sakin, anne yanında.
    P.append(Plan(c[13], c[14], PARK, [(c[13], CX, 1300, 1.14), (c[14], CX, 1320, 1.3)],
                  karakterler=[k('anne', 'cokme', CX - 220), k('yurumeye', 'dur', CX + 200)]))

    cues = [{'t': round(t, 3), 'type': 'whoosh'} for t in c[1:-1]]
    return {
        'planlar': P,
        'sure': son,
        'kapak': {'ust': 'yerde tepinirken', 'dev': 'bunu', 'alt': 'söyleme', 'until': c[1] - .05, 'y': .2},
        'kartlar': [(W('sus') - .05, c[2] - .05, 'Bunu söyleme', '"Sus artık, sakin ol!"', .2),
                    (W('on') - .1, c[3] - .05, '18 ay civarı başlar', 've çok yaygındır', .2),
                    (W('çok', 2) - .05, c[6] - .05, 'Bunu söyle', '"Çok kızdın, buradayım."', .2),
                    (c[6] + .05, c[7] - .05, '1. Önce sen sakin kal', 'sakinliğin ona da geçer', .2),
                    (c[7] + .05, c[8] - .05, '2. Duyguya ad koy', '"Parkta kalmak istiyordun."', .2),
                    (c[8] + .05, c[9] - .05, '3. Sınırı koru', '"Kızgınsın ama eve gidiyoruz."', .2),
                    (c[10] + .05, c[11] - .05, 'Tehlikeliyse', 'sakince sarıl, güvende tut', .2),
                    (c[11] + .05, c[12] - .05, 'Kaynak', 'NHS, Mayo Clinic, CDC, Zero to Three', .2),
                    (c[12] + .05, c[13] - .05, 'Endişen varsa', 'çocuk doktoruna danış', .2),
                    (c[13] + .05, son, 'Bir tanıdığına gönder', 'o da öğrensin', .2)],
        'altyazi_y': .8,
        'cues': cues,
    }
