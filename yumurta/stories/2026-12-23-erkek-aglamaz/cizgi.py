# "Erkek adam ağlamaz" doğru mu? (Büyüklerin dediği ve bilim). Çizgi stili, kütüphane.
# Kütüphanede ağlayan okul çocuğu yok: ef_gozyasi ile kodla gözyaşı çizilir.
import math
import numpy as np
import cv2
from motor import Karakter as K, Plan

SALON, COCUK, MUTFAK, YEMEK = 'salon.jpg', 'cocuk-odasi.jpg', 'mutfak.jpg', 'yemek-odasi.jpg'
SINIF, PARK, GECE, OKUL = 'sinif.jpg', 'park.jpg', 'gece-odasi.jpg', 'okul-onu.jpg'
YER = 1720
CX = 1720
KONTUR = (74, 44, 30)
GX1, GX2, GY = -48, 52, -612  # okul/uzgun (h 860): göz altlarının ayak noktasına göre yeri


def ef_gozyasi(over, t, t0, t1, gozler, r=15, yol=75, cam=None):
    """Gözlerden yanağa süzülen damlalar (dünya koordinatı; gozler = [(x, y), ...])."""
    if not (t0 <= t < t1): return
    lay = np.zeros_like(over)
    for i, (x, y) in enumerate(gozler):
        u = ((t - t0) / 1.3 + i * .45 + .35) % 1.0
        a = min(1.0, u / .15, (1 - u) / .2)
        rr = r * (.6 + .4 * min(1, u / .3))
        yy = y + yol * u * u
        pts = [(x + rr * math.sin(math.radians(d)), yy - rr * math.cos(math.radians(d))) for d in range(50, 311, 10)] + [(x, yy - rr * 2.1)]
        q = cam(np.array(pts, np.float32)) if cam else np.array(pts, np.float32)
        q = np.array(q, np.int32)
        A = int(255 * max(0, a))
        cv2.fillPoly(lay, [q], (120, 200, 240, A), cv2.LINE_AA)
        cv2.polylines(lay, [q], True, KONTUR + (A,), 4, cv2.LINE_AA)
    m = lay[..., 3:4].astype(np.float32) / 255
    over[...] = (over * (1 - m) + lay * m).astype(np.uint8)


