# "Çok zekisin" demek ters tepebilir (Bunu bilmiyordum). Çizgi stili, kütüphane.
from motor import Karakter as K, Plan

SALON, COCUK, YEMEK, SINIF, PARK = 'salon.jpg', 'cocuk-odasi.jpg', 'yemek-odasi.jpg', 'sinif.jpg', 'park.jpg'
YER = 1720
CX = 1720


def kur(s):
    W = s.W
    L = [ln['start'] for ln in s.lines]
    son = s.dur + .45
    c = [0.0] + [l - .05 for l in L[1:]] + [son]

    H = {'anne': {'cokme': 760, 'konus': 1120, 'dur': 1120},
         'baba': {'cokme': 780, 'dur': 1150},
         'okul': {'dur': 880, 'uzgun': 860},
         'yurumeye': {'dur': 560}}

    def k(ad, poz, x, y=YER, **kw):
        p = poz if isinstance(poz, str) else poz[0][1]
        return K(ad, poz, x=x, y=y, h=kw.pop('h', H[ad][p]), **kw)

    SY = 1800  # sınıf zemini
    P = []
    # 0) Kanca: salonda oğlan, tek ve yakın.
    P.append(Plan(c[0], c[1], SALON, [(0, CX, 1030, 1.35), (c[1], CX, 1040, 1.42)],
                  karakterler=[k('okul', 'dur', CX)]))
    # 1) Stanford deneyi: sınıfta oğlan.
    P.append(Plan(c[1], c[2], SINIF, [(c[1], CX - 100, 1250, 1.35), (c[2], CX + 60, 1250, 1.42)],
                  karakterler=[k('okul', 'dur', CX, y=SY)]))
    # 2) Bir gruba "zekisin", diğerine "çalıştın": sınıfta anne anlatıyor, oğlan dinliyor.
    P.append(Plan(c[2], c[3], SINIF, [(c[2], CX, 1150, 1.06), (c[3], CX, 1150, 1.1)],
                  karakterler=[k('anne', 'konus', CX - 200, y=SY), k('okul', 'dur', CX + 200, y=SY)]))
    # 3) Kolay mı zor mu: oğlan yakın.
    P.append(Plan(c[3], c[4], SINIF, [(c[3], CX + 80, 1240, 1.45), (c[4], CX + 80, 1250, 1.52)],
                  karakterler=[k('okul', 'dur', CX + 80, y=SY)]))
    # 4) Çoğu kolayı seçti, etiketten korktu: çocuk odasında oğlan.
    P.append(Plan(c[4], c[5], COCUK, [(c[4], CX, 1200, 1.35), (c[5], CX, 1210, 1.42)],
                  karakterler=[k('okul', 'dur', CX)]))
    # 5) Zorlaşınca keyif kaçtı: sınıfta oğlan elleri başında.
    P.append(Plan(c[5], c[6], SINIF, [(c[5], CX - 60, 1200, 1.4), (c[6], CX - 60, 1210, 1.47)],
                  karakterler=[k('okul', 'uzgun', CX - 60, y=SY, hareket='titre')]))
    # 6) Yüzde kırkı puanını yüksek söyledi: çocuk odasında oğlan üzgün.
    P.append(Plan(c[6], c[7], COCUK, [(c[6], CX + 60, 1090, 1.4), (c[7], CX + 60, 1100, 1.47)],
                  karakterler=[k('okul', 'uzgun', CX + 60)]))
    # 7) "Çalıştın" denenler zoru seçti: sınıfta oğlan dimdik.
    P.append(Plan(c[7], c[8], SINIF, [(c[7], CX + 120, 1250, 1.35), (c[8], CX + 120, 1250, 1.42)],
                  karakterler=[k('okul', 'dur', CX + 120, y=SY)]))
    # 8) Küçükken çabası övülen çocuklar: parkta anne diz çökmüş, küçük oğlan.
    P.append(Plan(c[8], c[9], PARK, [(c[8], CX, 1300, 1.12), (c[9], CX, 1310, 1.2)],
                  karakterler=[k('anne', 'cokme', CX - 230), k('yurumeye', 'dur', CX + 190)]))
    # 9) İpucu 1: çabayı öv. Salonda anne diz çökmüş, oğlan.
    P.append(Plan(c[9], c[10], SALON, [(c[9], CX, 1320, 1.12), (c[10], CX, 1330, 1.2)],
                  karakterler=[k('anne', 'cokme', CX - 220), k('okul', 'dur', CX + 200)]))
    # 10) İpucu 2: somut ol. Çocuk odasında baba diz çökmüş.
    P.append(Plan(c[10], c[11], COCUK, [(c[10], CX, 1320, 1.12), (c[11], CX, 1330, 1.2)],
                  karakterler=[k('baba', 'cokme', CX - 230), k('okul', 'dur', CX + 200)]))
    # 11) İpucu 3: yolunu öv. Yemek odasında anne ve oğlan.
    P.append(Plan(c[11], c[12], YEMEK, [(c[11], CX - 40, 1000, 1.08), (c[12], CX - 40, 1000, 1.1)],
                  karakterler=[k('anne', 'dur', CX - 260), k('okul', 'dur', CX + 220)]))
    # 12) Övgü azalmasın: salonda baba ve oğlan.
    P.append(Plan(c[12], c[13], SALON, [(c[12], CX, 1000, 1.08), (c[13], CX, 1000, 1.1)],
                  karakterler=[k('baba', 'dur', CX - 250), k('okul', 'dur', CX + 220)]))
    # 13) Gönder: kancadaki kadraja dön.
    P.append(Plan(c[13], c[14], SALON, [(c[13], CX, 1090, 1.42), (c[14], CX, 1080, 1.35)],
                  karakterler=[k('okul', 'dur', CX)]))

    cues = [{'t': round(t, 3), 'type': 'whoosh'} for t in c[1:-1]]
    return {
        'planlar': P,
        'sure': son,
        'kapak': {'ust': '"çok', 'dev': 'zekisin"', 'alt': 'ters tepebilir', 'until': c[1] - .05, 'y': .2},
        'kartlar': [(W('beşinci') - .1, c[2] - .05, 'Stanford deneyi', '5. sınıf öğrencileri', .2),
                    (W('gruba') - .1, c[3] - .05, '"Zekisin" ya da', '"Çalıştın"', .2),
                    (W('seçim') - .1, c[4] - .05, 'Kolay mı, zor mu?', 'seçim çocukta', .2),
                    (W('kolayı') - .1, c[5] - .05, '"Zekisin" denenler', 'çoğu kolayı seçti', .2),
                    (W('zorlaşınca') - .1, c[6] - .05, 'Zorlaşınca', 'keyif ve başarı düştü', .2),
                    (W('kırkı') - .1, c[7] - .05, 'Yaklaşık yüzde 40', 'puanını yüksek söyledi', .2),
                    (W('zoru') - .1, c[8] - .05, '"Çalıştın" denenler', 'zoru seçti, vazgeçmedi', .2),
                    (W('küçükken') - .1, c[9] - .05, 'Küçükken çaba övgüsü', 'yıllar sonra zoru seçti', .2),
                    (c[9] + .05, c[10] - .05, '1. Çabayı öv', '"Çok uğraştın, pes etmedin."', .2),
                    (c[10] + .05, c[11] - .05, '2. Somut ol', '"Hikâyeni çok açık anlatmışsın."', .2),
                    (c[11] + .05, c[12] - .05, '3. Yolunu öv', '"Farklı bir yol denedin."', .2),
                    (c[12] + .05, c[13] - .05, 'Kaynak', 'Stanford, APA, Child Development', .2),
                    (c[13] + .05, son, 'Bir tanıdığına gönder', 'o da öğrensin', .2)],
        'altyazi_y': .8,
        'cues': cues,
    }
