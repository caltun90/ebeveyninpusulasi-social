# Kardeş gelince büyüğü bebekleşti mi? (Perşembe: Çocuğun aslında şunu demek istiyor, 3-6 yaş). Çizgi stili, kütüphane.
from motor import Karakter as K, Plan

SALON, COCUK, MUTFAK, YEMEK = 'salon.jpg', 'cocuk-odasi.jpg', 'mutfak.jpg', 'yemek-odasi.jpg'
GECE, BEBEK_ODASI = 'gece-odasi.jpg', 'bebek-odasi.jpg'
YER = 1720
CX = 1720


def kur(s):
    W = s.W
    L = [ln['start'] for ln in s.lines]
    son = s.dur + .45
    c = [0.0] + [l - .05 for l in L[1:]] + [son]

    H = {'anne': {'cokme': 760, 'konus': 1120, 'dur': 1120, 'dusunceli': 1120, 'kucak': 1120},
         'baba': {'cokme': 780, 'dur': 1150},
         'bebek': {'otur': 430, 'gul': 450, 'agla': 470},
         'okuloncesi': {'dur': 640, 'uzgun': 640}}

    def k(ad, poz, x, y=YER, **kw):
        p = poz if isinstance(poz, str) else poz[0][1]
        return K(ad, poz, x=x, y=y, h=kw.pop('h', H[ad][p]), **kw)

    P = []
    # 0) Kanca: çocuk odasında büyük kız üzgün, tek başına; kapak yazısı.
    P.append(Plan(c[0], c[1], COCUK, [(0, CX, 1250, 1.4), (c[1], CX, 1260, 1.48)],
                  karakterler=[k('okuloncesi', 'uzgun', CX, hareket='titre')]))
    # 1) Altına kaçırıyor, bebek gibi konuşuyor, gece uyanıyor: gece odası, kız üzgün.
    P.append(Plan(c[1], c[2], GECE, [(c[1], CX - 80, 1280, 1.45), (c[2], CX + 60, 1290, 1.5)],
                  karakterler=[k('okuloncesi', 'uzgun', CX)]))
    # 2) Çok yaygın ve geçici: salonda anne ve kız.
    P.append(Plan(c[2], c[3], SALON, [(c[2], CX, 1150, 1.06), (c[3], CX, 1150, 1.1)],
                  karakterler=[k('anne', 'dur', CX - 200), k('okuloncesi', 'dur', CX + 200)]))
    # 3) "Beni hâlâ seviyor musun?": anne bebeği kucakta tutuyor, büyük kız üzgün bakıyor.
    P.append(Plan(c[3], c[4], SALON, [(c[3], CX, 1000, 1.08), (c[4], CX, 1000, 1.12)],
                  karakterler=[k('anne', 'kucak', CX - 220), k('okuloncesi', 'uzgun', CX + 230)]))
    # 4) Bebek gibi davranınca ilgi: bebek odasında bebek ve büyük kız.
    P.append(Plan(c[4], c[5], BEBEK_ODASI, [(c[4], CX, 1330, 1.3), (c[5], CX, 1340, 1.38)],
                  karakterler=[k('bebek', 'gul', CX - 120), k('okuloncesi', 'dur', CX + 180)]))
    # 5) Yaramazlık değil, ihtiyaç: kız yakın.
    P.append(Plan(c[5], c[6], COCUK, [(c[5], CX - 60, 1280, 1.5), (c[6], CX + 40, 1300, 1.58)],
                  karakterler=[k('okuloncesi', 'uzgun', CX)]))
    # 6) "Büyüdün artık" yerine şunu dene: mutfakta anne anlatıyor.
    P.append(Plan(c[6], c[7], MUTFAK, [(c[6], 1700, 1180, 1.3), (c[7], 1700, 1170, 1.4)],
                  karakterler=[k('anne', 'konus', 1700, y=1760)]))
    # 7) İpucu 1: ona özel zaman. Yemek odasında anne diz çökmüş, kız yanında.
    P.append(Plan(c[7], c[8], YEMEK, [(c[7], CX, 1300, 1.12), (c[8], CX, 1310, 1.2)],
                  karakterler=[k('anne', 'cokme', CX - 220), k('okuloncesi', 'dur', CX + 200)]))
    # 8) İpucu 2: duygusunu adlandır. Çocuk odası, anne diz çökmüş, kız üzgün.
    P.append(Plan(c[8], c[9], COCUK, [(c[8], CX + 60, 1320, 1.14), (c[9], CX - 40, 1320, 1.2)],
                  karakterler=[k('anne', 'cokme', CX - 230), k('okuloncesi', 'uzgun', CX + 200)]))
    # 9) İpucu 3: bebeğin bakımına yardım. Bebek odası, anne bebek kucakta, kız yanında.
    P.append(Plan(c[9], c[10], BEBEK_ODASI, [(c[9], CX, 1000, 1.08), (c[10], CX, 1000, 1.12)],
                  karakterler=[k('anne', 'kucak', CX - 220), k('okuloncesi', 'dur', CX + 230)]))
    # 10) Büyük davrandığında fark et, söyle: salonda baba diz çökmüş.
    P.append(Plan(c[10], c[11], SALON, [(c[10], CX, 1300, 1.12), (c[11], CX, 1310, 1.2)],
                  karakterler=[k('baba', 'cokme', CX - 230), k('okuloncesi', 'dur', CX + 220)]))
    # 11) Sevilmiş hissettikçe döner: gece odası, anne ve kız.
    P.append(Plan(c[11], c[12], GECE, [(c[11], CX, 1300, 1.12), (c[12], CX, 1310, 1.2)],
                  karakterler=[k('anne', 'cokme', CX - 200), k('okuloncesi', 'dur', CX + 170)]))
    # 12) Endişen varsa doktora danış: salonda anne anlatıyor.
    P.append(Plan(c[12], c[13], SALON, [(c[12], CX, 1150, 1.06), (c[13], CX, 1150, 1.1)],
                  karakterler=[k('anne', 'konus', CX - 200), k('okuloncesi', 'dur', CX + 200)]))
    # 13) Gönder: kancadaki kadraja dön, kız artık rahat.
    P.append(Plan(c[13], c[14], COCUK, [(c[13], CX, 1150, 1.1), (c[14], CX, 1250, 1.4)],
                  karakterler=[k('okuloncesi', 'dur', CX)]))

    def kt(i, bas, alt, y):
        return (c[i] + .1, c[i + 1] - .05, bas, alt, y)

    cues = [{'t': round(t, 3), 'type': 'whoosh'} for t in c[1:-1]]
    return {
        'planlar': P,
        'sure': son,
        'kapak': {'ust': 'kardeş gelince', 'dev': 'bebekleşti', 'alt': 'büyük çocuk mu?', 'until': c[1] - .05, 'y': .2},
        'kartlar': [kt(1, 'Geri adımlar', 'altına kaçırma, bebek gibi konuşma', .2),
                    kt(2, 'Çok yaygın', 've geçici', .42),
                    kt(3, 'Asıl soru', '"beni hâlâ seviyor musun?"', .2),
                    kt(4, 'Bebek gibi = ilgi', 'öyle hissediyor', .2),
                    kt(5, 'Yaramazlık değil', 'bir ihtiyaç', .2),
                    kt(6, '"Büyüdün artık" yerine', 'şunu dene', .42),
                    kt(7, '1. Ona özel zaman', 'her gün birkaç dakika', .2),
                    kt(8, '2. Duygusunu adlandır', '"bazen kıskanıyorsun, değil mi?"', .2),
                    kt(9, '3. Yardıma davet et', 'ama zorlama', .2),
                    kt(10, 'Fark et, söyle', 'büyük gibi davrandığında', .2),
                    kt(11, 'Kaynak', 'AAP, UNICEF, Zero to Three', .2),
                    kt(12, 'Endişen varsa', 'çocuk doktoruna danış', .42),
                    (c[13] + .1, son, 'Bir tanıdığına gönder', 'o da öğrensin', .2)],
        'altyazi_y': .8,
        'cues': cues,
    }
