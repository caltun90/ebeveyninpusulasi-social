# Kaç yaşında ne kadar ekran? (Cuma: Ekran, telefon, okul; her yaş). Çizgi stili, kütüphane.
# Kütüphanede tablet yok: parlayan ekranlı tablet ef_tablet ile kodla çizilir (kalın kahve kontür, düz renk).
import math
import numpy as np
import cv2
from motor import Karakter as K, Plan

SALON, COCUK, MUTFAK, YEMEK = 'salon.jpg', 'cocuk-odasi.jpg', 'mutfak.jpg', 'yemek-odasi.jpg'
GECE, BEBEK_ODASI, PARK = 'gece-odasi.jpg', 'bebek-odasi.jpg', 'park.jpg'
YER = 1720
CX = 1720

KONTUR = (74, 44, 30)


def ef_tablet(over, t, t0, t1, xy, w=170, cam=None, aci=0.0, salla=0.0):
    """Ekranı parlayan bir tablet (dünya koordinatında merkez xy, genişlik w)."""
    if not (t0 <= t < t1): return
    a = min(1.0, (t - t0) / .2 if t0 > 0 else 1.0, (t1 - t) / .2)
    x, y = xy
    y += math.sin(t * 3.0) * salla
    hw, hh = w / 2, w * .36
    ang = math.radians(aci + math.sin(t * 1.9) * 1.5)
    def P(px, py):
        q = np.array([[x + px * math.cos(ang) - py * math.sin(ang), y + px * math.sin(ang) + py * math.cos(ang)]], np.float32)
        return cam(q)[0] if cam else q[0]
    def poly(pts):
        return np.array([P(*p) for p in pts], np.int32)
    lay = np.zeros_like(over)
    kal = max(3, int(np.linalg.norm(P(0, 0) - P(w * .03, 0))))
    # hafif ekran parıltısı
    g = np.zeros_like(over)
    cv2.fillPoly(g, [poly([(-hw - 22, -hh - 22), (hw + 22, -hh - 22), (hw + 22, hh + 22), (-hw - 22, hh + 22)])], (150, 220, 255, 120), cv2.LINE_AA)
    k = max(3, int(kal * 5)) | 1
    g = cv2.GaussianBlur(g, (k, k), 0)
    lay = g
    govde = poly([(-hw, -hh), (hw, -hh), (hw, hh), (-hw, hh)])
    cv2.fillPoly(lay, [govde], (52, 60, 72, 255), cv2.LINE_AA)
    cv2.polylines(lay, [govde], True, KONTUR + (255,), kal, cv2.LINE_AA)
    e = w * .07
    ekran = poly([(-hw + e, -hh + e), (hw - e, -hh + e), (hw - e, hh - e), (-hw + e, hh - e)])
    cv2.fillPoly(lay, [ekran], (120, 205, 235, 255), cv2.LINE_AA)
    # ekranda tepe ve güneş, ortada oynat üçgeni
    tepe = poly([(-hw + e, hh - e), (-hw * .35, hh * .05), (hw * .2, hh * .45), (hw * .6, hh * .1), (hw - e, hh * .4), (hw - e, hh - e)])
    cv2.fillPoly(lay, [tepe], (110, 190, 120, 255), cv2.LINE_AA)
    c = P(hw * .55, -hh * .4); rr = int(np.linalg.norm(P(hw * .55 + w * .07, -hh * .4) - c))
    cv2.circle(lay, tuple(int(v) for v in c), rr, (255, 210, 80, 255), -1, cv2.LINE_AA)
    uc = poly([(-w * .08, -w * .1), (w * .11, 0), (-w * .08, w * .1)])
    cv2.fillPoly(lay, [uc], (255, 255, 255, 255), cv2.LINE_AA)
    lay[..., 3] = (lay[..., 3].astype(np.float32) * a).astype(np.uint8)
    m = lay[..., 3:4].astype(np.float32) / 255
    over[...] = (over * (1 - m) + lay * m).astype(np.uint8)


