# "Senden nefret ediyorum" ne demek? (3-6 yaş, Çocuğun aslında şunu demek istiyor). Çizgi stili, kütüphane.
from motor import Karakter as K, Plan

SALON, COCUK, MUTFAK, YEMEK = 'salon.jpg', 'cocuk-odasi.jpg', 'mutfak.jpg', 'yemek-odasi.jpg'
GECE = 'gece-odasi.jpg'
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

    P = []
    # 0) Kanca: akşam yemeği, kız öfkeyle ağlıyor (titrer), anne ayakta.
    P.append(Plan(c[0], c[1], YEMEK, [(0, CX - 40, 1150, 1.3), (c[1], CX - 40, 1150, 1.36)],
                  karakterler=[k('anne', 'dusunceli', CX - 280), k('okuloncesi', 'uzgun', CX + 230, hareket='titre')]))
    # 1) Kalbini kırar: anne düşünceli, yakın.
    P.append(Plan(c[1], c[2], YEMEK, [(c[1], CX - 200, 1110, 1.45), (c[2], CX - 200, 1100, 1.52)],
                  karakterler=[k('anne', 'dusunceli', CX - 200)]))
    # 2) Aslında "çok kızgınım" demek istiyor: çocuk odasında kız, yakın.
    P.append(Plan(c[2], c[3], COCUK, [(c[2], CX, 1280, 1.5), (c[3], CX, 1300, 1.58)],
                  karakterler=[k('okuloncesi', 'uzgun', CX, hareket='titre')]))
    # 3) Kelimeleri henüz yok: kız ayakta, kamera yana kayar.
    P.append(Plan(c[3], c[4], COCUK, [(c[3], CX - 120, 1240, 1.45), (c[4], CX + 60, 1240, 1.5)],
                  karakterler=[k('okuloncesi', 'dur', CX)]))
    # 4) Altında üzüntü, hayal kırıklığı: gece odası, kız üzgün.
    P.append(Plan(c[4], c[5], GECE, [(c[4], CX, 1280, 1.5), (c[5], CX, 1300, 1.58)],
                  karakterler=[k('okuloncesi', 'uzgun', CX)]))
    # 5) "Ayıp" demek yerine şunu dene: mutfakta anne anlatıyor.
    P.append(Plan(c[5], c[6], MUTFAK, [(c[5], 1700, 1180, 1.3), (c[6], 1700, 1170, 1.4)],
                  karakterler=[k('anne', 'konus', 1700, y=1760)]))
    # 6) İpucu 1: nefes al, sakin kal. Salonda anne ayakta, kız üzgün.
    P.append(Plan(c[6], c[7], SALON, [(c[6], CX - 40, 1250, 1.08), (c[7], CX - 40, 1260, 1.14)],
                  karakterler=[k('anne', 'dur', CX - 260), k('okuloncesi', 'uzgun', CX + 230)]))
    # 7) İpucu 2: duygusunu adlandır. Anne diz çöker.
    P.append(Plan(c[7], c[8], COCUK, [(c[7], CX, 1300, 1.12), (c[8], CX, 1310, 1.2)],
                  karakterler=[k('anne', 'cokme', CX - 230), k('okuloncesi', 'uzgun', CX + 200)]))
    # 8) İpucu 3: duyguya izin, davranışa sınır.
    P.append(Plan(c[8], c[9], COCUK, [(c[8], CX + 60, 1320, 1.2), (c[9], CX - 40, 1320, 1.2)],
                  karakterler=[k('anne', 'cokme', CX - 230), k('okuloncesi', 'dur', CX + 200)]))
    # 9) "Kızgın olabilirsin, ama vurmak yok": yemek odasında baba diz çökmüş.
    P.append(Plan(c[9], c[10], YEMEK, [(c[9], CX, 1300, 1.12), (c[10], CX, 1310, 1.2)],
                  karakterler=[k('baba', 'cokme', CX - 230), k('okuloncesi', 'uzgun', CX + 220)]))
    # 10) Sakinleşince sarıl, konuş: gece odası, anne diz çökmüş, kız sakin.
    P.append(Plan(c[10], c[11], GECE, [(c[10], CX, 1300, 1.12), (c[11], CX, 1310, 1.2)],
                  karakterler=[k('anne', 'cokme', CX - 200), k('okuloncesi', 'dur', CX + 170)]))
    # 11) Kelimelerle anlatmayı öğrenir: kız yakın, gülümsüyor.
    P.append(Plan(c[11], c[12], GECE, [(c[11], CX, 1280, 1.5), (c[12], CX, 1300, 1.58)],
                  karakterler=[k('okuloncesi', 'dur', CX)]))
    # 12) Endişen varsa doktora danış: salonda anne anlatıyor.
    P.append(Plan(c[12], c[13], SALON, [(c[12], CX - 150, 1130, 1.1), (c[13], CX - 150, 1120, 1.16)],
                  karakterler=[k('anne', 'konus', CX - 300), k('okuloncesi', 'dur', CX + 200)]))
    # 13) Gönder: kancadaki kadraja dön, kız artık sakin.
    P.append(Plan(c[13], c[14], YEMEK, [(c[13], CX - 40, 1230, 1.1), (c[14], CX - 40, 1150, 1.3)],
                  karakterler=[k('anne', 'dur', CX - 280), k('okuloncesi', 'dur', CX + 230)]))

    cues = [{'t': round(t, 3), 'type': 'whoosh'} for t in c[1:-1]]
    return {
        'planlar': P,
        'sure': son,
        'kapak': {'ust': '"senden', 'dev': 'nefret', 'alt': 'ediyorum" ne demek?', 'until': W('bu') - .1, 'y': .36},
        'kartlar': [(W('aslında') - .1, c[3] - .05, '"Çok kızgınım"', 'aslında bunu demek istiyor', .2),
                    (W('kelimeleri') - .2, c[4] - .05, 'Kelimeleri henüz yok', 'öfke büyük, kelimeler az', .2),
                    (W('üzüntü') - .2, c[5] - .05, 'Altında ne var?', 'üzüntü, hayal kırıklığı, dışlanmışlık', .2),
                    (W('azarlamak') - .1, c[6] - .05, '"Ayıp!" yerine', 'şunu dene', .42),
                    (W('bir', 2) - .05, c[7] - .05, '1. Önce sen sakin kal', 'derin bir nefes al', .42),
                    (W('iki') - .05, c[8] - .05, '2. Duygusunu adlandır', '"Bana çok kızdın, değil mi?"', .42),
                    (W('üç') - .05, c[10] - .05, '3. Davranışa sınır koy', 'duyguya izin ver, vurmaya değil', .42),
                    (W('sakinleşince') - .05, c[11] - .05, 'Sakinleşince konuş', 'önce sarıl', .42),
                    (W('böylece') - .05, c[12] - .05, 'Kaynak', 'CDC, Raising Children, MSU', .2),
                    (W('endişen') - .05, c[13] - .05, 'Endişen varsa', 'çocuk doktoruna danış', .42),
                    (W('bunu') - .05, son, 'Bir tanıdığına gönder', 'işine yarasın', .42)],
        'altyazi_y': .8,
        'cues': cues,
    }
