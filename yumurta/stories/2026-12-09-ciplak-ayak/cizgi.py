# "Yere basma, üşütürsün" doğru mu? (1-3 yaş, Büyüklerin dediği ve bilim). Çizgi stili, kütüphane.
from motor import Karakter as K, Plan

SALON, COCUK, MUTFAK, BEBEK_ODASI = 'salon.jpg', 'cocuk-odasi.jpg', 'mutfak.jpg', 'bebek-odasi.jpg'
GECE, BANYO, PARK = 'gece-odasi.jpg', 'banyo.jpg', 'park.jpg'
YER = 1720
CX = 1720


def kur(s):
    W = s.W
    L = [ln['start'] for ln in s.lines]
    son = s.dur + .45
    c = [0.0] + [l - .05 for l in L[1:]] + [son]

    H = {'anne': {'cokme': 760, 'kucak': 1120, 'konus': 1120, 'dur': 1120, 'dusunceli': 1120},
         'anneanne': {'dur': 1080, 'konus': 1080},
         'bebek': {'otur': 430, 'gul': 450, 'agla': 470, 'emekle': 300},
         'yurumeye': {'dur': 540, 'ofke': 540},
         'okuloncesi': {'dur': 640, 'uzgun': 640}}

    def k(ad, poz, x, y=YER, **kw):
        p = poz if isinstance(poz, str) else poz[0][1]
        return K(ad, poz, x=x, y=y, h=kw.pop('h', H[ad][p]), **kw)

    P = []
    # 0) Kanca: anneanne parmağı havada, yanında yalınayak yürümeye başlayan çocuk.
    P.append(Plan(c[0], c[1], SALON, [(0, CX - 60, 1180, 1.3), (c[1], CX - 50, 1190, 1.36)],
                  karakterler=[k('anneanne', 'konus', CX - 300), k('yurumeye', 'dur', CX + 220)]))
    # 1) Büyüklerimiz sevgiden söylüyor: anneanne gülümser, anne yanında.
    P.append(Plan(c[1], c[2], SALON, [(c[1], CX - 40, 1250, 1.05), (c[2], CX - 40, 1260, 1.0)],
                  karakterler=[k('anneanne', 'dur', CX - 230), k('yurumeye', 'dur', CX + 250)]))
    # 2) Nezleyi virüsler yapar: çocuk odasında çocuk, yakın.
    P.append(Plan(c[2], c[3], COCUK, [(c[2], CX, 1480, 1.5), (c[3], CX, 1490, 1.6)],
                  karakterler=[k('yurumeye', 'dur', CX)]))
    # 3) Öksürük, hapşırık ve eller: kreş arkadaşı üzgün, yanında çocuk.
    P.append(Plan(c[3], c[4], COCUK, [(c[3], CX, 1420, 1.15), (c[4], CX, 1430, 1.1)],
                  karakterler=[k('okuloncesi', 'uzgun', CX - 200), k('yurumeye', 'dur', CX + 200)]))
    # 4) Asıl mesele eller: mutfakta anne anlatıyor.
    P.append(Plan(c[4], c[5], MUTFAK, [(c[4], 1700, 1180, 1.3), (c[5], 1700, 1170, 1.4)],
                  karakterler=[k('anne', 'konus', 1700, y=1760)]))
    # 5) Çıplak ayak yürümeyi öğrenen çocuğa iyi gelir: çocuk odada yürür.
    P.append(Plan(c[5], c[6], COCUK, [(c[5], CX - 120, 1430, 1.4), (c[6], CX + 120, 1430, 1.4)],
                  karakterler=[k('yurumeye', 'dur', 0, yol=[(c[5], CX - 330, YER), (c[6] - .2, CX + 300, YER)], hop=14)]))
    # 6) Ayak ve parmaklar gelişir: bebek emekliyor.
    P.append(Plan(c[6], c[7], BEBEK_ODASI, [(c[6], CX, 1460, 1.45), (c[7], CX + 120, 1460, 1.45)],
                  karakterler=[K('bebek', 'emekle', 0, 0, 300, yol=[(c[6], CX - 250, YER), (c[7], CX + 250, YER)])]))
    # 7) Evde ayakkabı gerekmez: salonda anne diz çökmüş, çocuk karşısında.
    P.append(Plan(c[7], c[8], SALON, [(c[7], CX - 20, 1250, 1.05), (c[8], CX - 20, 1270, 1.1)],
                  karakterler=[k('anne', 'cokme', CX - 200), k('yurumeye', 'dur', CX + 250)]))
    # 8) Peki evde ne yapabilirsin?
    P.append(Plan(c[8], c[9], MUTFAK, [(c[8], 1700, 1250, 1.2), (c[9], 1700, 1220, 1.3)],
                  karakterler=[k('anne', 'dusunceli', 1700, y=1760)]))
    # 9) İpucu 1: çocuk odasında çıplak ayak serbest.
    P.append(Plan(c[9], c[10], COCUK, [(c[9], CX - 20, 1250, 1.05), (c[10], CX - 20, 1270, 1.1)],
                  karakterler=[k('anne', 'cokme', CX - 200), k('yurumeye', 'dur', 0, yol=[(c[9], CX + 600, YER), (W('izin'), CX + 250, YER)], hop=12)]))
    # 10) İpucu 2: gece, çorap.
    P.append(Plan(c[10], c[11], GECE, [(c[10], CX - 20, 1250, 1.05), (c[11], CX - 20, 1260, 1.1)],
                  karakterler=[k('anne', 'cokme', CX - 200), k('yurumeye', 'dur', CX + 250)]))
    # 11) İpucu 3: banyoda el yıkama.
    P.append(Plan(c[11], c[12], BANYO, [(c[11], CX - 100, 1300, 1.0), (c[12], CX - 100, 1310, 1.05)],
                  karakterler=[k('anne', 'dur', CX - 250), k('yurumeye', 'dur', CX + 230)]))
    # 12) Dışarıda ayakkabı korur: parkta.
    P.append(Plan(c[12], c[13], PARK, [(c[12], CX - 100, 1220, 1.05), (c[13], CX - 100, 1240, 1.0)],
                  karakterler=[k('anne', 'dur', CX - 250), k('yurumeye', 'dur', CX + 230)]))
    # 13) Endişen varsa doktora danış: anne salonda anlatıyor.
    P.append(Plan(c[13], c[14], SALON, [(c[13], CX - 150, 1130, 1.1), (c[14], CX - 150, 1120, 1.16)],
                  karakterler=[k('anne', 'konus', CX - 300), k('yurumeye', 'dur', CX + 200)]))
    # 14) Gönder: kancadaki kadraja dön.
    P.append(Plan(c[14], c[15], SALON, [(c[14], CX, 1250, 1.1), (c[15], CX - 60, 1180, 1.3)],
                  karakterler=[k('anneanne', 'konus', CX - 300), k('yurumeye', 'dur', CX + 220)]))

    cues = [{'t': round(t, 3), 'type': 'whoosh'} for t in c[1:-1]]
    return {
        'planlar': P,
        'sure': son,
        'kapak': {'ust': '"yere basma', 'dev': 'üşütürsün"', 'alt': 'doğru mu?', 'until': W('büyüklerimiz') - .1, 'y': .36},
        'kartlar': [(W('nezleyi') - .1, c[3] - .05, 'Nezleyi virüs yapar', 'soğuk zemin değil', .42),
                    (W('virüs') - .1, c[4] - .05, 'Nasıl bulaşır?', 'öksürük, hapşırık, eller', .42),
                    (W('mesele') - .2, c[5] - .05, 'Asıl mesele: eller', 'ayaklar değil', .42),
                    (W('parmaklar') - .2, c[8] - .05, 'Çıplak ayak iyi gelir', 'ayak ve parmaklar rahat gelişir', .42),
                    (W('bir') - .05, c[10] - .05, '1. Çıplak ayak serbest', 'temiz, güvenli zeminde', .42),
                    (W('iki') - .05, c[11] - .05, '2. Üşürse kaymaz çorap', 'buz gibi ayaklara', .42),
                    (W('üç') - .05, c[12] - .05, '3. Elleri sabunla yıka', 'mikrobu asıl bu durdurur', .42),
                    (W('dışarıda') - .05, c[13] - .05, 'Kaynak', 'NHS, AAP, MedlinePlus', .42),
                    (W('endişen') - .05, c[14] - .05, 'Endişen varsa', 'çocuk doktoruna danış', .42),
                    (W('bunu', 2) - .05, son, 'Bir tanıdığına gönder', 'o da bilsin', .42)],
        'altyazi_y': .8,
        'cues': cues,
    }