def kur(s):
    W = s.W
    L = [ln['start'] for ln in s.lines]
    son = s.dur + .45
    c = [0.0] + [l - .05 for l in L[1:]] + [son]

    H = {'anne': {'cokme': 760, 'konus': 1120, 'dur': 1120, 'dusunceli': 1120, 'kucak': 1120},
         'baba': {'cokme': 780, 'dur': 1150},
         'bebek': {'otur': 430, 'gul': 450, 'agla': 470},
         'yurumeye': {'dur': 540, 'ofke': 540},
         'okuloncesi': {'dur': 640, 'uzgun': 640},
         'okul': {'dur': 880, 'uzgun': 860},
         'anneanne': {'dur': 1080, 'konus': 1080},
         'dede': {'dur': 1120, 'konus': 1120}}

    def k(ad, poz, x, y=YER, **kw):
        p = poz if isinstance(poz, str) else poz[0][1]
        return K(ad, poz, x=x, y=y, h=kw.pop('h', H[ad][p]), **kw)

    def tablet(t0, t1, xy, **kw):
        return lambda o, t, cam: ef_tablet(o, t, t0, t1, xy, cam=cam, **kw)

    P = []
    # 0) Kanca: çocuk odasında 5 yaşındaki kız, elinde parlayan tablet; kapak yazısı.
    P.append(Plan(c[0], c[1], COCUK, [(0, CX, 1250, 1.4), (c[1], CX, 1260, 1.5)],
                  karakterler=[k('okuloncesi', 'dur', CX)],
                  efektler=[tablet(c[0], c[1], (CX + 10, YER - 300), w=170, aci=-6, salla=4)]))
    # 1) Cevap yaşa göre değişir: salonda anne anlatıyor, kız yanında.
    P.append(Plan(c[1], c[2], SALON, [(c[1], CX, 1000, 1.08), (c[2], CX, 1000, 1.1)],
                  karakterler=[k('anne', 'konus', CX - 200), k('okuloncesi', 'dur', CX + 200)]))
    # 2) 1 yaş altı hiç ekran yok: bebek odasında bebek oturuyor.
    P.append(Plan(c[2], c[3], BEBEK_ODASI, [(c[2], CX, 1330, 1.3), (c[3], CX, 1340, 1.38)],
                  karakterler=[k('bebek', 'otur', CX)]))
    # 3) 2 yaşa kadar çok sınırlı, yanında yetişkin: mutfakta anne diz çökmüş, yürümeye başlayan çocuk, aralarında tablet.
    P.append(Plan(c[3], c[4], MUTFAK, [(c[3], CX, 1320, 1.14), (c[4], CX, 1330, 1.2)],
                  karakterler=[k('anne', 'cokme', CX - 230), k('yurumeye', 'dur', CX + 220)],
                  efektler=[tablet(c[3], c[4], (CX + 10, YER - 300), w=150, aci=4)]))
    # 4) Büyüklerle görüntülü konuşmak istisna: yemek odasında anneanne ve dede.
    P.append(Plan(c[4], c[5], YEMEK, [(c[4], CX, 1150, 1.06), (c[5], CX, 1150, 1.1)],
                  karakterler=[k('anneanne', 'dur', CX - 210), k('dede', 'dur', CX + 210)]))
    # 5) 2-5 yaş günde en fazla 1 saat: salonda kız tabletle.
    P.append(Plan(c[5], c[6], SALON, [(c[5], CX - 60, 1260, 1.45), (c[6], CX + 40, 1270, 1.55)],
                  karakterler=[k('okuloncesi', 'dur', CX)],
                  efektler=[tablet(c[5], c[6], (CX + 10, YER - 300), w=170, aci=5, salla=3)]))
    # 6) En iyi seninle konuşarak, oynayarak öğrenir: parkta anne diz çökmüş, kız yanında.
    P.append(Plan(c[6], c[7], PARK, [(c[6], CX, 1330, 1.14), (c[7], CX, 1340, 1.22)],
                  karakterler=[k('anne', 'cokme', CX - 220), k('okuloncesi', 'dur', CX + 200)]))
    # 7) Okul çağı: ne izlediği, uykusu. Gece odasında okul çocuğu elinde tablet.
    P.append(Plan(c[7], c[8], GECE, [(c[7], CX - 60, 1200, 1.3), (c[8], CX + 40, 1210, 1.38)],
                  karakterler=[k('okul', 'dur', CX)],
                  efektler=[tablet(c[7], c[8], (CX + 5, YER - 420), w=200, aci=-4)]))
    # 8) İpucu 1: yanında izle, konuşun. Salonda anne diz çökmüş, kız, aralarında tablet.
    P.append(Plan(c[8], c[9], SALON, [(c[8], CX + 60, 1320, 1.14), (c[9], CX - 40, 1320, 1.2)],
                  karakterler=[k('anne', 'cokme', CX - 230), k('okuloncesi', 'dur', CX + 200)],
                  efektler=[tablet(c[8], c[9], (CX + 10, YER - 310), w=160, aci=-3)]))
    # 9) İpucu 2: yemekte ve yatmadan önce ekran kapalı. Yemek odasında baba ve okul çocuğu.
    P.append(Plan(c[9], c[10], YEMEK, [(c[9], CX, 1300, 1.12), (c[10], CX, 1310, 1.2)],
                  karakterler=[k('baba', 'cokme', CX - 230), k('okul', 'dur', CX + 200)]))
    # 10) İpucu 3: telefonu önce sen bırak. Mutfakta anne anlatıyor.
    P.append(Plan(c[10], c[11], MUTFAK, [(c[10], 1700, 1180, 1.3), (c[11], 1700, 1170, 1.4)],
                  karakterler=[k('anne', 'konus', 1700, y=1760)]))
    # 11) Yasak değil, birlikte geçen zaman: parkta baba diz çökmüş, kız yanında.
    P.append(Plan(c[11], c[12], PARK, [(c[11], CX, 1300, 1.12), (c[12], CX, 1310, 1.2)],
                  karakterler=[k('baba', 'cokme', CX - 230), k('okuloncesi', 'dur', CX + 220)]))
    # 12) Gönder: kancadaki kadraja dön, tablet artık yok.
    P.append(Plan(c[12], c[13], COCUK, [(c[12], CX, 1150, 1.1), (c[13], CX, 1250, 1.4)],
                  karakterler=[k('okuloncesi', 'dur', CX)]))

    def kt(i, bas, alt, y):
        return (c[i] + .1, c[i + 1] - .05, bas, alt, y)

    cues = [{'t': round(t, 3), 'type': 'whoosh'} for t in c[1:-1]]
    return {
        'planlar': P,
        'sure': son,
        'kapak': {'ust': 'kaç yaşında', 'dev': 'ne kadar', 'alt': 'ekran?', 'until': c[1] - .05, 'y': .2},
        'kartlar': [kt(1, 'Yaşa göre değişir', 'tek bir cevap yok', .2),
                    kt(2, '0-1 yaş', 'ekran önerilmiyor', .2),
                    kt(3, '2 yaşa kadar', 'çok sınırlı, yetişkinle', .2),
                    kt(4, 'Görüntülü arama', 'büyüklerle: güzel bir istisna', .2),
                    kt(5, '2-5 yaş', 'günde en fazla 1 saat', .2),
                    kt(6, 'En iyi öğrenme', 'seninle konuşmak, oynamak', .2),
                    kt(7, 'Okul çağı', 'ne izlediği, uykusu da önemli', .2),
                    kt(8, '1. Yanında izle', 'gördüklerinizi konuşun', .2),
                    kt(9, '2. Ekransız anlar', 'yemekte ve yatmadan 1 saat önce', .2),
                    kt(10, '3. Önce sen bırak', 'çocuk seni örnek alır', .42),
                    kt(11, 'Kaynak', 'WHO, AAP', .2),
                    (c[12] + .1, son, 'Bir tanıdığına gönder', 'o da bilsin', .2)],
        'altyazi_y': .8,
        'cues': cues,
    }
