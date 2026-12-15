# İki yaşında hâlâ az mı konuşuyor? (Salı: Bu normal mi?, 1-3 yaş). Çizgi stili, kütüphane.
from motor import Karakter as K, Plan

MUTFAK, COCUK, SALON = 'mutfak.jpg', 'cocuk-odasi.jpg', 'salon.jpg'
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

    def ikili(i, bg, anne_poz, cam=None, cocuk='dur', ax=-200, cx2=200):
        ayakta = anne_poz != 'cokme'
        if cam is None:
            cam = ([(c[i], CX - 120, 1150, 1.06), (c[i + 1], CX - 80, 1150, 1.1)] if ayakta else
                   [(c[i], CX - 40, 1330, 1.14), (c[i + 1], CX + 40, 1340, 1.22)])
        if not ayakta:
            ax, cx2 = -220, 200
        return Plan(c[i], c[i + 1], bg, cam, karakterler=[k('anne', anne_poz, CX + ax), k('yurumeye', cocuk, CX + cx2)])

    P = []
    # 0) Kanca: çocuk odasında tek başına küçük çocuk.
    P.append(Plan(c[0], c[1], COCUK, [(0, CX, 1250, 1.4), (c[1], CX, 1260, 1.5)],
                  karakterler=[k('yurumeye', 'dur', CX)]))
    # 1) İki kelimeyi birleştirir, "su ver": mutfakta anne anlatıyor.
    P.append(ikili(1, MUTFAK, 'konus'))
    # 2) Her çocuk kendi hızında: çocuk yakın.
    P.append(Plan(c[2], c[3], COCUK, [(c[2], CX + 80, 1320, 1.3), (c[3], CX - 20, 1330, 1.38)],
                  karakterler=[k('yurumeye', 'dur', CX)]))
    # 3) Beş çocuktan biri geç başlar: anne düşünceli.
    P.append(ikili(3, MUTFAK, 'dusunceli'))
    # 4) Söylediklerini anlıyor mu: anne çökmüş.
    P.append(ikili(4, COCUK, 'cokme'))
    # 5) "Ayakkabını getir": anne ayakta anlatıyor.
    P.append(ikili(5, COCUK, 'konus'))
    # 6) Küçük destekle düzelir: salonda anne ayakta.
    P.append(ikili(6, SALON, 'dur'))
    # 7) İpucu 1: yemekte anlat.
    P.append(ikili(7, MUTFAK, 'konus'))
    # 8) İpucu 2: düzeltme, tekrar et.
    P.append(ikili(8, COCUK, 'cokme'))
    # 9) İpucu 3: seçenek sun.
    P.append(ikili(9, MUTFAK, 'cokme'))
    # 10) Arkadaki televizyonu kapat (kaynak kartı).
    P.append(ikili(10, SALON, 'dur'))
    # 11) Ne zaman bekleme.
    P.append(ikili(11, SALON, 'dusunceli'))
    # 12) Doktor.
    P.append(ikili(12, SALON, 'konus'))
    # 13) Gönder: kancadaki çocuk odası kadrajına dön, anne yanında.
    P.append(Plan(c[13], c[14], COCUK, [(c[13], CX, 1300, 1.14), (c[14], CX, 1320, 1.3)],
                  karakterler=[k('anne', 'cokme', CX - 220), k('yurumeye', 'dur', CX + 200)]))

    cues = [{'t': round(t, 3), 'type': 'whoosh'} for t in c[1:-1]]
    return {
        'planlar': P,
        'sure': son,
        'kapak': {'ust': 'iki yaşında', 'dev': 'az mı', 'alt': 'konuşuyor?', 'until': c[1] - .3, 'y': .2},
        'kartlar': [(W('su') - .1, c[2] - .05, 'İki yaşında çoğu çocuk', 'iki kelimeyi birleştirir', .42),
                    (c[3] + .05, c[4] - .05, '5 çocuktan 1\'i', 'daha geç konuşmaya başlar', .42),
                    (c[4] + .05, c[5] - .05, 'Şuna da bak', 'söylediklerini anlıyor mu?', .2),
                    (c[5] + .05, c[6] - .05, '"Ayakkabını getir"', 'göstermeden anlıyor mu?', .42),
                    (c[7] + .05, c[8] - .05, '1. Yaptığını anlat', 'kısa cümlelerle', .42),
                    (c[8] + .05, c[9] - .05, '2. Düzeltme, tekrarla', 'doğrusunu sevgiyle söyle', .2),
                    (c[9] + .05, c[10] - .05, '3. Seçenek sun', '"Elma mı, muz mu?"', .2),
                    (c[10] + .05, c[11] - .05, 'Kaynak', 'AAP, CDC, NHS, Mayo Clinic', .42),
                    (c[11] + .05, W('ya') - .05, 'Bekleme, danış', 'hiç anlaşılmıyorsa', .42),
                    (W('ya') - .05, c[12] - .05, 'Bekleme, danış', 'kelime kaybediyorsa', .42),
                    (c[12] + .05, c[13] - .05, 'Endişen varsa', 'çocuk doktoruna danış', .42),
                    (c[13] + .05, son, 'Bir tanıdığına gönder', 'o da bilsin', .2)],
        'altyazi_y': .8,
        'cues': cues,
    }
