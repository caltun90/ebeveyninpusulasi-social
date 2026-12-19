# Çocuğun önünde tartışmak (Ebeveynin kendisi). Çizgi stili, kütüphane.
from motor import Karakter as K, Plan

SALON, COCUK, MUTFAK, YEMEK = 'salon.jpg', 'cocuk-odasi.jpg', 'mutfak.jpg', 'yemek-odasi.jpg'
GECE, PARK = 'gece-odasi.jpg', 'park.jpg'
YER = 1720
CX = 1720


def kur(s):
    W = s.W
    L = [ln['start'] for ln in s.lines]
    son = s.dur + .45
    c = [0.0] + [l - .05 for l in L[1:]] + [son]

    H = {'anne': {'cokme': 760, 'konus': 1120, 'dur': 1120, 'dusunceli': 1120},
         'baba': {'cokme': 780, 'dur': 1150},
         'okuloncesi': {'dur': 640, 'uzgun': 640}}

    def k(ad, poz, x, y=YER, **kw):
        p = poz if isinstance(poz, str) else poz[0][1]
        return K(ad, poz, x=x, y=y, h=kw.pop('h', H[ad][p]), **kw)

    MY = 1760  # mutfak zemini
    P = []
    # 0) Kanca: akşam yemek odasında kız üzgün, tavşanına sarılmış (az önce tartışma oldu).
    P.append(Plan(c[0], c[1], YEMEK, [(0, CX, 1250, 1.4), (c[1], CX, 1260, 1.5)],
                  karakterler=[k('okuloncesi', 'uzgun', CX, hareket='titre')]))
    # 1) İçin rahat olsun: salonda anne düşünceli.
    P.append(Plan(c[1], c[2], SALON, [(c[1], CX - 60, 1000, 1.12), (c[2], CX + 40, 1000, 1.18)],
                  karakterler=[k('anne', 'dusunceli', CX)]))
    # 2) Konu değil, nasıl tartışıldığı: mutfakta anne anlatıyor, baba dinliyor.
    P.append(Plan(c[2], c[3], MUTFAK, [(c[2], 1700, 1000, 1.06), (c[3], 1700, 1000, 1.1)],
                  karakterler=[k('anne', 'konus', 1700 - 230, y=MY), k('baba', 'dur', 1700 + 250, y=MY)]))
    # 3) Bağırmak, hakaret, küslük çocuğu korkutur: çocuk odasında kız üzgün, titriyor.
    P.append(Plan(c[3], c[4], COCUK, [(c[3], CX, 1260, 1.45), (c[4], CX, 1270, 1.55)],
                  karakterler=[k('okuloncesi', 'uzgun', CX, hareket='titre')]))
    # 4) Çözüldüğünü görmek öğretir: salonda anne ve baba yan yana.
    P.append(Plan(c[4], c[5], SALON, [(c[4], CX - 40, 1150, 1.06), (c[5], CX + 20, 1150, 1.1)],
                  karakterler=[k('anne', 'konus', CX - 240), k('baba', 'dur', CX + 240)]))
    # 5) İpucu 1: mola verin. Gece odasında anne düşünceli, sakinleşiyor.
    P.append(Plan(c[5], c[6], GECE, [(c[5], CX - 100, 1040, 1.1), (c[6], CX + 20, 1030, 1.16)],
                  karakterler=[k('anne', 'dusunceli', CX - 40)]))
    # 6) İpucu 2: barıştığınızı gösterin. Yemek odasında anne ve baba yan yana.
    P.append(Plan(c[6], c[7], YEMEK, [(c[6], CX, 1000, 1.06), (c[7], CX, 1000, 1.1)],
                  karakterler=[k('anne', 'dur', CX - 220), k('baba', 'dur', CX + 220)]))
    # 7) İpucu 3: kısaca açıklayın. Çocuk odasında anne diz çökmüş, kız dinliyor.
    P.append(Plan(c[7], c[8], COCUK, [(c[7], CX, 1300, 1.12), (c[8], CX, 1310, 1.2)],
                  karakterler=[k('anne', 'cokme', CX - 230), k('okuloncesi', 'dur', CX + 200)]))
    # 8) Suçu kendinde arayabilir: gece odasında kız tek başına, üzgün.
    P.append(Plan(c[8], c[9], GECE, [(c[8], CX, 1270, 1.45), (c[9], CX, 1280, 1.55)],
                  karakterler=[k('okuloncesi', 'uzgun', CX)]))
    # 9) Sevenler de barışır: parkta baba diz çökmüş, kız neşeli.
    P.append(Plan(c[9], c[10], PARK, [(c[9], CX, 1300, 1.12), (c[10], CX, 1310, 1.2)],
                  karakterler=[k('baba', 'cokme', CX - 230), k('okuloncesi', 'dur', CX + 200)]))
    # 10) Sık ve sertse destek: salonda anne ve baba.
    P.append(Plan(c[10], c[11], SALON, [(c[10], CX - 20, 1000, 1.06), (c[11], CX - 20, 1000, 1.1)],
                  karakterler=[k('anne', 'konus', CX - 240), k('baba', 'dur', CX + 240)]))
    # 11) Gönder: kancadaki yemek odasına dön, anne diz çökmüş, kız sakin.
    P.append(Plan(c[11], c[12], YEMEK, [(c[11], CX, 1230, 1.1), (c[12], CX, 1250, 1.3)],
                  karakterler=[k('anne', 'cokme', CX - 240), k('okuloncesi', 'dur', CX + 220)]))

    cues = [{'t': round(t, 3), 'type': 'whoosh'} for t in c[1:-1]]
    return {
        'planlar': P,
        'sure': son,
        'kapak': {'ust': 'çocuğun önünde', 'dev': 'tartıştın', 'alt': 'mı?', 'until': c[1] - .05, 'y': .2},
        'kartlar': [(W('her') - .1, c[2] - .05, 'Suçlu değilsin', 'her tartışma zarar vermez', .2),
                    (W('nasıl') - .1, c[3] - .05, 'Konu değil', 'nasıl tartıştığınız önemli', .2),
                    (W('bağırmak') + .3, c[4] - .05, 'Bağırmak ve küslük', 'çocuğu korkutur, strese sokar', .2),
                    (W('sakin') - .1, c[5] - .05, 'Çözüldüğünü görmek', 'çocuğa çok şey öğretir', .2),
                    (c[5] + .05, c[6] - .05, '1. Mola verin', '"Sakinleşince konuşalım."', .2),
                    (c[6] + .05, c[7] - .05, '2. Barışmayı gösterin', 'kapalı kapı arkası yetmez', .2),
                    (c[7] + .05, c[8] - .05, '3. Kısaca açıklayın', '"Bu seninle ilgili değil."', .2),
                    (c[8] + .05, c[9] - .05, 'Çocuk suçu', 'kendinde arayabilir', .2),
                    (c[9] + .05, c[10] - .05, 'Kaynak', 'Raising Children, CHLA, UC Berkeley', .2),
                    (c[10] + .05, c[11] - .05, 'Sık ve sertse', 'bir uzmandan destek alın', .2),
                    (c[11] + .05, son, 'Bir tanıdığına gönder', 'o da öğrensin', .2)],
        'altyazi_y': .8,
        'cues': cues,
    }
