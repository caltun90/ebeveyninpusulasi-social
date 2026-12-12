# Çocuğuna bağırdın mı? Onarmak mümkün (Ebeveynin kendisi). Çizgi stili, kütüphane.
from motor import Karakter as K, Plan

SALON, COCUK, MUTFAK, GECE = 'salon.jpg', 'cocuk-odasi.jpg', 'mutfak.jpg', 'gece-odasi.jpg'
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
    # 0) Kanca: mutfakta kız üzgün, titriyor (az önce bağırılmış).
    P.append(Plan(c[0], c[1], MUTFAK, [(0, 1700, 1250, 1.4), (c[1], 1700, 1260, 1.48)],
                  karakterler=[k('okuloncesi', 'uzgun', 1700, y=MY, hareket='titre')]))
    # 1) Akşam suçluluk: gece odasında anne düşünceli, yakın.
    P.append(Plan(c[1], c[2], GECE, [(c[1], CX, 1110, 1.45), (c[2], CX, 1100, 1.54)],
                  karakterler=[k('anne', 'dusunceli', CX)]))
    # 2) Hiç bağırmamış anne baba yok: salonda anne ve baba.
    P.append(Plan(c[2], c[3], SALON, [(c[2], CX - 60, 1180, 1.08), (c[3], CX + 20, 1180, 1.14)],
                  karakterler=[k('anne', 'dusunceli', CX - 270), k('baba', 'dur', CX + 250)]))
    # 3) Kopmalar olağan, asıl önemli olan onarmak: anne diz çöker, kız üzgün.
    P.append(Plan(c[3], c[4], SALON, [(c[3], CX, 1300, 1.14), (c[4], CX, 1310, 1.22)],
                  karakterler=[k('anne', 'cokme', CX - 220), k('okuloncesi', 'uzgun', CX + 200)]))
    # 4) Bağ güçlenir: çocuk odası, kız artık sakin.
    P.append(Plan(c[4], c[5], COCUK, [(c[4], CX + 60, 1320, 1.18), (c[5], CX - 40, 1320, 1.22)],
                  karakterler=[k('anne', 'cokme', CX - 220), k('okuloncesi', 'dur', CX + 200)]))
    # 5) Mükemmel olmak zorunda değilsin: mutfakta anne anlatıyor.
    P.append(Plan(c[5], c[6], MUTFAK, [(c[5], 1700, 1180, 1.32), (c[6], 1700, 1170, 1.42)],
                  karakterler=[k('anne', 'konus', 1700, y=MY)]))
    # 6) İpucu 1: önce sen sakinleş. Salonda anne tek başına, nefes alıyor.
    P.append(Plan(c[6], c[7], SALON, [(c[6], CX - 120, 1150, 1.36), (c[7], CX + 40, 1150, 1.44)],
                  karakterler=[k('anne', 'dusunceli', CX - 40)]))
    # 7) İpucu 2: bahanesiz özür. Çocuk odası, anne diz çökmüş, kız üzgün.
    P.append(Plan(c[7], c[8], COCUK, [(c[7], CX, 1300, 1.12), (c[8], CX, 1310, 1.2)],
                  karakterler=[k('anne', 'cokme', CX - 230), k('okuloncesi', 'uzgun', CX + 200)]))
    # 8) İpucu 3: ne hissettiğini anlat. Kız dinliyor.
    P.append(Plan(c[8], c[9], COCUK, [(c[8], CX + 60, 1320, 1.2), (c[9], CX - 40, 1320, 1.2)],
                  karakterler=[k('anne', 'cokme', CX - 230), k('okuloncesi', 'dur', CX + 200)]))
    # 9) Sarıl, sevdiğini söyle: gece odası.
    P.append(Plan(c[9], c[10], GECE, [(c[9], CX, 1300, 1.12), (c[10], CX, 1310, 1.2)],
                  karakterler=[k('anne', 'cokme', CX - 190), k('okuloncesi', 'dur', CX + 160)]))
    # 10) Düzeltmeyi senden öğrenir: kız yakın.
    P.append(Plan(c[10], c[11], GECE, [(c[10], CX, 1280, 1.5), (c[11], CX, 1300, 1.58)],
                  karakterler=[k('okuloncesi', 'dur', CX)]))
    # 11) Öfken sık sık taşıyorsa destek al: salonda anne ve baba.
    P.append(Plan(c[11], c[12], SALON, [(c[11], CX - 20, 1130, 1.06), (c[12], CX - 20, 1120, 1.1)],
                  karakterler=[k('anne', 'konus', CX - 240), k('baba', 'dur', CX + 240)]))
    # 12) Gönder: kancadaki kadraja dön, anne diz çökmüş, kız sakin.
    P.append(Plan(c[12], c[13], MUTFAK, [(c[12], 1700, 1230, 1.1), (c[13], 1700, 1180, 1.28)],
                  karakterler=[k('anne', 'cokme', 1700 - 240, y=MY), k('okuloncesi', 'dur', 1700 + 220, y=MY)]))

    cues = [{'t': round(t, 3), 'type': 'whoosh'} for t in c[1:-1]]
    return {
        'planlar': P,
        'sure': son,
        'kapak': {'ust': 'bugün çocuğuna', 'dev': 'bağırdın', 'alt': 'mı?', 'until': c[1] - .05, 'y': .2},
        'kartlar': [(W('hiç') - .1, c[3] - .05, 'Yalnız değilsin', 'her anne baba bazen bağırır', .15),
                    (W('asıl') - .1, c[5] - .05, 'Asıl önemli olan', 'sonrasında onarmak', .2),
                    (W('mükemmel') - .05, c[6] - .05, 'Mükemmel ebeveyn yok', 'onarmayı bilmen yeter', .42),
                    (c[6] + .05, c[7] - .05, '1. Önce sen sakinleş', 'nefes al, gerekirse kısa bir ara ver', .42),
                    (c[7] + .05, c[8] - .05, '2. Bahanesiz özür dile', '"Bağırdığım için özür dilerim."', .2),
                    (c[8] + .05, c[9] - .05, '3. Ne hissettiğini anlat', 've bir dahaki sefere ne yapacağını', .2),
                    (c[9] + .05, c[10] - .05, 'Sonra sarıl', 'onu her zaman sevdiğini söyle', .2),
                    (c[10] + .05, c[11] - .05, 'Kaynak', 'Harvard, Mount Sinai, Child Mind', .2),
                    (c[11] + .05, c[12] - .05, 'Öfken sık sık taşıyorsa', 'bir uzmandan destek al', .2),
                    (c[12] + .05, son, 'Bir tanıdığına gönder', 'o da bilsin', .2)],
        'altyazi_y': .8,
        'cues': cues,
    }