def kur(s):
    W = s.W
    L = [ln['start'] for ln in s.lines]
    son = s.dur + .45
    c = [0.0] + [l - .05 for l in L[1:]] + [son]

    H = {'anne': {'cokme': 760, 'konus': 1120, 'dur': 1120, 'dusunceli': 1120},
         'baba': {'cokme': 780, 'dur': 1150},
         'dede': {'dur': 1120, 'konus': 1120},
         'okul': {'dur': 880, 'uzgun': 860},
         'okuloncesi': {'dur': 760, 'uzgun': 740},
         'yurumeye': {'dur': 560, 'ofke': 560}}

    def k(ad, poz, x, y=YER, **kw):
        p = poz if isinstance(poz, str) else poz[0][1]
        return K(ad, poz, x=x, y=y, h=kw.pop('h', H[ad][p]), **kw)

    def yas(t0, t1, x, y=YER):
        """okul/uzgun pozunun gözlerinden süzülen yaş."""
        return lambda o, t, cam: ef_gozyasi(o, t, t0, t1, [(x + GX1, y + GY), (x + GX2, y + GY)], cam=cam)

    SY = 1800  # sınıf zemini
    P = []
    # 0) Kanca: salonda ağlayan oğlan, tek ve yakın.
    P.append(Plan(c[0], c[1], SALON, [(0, CX, 1000, 1.36), (c[1], CX, 1020, 1.46)],
                  karakterler=[k('okul', 'uzgun', CX)], efektler=[yas(0, c[1], CX)]))
    # 1) Büyüklerimiz iyi niyetle söyler: dede anlatıyor, oğlan dinliyor.
    P.append(Plan(c[1], c[2], SALON, [(c[1], CX, 910, 1.06), (c[2], CX, 910, 1.1)],
                  karakterler=[k('dede', 'konus', CX - 230), k('okul', 'dur', CX + 230)]))
    # 2) Erkek çocuğa daha çok baskı: parkta baba ve küçük oğlan.
    P.append(Plan(c[2], c[3], PARK, [(c[2], CX, 910, 1.06), (c[3], CX, 910, 1.1)],
                  karakterler=[k('baba', 'dur', CX - 200), k('yurumeye', 'ofke', CX + 220)]))
    # 3) Kız ve erkek arasındaki fark çok küçük: sınıfta yan yana.
    P.append(Plan(c[3], c[4], SINIF, [(c[3], CX, 1130, 1.08), (c[4], CX, 1140, 1.16)],
                  karakterler=[k('okuloncesi', 'uzgun', CX - 220, y=SY), k('okul', 'uzgun', CX + 210, y=SY)]))
    # 4) Ağlamak doğal: çocuk odasında oğlan yakın.
    P.append(Plan(c[4], c[5], COCUK, [(c[4], CX, 1090, 1.38), (c[5], CX, 1100, 1.45)],
                  karakterler=[k('okul', 'uzgun', CX)], efektler=[yas(c[4], c[5], CX)]))
    # 5) Duygudan kaçma: gece odasında oğlan yalnız.
    P.append(Plan(c[5], c[6], GECE, [(c[5], CX - 60, 1090, 1.3), (c[6], CX + 40, 1090, 1.4)],
                  karakterler=[k('okul', 'uzgun', CX)]))
    # 6) Şu üçünü dene: anne diz çökmüş, oğlan ağlıyor.
    P.append(Plan(c[6], c[7], MUTFAK, [(c[6], CX, 1200, 1.1), (c[7], CX, 1200, 1.14)],
                  karakterler=[k('anne', 'cokme', CX - 240), k('okul', 'uzgun', CX + 210)],
                  efektler=[yas(c[6], c[7], CX + 210)]))
    # 7) İpucu 1: duygusunun adını koy.
    P.append(Plan(c[7], c[8], COCUK, [(c[7], CX, 1200, 1.1), (c[8], CX, 1200, 1.16)],
                  karakterler=[k('anne', 'cokme', CX - 240), k('okul', 'uzgun', CX + 210)],
                  efektler=[yas(c[7], c[8], CX + 210)]))
    # 8) İpucu 2: önce dinle. Baba diz çökmüş.
    P.append(Plan(c[8], c[9], SALON, [(c[8], CX, 1200, 1.1), (c[9], CX, 1200, 1.16)],
                  karakterler=[k('baba', 'cokme', CX - 240), k('okul', [(c[8], 'uzgun'), (W('dinle'), 'dur')], CX + 210)]))
    # 9) İpucu 3: kendi duygunu anlat. Akşam yemek odasında baba.
    P.append(Plan(c[9], c[10], YEMEK, [(c[9], CX, 880, 1.06), (c[10], CX, 885, 1.1)],
                  karakterler=[k('baba', 'dur', CX - 230), k('okul', 'dur', CX + 220)]))
    # 10) Üzülmek zayıflık değil: okul önünde oğlan dimdik.
    P.append(Plan(c[10], c[11], OKUL, [(c[10], CX, 1090, 1.3), (c[11], CX, 1090, 1.38)],
                  karakterler=[k('okul', 'dur', CX)]))
    # 11) Gönder: kancadaki kadraja dön, oğlan artık sakin.
    P.append(Plan(c[11], c[12], SALON, [(c[11], CX, 1040, 1.46), (c[12], CX, 1030, 1.36)],
                  karakterler=[k('okul', 'dur', CX)]))

    cues = [{'t': round(t, 3), 'type': 'whoosh'} for t in c[1:-1]]
    return {
        'planlar': P,
        'sure': son,
        'kapak': {'ust': '"erkek adam', 'dev': 'ağlamaz"', 'alt': 'doğru mu?', 'until': c[1] - .25, 'y': .19},
        'kartlar': [(W('iyi') - .1, c[2] - .05, 'Büyüklerin dediği', 'niyet iyi, peki doğru mu?', .2),
                    (W('ağlamasını') - .1, c[3] - .05, '"Ağlama" baskısı', 'erkek çocukta daha fazla', .2),
                    (W('yirmi') - .1, W('kızlarla') - .1, '166 çalışma', '21 binden fazla katılımcı', .2),
                    (W('kızlarla') - .05, c[4] - .05, 'Kız erkek farkı', 'çok küçük', .2),
                    (c[4] + .05, c[5] - .05, 'Ağlamak doğal', 'erkek çocuk için de', .2),
                    (W('küçümsenen') - .1, W('kaçmaya') - .1, 'Üzüntüsü küçümsenen', 'duygusundan kaçabiliyor', .2),
                    (W('kaçmaya') - .05, c[6] - .05, 'Kaynak', 'Psychol. Bulletin, CDC, Gottman', .2),
                    (c[7] + .05, c[8] - .05, '1. Adını koy', '"Üzüldün, görüyorum."', .2),
                    (c[8] + .05, c[9] - .05, '2. Önce dinle', 'çözüm sonra gelir', .2),
                    (c[9] + .05, c[10] - .05, '3. Sen de anlat', '"Bugün ben de üzüldüm."', .2),
                    (W('zayıflık') - .1, c[11] - .05, 'Üzülmek', 'zayıflık değildir', .2),
                    (c[11] + .05, son, 'Bir tanıdığına gönder', 'o da öğrensin', .2)],
        'altyazi_y': .8,
        'cues': cues,
    }
