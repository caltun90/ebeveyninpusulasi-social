# Babanın oyunu çocuğa ne kazandırır? (Ebeveynin kendisi). Çizgi stili, kütüphane.
# ef_nota: şarkı söylerken yükselen nota işaretleri (kodla çizilir, kalın kahve kontür).
import math
import numpy as np
import cv2
from motor import Karakter as K, Plan, ef_hiz_cizgileri

SALON, COCUK, MUTFAK, YEMEK, PARK, GECE, BEBEK = ('salon.jpg', 'cocuk-odasi.jpg', 'mutfak.jpg', 'yemek-odasi.jpg',
                                                  'park.jpg', 'gece-odasi.jpg', 'bebek-odasi.jpg')
YER = 1720
CX = 1720
KONTUR = (74, 44, 30)
RENKLER = [(240, 176, 62), (64, 150, 140), (232, 110, 90)]


def _bindir(over, lay, a=1.0):
    """lay katmanını over üstüne koyar (çarpılmamış alfa: solarken kararmaz)."""
    m = lay[..., 3:4].astype(np.float32) / 255 * a
    ba = over[..., 3:4].astype(np.float32) / 255 * (1 - m)
    top = m + ba
    renk = (lay[..., :3] * m + over[..., :3] * ba) / np.maximum(top, 1e-4)
    over[...] = np.concatenate([renk, top * 255], 2).astype(np.uint8)


def ef_nota(over, t, t0, t1, yerler, cam=None, boy=62):
    """Yükselip solan notalar. yerler: dünya (x, y) başlangıç noktaları."""
    if not (t0 <= t < t1): return
    for i, (x, y) in enumerate(yerler):
        u = (t - t0) / 1.5 - i * .3
        if u < 0: continue
        u %= 1.0
        px, py = x + math.sin(u * 6 + i) * 18, y - u * 170
        P = lambda a, b: tuple(int(v) for v in cam(np.array([(px + a * boy, py + b * boy)], np.float32))[0])
        o, b = P(0, 0), P(1, 0)
        r = max(6, int((b[0] - o[0]) * .27)); kal = max(4, int(r * .5))
        lay = np.zeros_like(over); renk = RENKLER[i % 3]
        for genis, c in ((kal + 8, KONTUR), (kal, renk)):
            cv2.line(lay, P(.24, 0), P(.24, -1.05), c + (255,), genis, cv2.LINE_AA)
            cv2.line(lay, P(.24, -1.05), P(.68, -.72), c + (255,), genis, cv2.LINE_AA)
            cv2.ellipse(lay, o, (r + (4 if c is KONTUR else 0), int(r * .75) + (4 if c is KONTUR else 0)), -18, 0, 360, c + (255,), -1, cv2.LINE_AA)
        _bindir(over, lay, min(1, u / .12, (1 - u) / .3))


def kur(s):
    W = s.W
    L = [ln['start'] for ln in s.lines]
    son = s.dur + .45
    c = [0.0] + [l - .05 for l in L[1:]] + [son]
    H = {'anne': {'cokme': 760, 'konus': 1120, 'dur': 1120, 'dusunceli': 1120, 'kucak': 1120},
         'baba': {'cokme': 780, 'dur': 1150},
         'bebek': {'otur': 430, 'gul': 430, 'agla': 430, 'emekle': 300},
         'yurumeye': {'dur': 540, 'ofke': 540}}

    def k(ad, poz, x, y=YER, **kw):
        p = poz if isinstance(poz, str) else poz[0][1]
        return K(ad, poz, x=x, y=y, h=kw.pop('h', H[ad][p]), **kw)

    def zipla(t0, t1, x, y=YER, adim=.42):
        """Yerinde küçük zıplama yolu (hop ile)."""
        n = max(1, int((t1 - t0) / adim))
        return [(t0 + (t1 - t0) * i / n, x, y) for i in range(n + 1)]

    def kos(t0, t1, x0, x1, adim=.3):
        n = max(1, int((t1 - t0) / adim))
        return [(t0 + (t1 - t0) * i / n, x0 + (x1 - x0) * i / n, YER) for i in range(n + 1)]

    P = []
    # 0) Kanca: baba kollarını açmış, bebek sevinçle zıplıyor.
    P.append(Plan(c[0], c[1], SALON, [(0, CX, 1050, 1.16), (c[1], CX, 1060, 1.2)],
                  karakterler=[k('baba', 'cokme', CX - 190),
                               k('bebek', 'gul', CX + 230, hop=70, yol=zipla(0, c[1], CX + 230), z=1)]))
    # 1) İşten yorgun geldin, kapıda oyun bekliyor.
    P.append(Plan(c[1], c[2], MUTFAK, [(c[1], CX, 905, 1.07), (c[2], CX, 905, 1.1)],
                  karakterler=[k('baba', 'dur', CX - 170),
                               k('yurumeye', 'dur', CX + 200, hop=60, yol=zipla(W('kapıda') - .1, c[2], CX + 200), z=1)]))
    # 2) Cambridge, 78 araştırma: bebek ve ufaklık yan yana.
    P.append(Plan(c[2], c[3], COCUK, [(c[2], CX, 1290, 1.22), (c[3], CX, 1300, 1.3)],
                  karakterler=[k('bebek', 'otur', CX - 190), k('yurumeye', 'dur', CX + 190)]))
    # 3) Kendini daha iyi kontrol edebiliyordu: parkta baba ile ufaklık.
    P.append(Plan(c[3], c[4], PARK, [(c[3], CX, 1310, 1.12), (c[4], CX, 1320, 1.18)],
                  karakterler=[k('baba', 'cokme', CX - 220), k('yurumeye', 'dur', CX + 220)]))
    # 4) Hem coşmayı hem durmayı dener: ufaklık zıplar, "durmayı" deyince durur.
    dur = W('durmayı')
    P.append(Plan(c[4], c[5], COCUK, [(c[4], CX, 1250, 1.3), (c[5], CX, 1260, 1.4)],
                  karakterler=[k('yurumeye', 'dur', CX, hop=110, yol=zipla(c[4], dur, CX, adim=.4) + [(c[5], CX, YER)])]))
    # 5) Oyuncak gerekmiyor: baba çağırıyor, bebek emekleyerek gidiyor.
    P.append(Plan(c[5], c[6], SALON, [(c[5], CX, 1310, 1.14), (c[6], CX, 1320, 1.2)],
                  karakterler=[k('baba', 'cokme', CX - 200),
                               k('bebek', 'emekle', CX + 300, flip=True, h=340, yol=[(c[5], CX + 350, YER - 130), (c[6], CX + 250, YER - 130)], z=1)]))
    # 6) Dizinde şarkı: bebek babanın dizinde yavaşça hareket ediyor.
    P.append(Plan(c[6], c[7], BEBEK, [(c[6], CX, 1310, 1.24), (c[7], CX, 1300, 1.32)],
                  karakterler=[k('baba', 'cokme', CX - 60),
                               k('bebek', 'gul', CX + 60, h=350, hop=22, yol=zipla(c[6], c[7], CX + 60, YER - 265, adim=.7), z=1)],
                  efektler=[lambda o, t, cam: ef_nota(o, t, W('şarkı') - .1, c[7], [(CX + 270, 1330), (CX - 290, 1330), (CX + 330, 1420)], cam=cam)]))
    # 7) Kovalamaca: ufaklık önde, baba arkada koşar gibi.
    P.append(Plan(c[7], c[8], SALON, [(c[7], CX - 80, 905, 1.07), (c[8], CX + 80, 905, 1.1)],
                  karakterler=[k('baba', 'dur', CX - 260, hop=30, yol=kos(c[7], c[8], CX - 290, CX - 130)),
                               k('yurumeye', 'dur', CX + 150, hop=55, yol=kos(c[7], c[8], CX + 110, CX + 290, adim=.26), z=1)],
                  efektler=[lambda o, t, cam: ef_hiz_cizgileri(o, t, (CX + 20 + (t - c[7]) / (c[8] - c[7]) * 180, YER - 170), 1, cam=cam)]))
    # 8) Oyunu o yönetsin: ufaklık solda önde, baba dizinin üstünde onu izliyor.
    P.append(Plan(c[8], c[9], COCUK, [(c[8], CX, 1310, 1.14), (c[9], CX, 1320, 1.2)],
                  karakterler=[k('baba', 'cokme', CX - 220),
                               k('yurumeye', 'dur', CX + 220, hop=60, yol=zipla(c[8], c[9], CX + 220), z=1)]))
    # 9) Gülmeyi bırakırsa dur: bebek sevinçten sakin/ağlamaklı hâle geçer.
    P.append(Plan(c[9], c[10], BEBEK, [(c[9], CX, 1370, 1.4), (c[10], CX, 1380, 1.5)],
                  karakterler=[k('bebek', [(c[9], 'gul'), (W('bırakırsa'), 'agla')], CX, h=520)]))
    # 10) Asla sarsma, uyku saatine bırakma: gece odası, bebek annenin kucağında sakin.
    P.append(Plan(c[10], c[11], GECE, [(c[10], CX, 905, 1.08), (c[11], CX, 905, 1.12)],
                  karakterler=[k('anne', 'kucak', CX)]))
    # 11) Annesi de oynayabilir: parkta anne ile ufaklık.
    P.append(Plan(c[11], c[12], PARK, [(c[11], CX, 1310, 1.14), (c[12], CX, 1320, 1.2)],
                  karakterler=[k('anne', 'cokme', CX - 210),
                               k('yurumeye', 'dur', CX + 220, hop=50, yol=zipla(W('annesi'), c[12], CX + 220), z=1)]))
    # 12) Gönder: kancadaki kadraja dön.
    P.append(Plan(c[12], c[13], SALON, [(c[12], CX, 1310, 1.26), (c[13], CX, 1290, 1.16)],
                  karakterler=[k('baba', 'cokme', CX - 190),
                               k('bebek', 'gul', CX + 230, hop=40, yol=zipla(c[12], c[13], CX + 230, adim=.5), z=1)]))

    cues = [{'t': round(t, 3), 'type': 'whoosh'} for t in c[1:-1]]
    return {
        'planlar': P,
        'sure': son,
        'kapak': {'ust': 'babanın', 'dev': 'oyunu', 'alt': 'çocuğa ne kazandırır?', 'until': c[1] - .4, 'y': .155},
        'kartlar': [(W('araştırmayı') - .9, c[3] - .05, 'Kaynak', 'Cambridge Üniv., 0-3 yaş', .2),
                    (W('kendini') - .1, c[4] - .05, 'Kendini kontrol', 'ileride daha iyi', .2),
                    (W('hem', 1) - .1, dur - .05, 'Önce coşar', 'hareketli oyunda', .2),
                    (dur, c[5] - .05, 'Sonra durur', 'kendini frenlemeyi dener', .2),
                    (c[5] + .05, c[6] - .05, 'Oyuncak şart değil', 'sen yetersin', .2),
                    (c[6] + .05, c[7] - .05, '1. Dizinde şarkı', 'yavaş ve nazik hareket', .2),
                    (c[7] + .05, c[8] - .05, '2. Kovalamaca', 'yürümeye başlayınca', .17),
                    (c[8] + .05, c[9] - .05, '3. O yönetsin', 'sen ona uy', .2),
                    (c[9] + .05, c[10] - .05, 'Mola işareti', 'başını çevirir, gülmez', .2),
                    (c[10] + .05, c[11] - .05, 'Bebeği asla sarsma', 'uyku öncesi sakin oyun', .2),
                    (c[11] + .05, c[12] - .05, 'Annesi de', 'böyle oynayabilir', .2),
                    (c[12] + .05, son, 'Bir tanıdığına gönder', 'o da öğrensin', .2)],
        'altyazi_y': .8,
        'cues': cues,
    }
