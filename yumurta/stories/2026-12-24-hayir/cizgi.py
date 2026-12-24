# Her şeye "hayır" diyorsa iyi haber (Çocuğun aslında şunu demek istiyor). Çizgi stili, kütüphane.
# Kütüphanede mont, kâse ve konuşma balonu yok: ef_mont, ef_kase, ef_balon ile kodla çizilir (kalın kahve kontür, düz renk).
import math
import numpy as np
import cv2
from motor import Karakter as K, Plan, etiket_img, over_paste, ease

SALON, COCUK, MUTFAK, BANYO, PARK, OKUL = ('salon.jpg', 'cocuk-odasi.jpg', 'mutfak.jpg', 'banyo.jpg', 'park.jpg', 'okul-onu.jpg')
YER = 1720
CX = 1720
KONTUR = (74, 44, 30)
KIRMIZI, MAVI = (222, 84, 70), (74, 132, 206)


def _bindir(over, lay, a):
    """lay katmanını over üstüne koyar (çarpılmamış alfa: solarken kararmaz)."""
    m = lay[..., 3:4].astype(np.float32) / 255 * a
    ba = over[..., 3:4].astype(np.float32) / 255 * (1 - m)
    top = m + ba
    renk = (lay[..., :3] * m + over[..., :3] * ba) / np.maximum(top, 1e-4)
    over[...] = np.concatenate([renk, top * 255], 2).astype(np.uint8)


def _alfa(t, t0, t1):
    return max(0.0, min(1.0, (t - t0) / .18, (t1 - t) / .18))


def ef_balon(over, t, t0, t1, xy, yazi='hayır!', cam=None, size=74):
    """Kırmızı yazılı konuşma balonu, kuyruğu aşağı bakar (dünya koordinatında merkez xy)."""
    if not (t0 <= t < t1): return
    im = etiket_img(yazi, size, (214, 62, 52), (255, 250, 238))
    k = 1 + .22 * (1 - ease((t - t0) / .16))
    if k > 1.001: im = cv2.resize(im, None, fx=k, fy=k, interpolation=cv2.INTER_LINEAR)
    x, y = cam(np.array([xy], np.float32))[0]
    x += math.sin(t * 22) * 3
    a, b = 1.0, im.shape[0] / 2   # solmaz, planla birlikte kesilir
    kuyruk = np.array([[x - 50, y + b - 6], [x - 4, y + b - 6], [x - 58, y + b + 44]], np.int32)
    lay = np.zeros_like(over)
    cv2.fillPoly(lay, [kuyruk], (255, 250, 238, 255), cv2.LINE_AA)
    cv2.polylines(lay, [kuyruk], True, (40, 24, 16, 255), 6, cv2.LINE_AA)
    _bindir(over, lay, a)
    over_paste(over, im, x, y, a)


def ef_mont(over, t, t0, t1, xy, renk, w=200, cam=None, faz=0.0, sec=None):
    """Askıda kapüşonlu çocuk montu (merkez xy, genişlik w). sec: o andan sonra hafifçe büyür."""
    if not (t0 <= t < t1): return
    if sec is not None: w = w * (1 + .16 * ease((t - sec) / .25))
    ang = math.radians(math.sin(t * 2.2 + faz) * 4)
    def P(pts):
        q = [(xy[0] + w * (px * math.cos(ang) - py * math.sin(ang)), xy[1] + w * (px * math.sin(ang) + py * math.cos(ang))) for px, py in pts]
        return cam(np.array(q, np.float32)).astype(np.int32)
    o = P([(0, 0), (1, 0)]); kal = max(4, int(np.linalg.norm(o[1] - o[0]) * .03))
    koyu = tuple(int(c * .8) for c in renk)
    lay = np.zeros_like(over)
    def dolu(pts, c):
        q = P(pts)
        cv2.fillPoly(lay, [q], c + (255,), cv2.LINE_AA); cv2.polylines(lay, [q], True, KONTUR + (255,), kal, cv2.LINE_AA)
    daire = lambda cx, cy, rx, ry: [(cx + rx * math.cos(i * math.pi / 14), cy + ry * math.sin(i * math.pi / 14)) for i in range(28)]
    cv2.polylines(lay, [P([(0, -.62), (0, -.74), (.05, -.8), (.1, -.74)])], False, KONTUR + (255,), kal, cv2.LINE_AA)
    dolu([(-.26, -.42), (-.36, -.34), (-.56, .2), (-.38, .28), (-.24, .0)], renk)      # kollar
    dolu([(.26, -.42), (.36, -.34), (.56, .2), (.38, .28), (.24, .0)], renk)
    dolu([(-.28, -.44), (.28, -.44), (.33, .5), (-.33, .5)], renk)                       # gövde
    dolu(daire(0, -.46, .24, .18), koyu)                                                # kapüşon
    dolu(daire(0, -.43, .15, .1), (255, 240, 214))
    cv2.polylines(lay, [P([(0, -.32), (0, .5)])], False, KONTUR + (255,), kal, cv2.LINE_AA)
    for y in (-.16, .06, .28): dolu(daire(.08, y, .035, .035), (255, 240, 214))
    dolu([(-.27, .2), (-.1, .2), (-.1, .38), (-.28, .38)], koyu); dolu([(.15, .2), (.28, .2), (.29, .38), (.15, .38)], koyu)
    _bindir(over, lay, _alfa(t, t0, t1))


def ef_kase(over, t, t0, t1, xy, w=230, cam=None):
    """Buharı tüten çorba kâsesi (merkez xy: ağız ortası)."""
    if not (t0 <= t < t1): return
    P = lambda pts: cam(np.array([(xy[0] + w * a, xy[1] + w * b) for a, b in pts], np.float32)).astype(np.int32)
    o = P([(0, 0), (1, 0)]); kal = max(4, int(np.linalg.norm(o[1] - o[0]) * .03))
    lay = np.zeros_like(over)
    el = lambda rx, ry: [(rx * math.cos(i * math.pi / 20), ry * math.sin(i * math.pi / 20)) for i in range(40)]
    govde = P([(.5 * math.cos(i * math.pi / 20), .44 * math.sin(i * math.pi / 20)) for i in range(21)])
    for q, c in ((govde, (255, 244, 222)), (P(el(.5, .13)), (255, 250, 238)), (P(el(.42, .09)), (232, 128, 62))):
        cv2.fillPoly(lay, [q], c + (255,), cv2.LINE_AA); cv2.polylines(lay, [q], True, KONTUR + (255,), kal, cv2.LINE_AA)
    for i in (-1, 0, 1):
        s = [(i * .2 + .035 * math.sin(v * 1.1 + t * 4 + i), -.16 - v * .05) for v in range(8)]
        cv2.polylines(lay, [P(s)], False, (255, 255, 255, 210), kal, cv2.LINE_AA)
    _bindir(over, lay, _alfa(t, t0, t1))


def kur(s):
    W = s.W
    L = [ln['start'] for ln in s.lines]
    son = s.dur + .45
    c = [0.0] + [l - .05 for l in L[1:]] + [son]
    b1, b2 = W('banyo', 1) - .05, W('en', 1) - .05          # ikinci satırın üç sahnesi
    h = [W('hayır', n) - .03 for n in (2, 3, 4)]

    H = {'anne': {'cokme': 760, 'konus': 1120, 'dur': 1120, 'dusunceli': 1120},
         'baba': {'cokme': 780, 'dur': 1150},
         'yurumeye': {'dur': 540, 'ofke': 540}}

    def k(ad, poz, x, y=YER, **kw):
        p = poz if isinstance(poz, str) else poz[0][1]
        return K(ad, poz, x=x, y=y, h=kw.pop('h', H[ad][p]), **kw)

    def balon(t0, t1, xy, **kw): return lambda o, t, cam: ef_balon(o, t, t0, t1, xy, cam=cam, **kw)
    def mont(t0, t1, xy, renk, **kw): return lambda o, t, cam: ef_mont(o, t, t0, t1, xy, renk, cam=cam, **kw)

    P = []
    # 0) Kanca: çocuk odasında kaşlarını çatmış ufaklık.
    P.append(Plan(c[0], c[1], COCUK, [(0, CX, 1330, 1.45), (c[1], CX, 1340, 1.56)],
                  karakterler=[k('yurumeye', 'ofke', CX, hareket='titre')]))
    # 1) Mont, banyo, çorba: hepsine hayır.
    P.append(Plan(c[1], b1, SALON, [(c[1], CX, 1300, 1.3), (b1, CX, 1300, 1.36)],
                  karakterler=[k('yurumeye', [(c[1], 'dur'), (h[0], 'ofke')], CX + 130)],
                  efektler=[mont(c[1], b1, (CX - 215, 1440), KIRMIZI, w=290), balon(h[0], b1, (CX + 150, 1075))]))
    P.append(Plan(b1, b2, BANYO, [(b1, 1250, 1300, 1.3), (b2, 1250, 1300, 1.36)],
                  karakterler=[k('yurumeye', [(b1, 'dur'), (h[1], 'ofke')], 1300)],
                  efektler=[balon(h[1], b2, (1330, 1075))]))
    P.append(Plan(b2, c[2], MUTFAK, [(b2, 2600, 1300, 1.24), (c[2], 2600, 1300, 1.3)],
                  karakterler=[k('yurumeye', [(b2, 'dur'), (h[2], 'ofke')], 2450)],
                  efektler=[lambda o, t, cam: ef_kase(o, t, b2, c[2], (2770, 1050), w=200, cam=cam), balon(h[2], c[2], (2470, 1075))]))
    # 2) Yalnız değilsin: anne düşünceli, çocuk yanında.
    P.append(Plan(c[2], c[3], SALON, [(c[2], CX, 905, 1.07), (c[3], CX, 905, 1.1)],
                  karakterler=[k('anne', 'dusunceli', CX - 200), k('yurumeye', 'ofke', CX + 230)]))
    # 3) Aslında ne diyor.
    P.append(Plan(c[3], c[4], COCUK, [(c[3], CX, 1330, 1.42), (c[4], CX, 1335, 1.58)],
                  karakterler=[k('yurumeye', 'dur', CX)]))
    # 4) Derdi söz sahibi olmak: baba diz çökmüş.
    P.append(Plan(c[4], c[5], OKUL, [(c[4], CX, 1330, 1.14), (c[5], CX, 1330, 1.2)],
                  karakterler=[k('baba', 'cokme', CX - 220), k('yurumeye', 'dur', CX + 230)]))
    # 5) İki seçenek: iki mont, çocuk ortada.
    P.append(Plan(c[5], c[6], SALON, [(c[5], CX, 1300, 1.28), (c[6], CX, 1300, 1.34)],
                  karakterler=[k('yurumeye', 'dur', CX)],
                  efektler=[mont(W('kırmızı') - .1, c[6], (CX - 250, 1440), KIRMIZI, w=195, sec=W('kırmızı')),
                            mont(W('mavi') - .1, c[6], (CX + 250, 1440), MAVI, w=195, faz=2, sec=W('mavi'))]))
    # 6) Net söyle: banyo zamanı.
    P.append(Plan(c[6], c[7], BANYO, [(c[6], 1300, 1330, 1.14), (c[7], 1300, 1330, 1.2)],
                  karakterler=[k('anne', 'cokme', 1080), k('yurumeye', 'dur', 1500)]))
    # 7) Önceden haber ver: park, kaydırak arkada.
    P.append(Plan(c[7], c[8], PARK, [(c[7], 1980, 1300, 1.12), (c[8], 2020, 1300, 1.18)],
                  karakterler=[k('baba', 'cokme', 1770), k('yurumeye', 'dur', 2220)]))
    # 8) Ne yapacağını söyle.
    P.append(Plan(c[8], c[9], OKUL, [(c[8], CX + 40, 905, 1.07), (c[9], CX - 20, 905, 1.1)],
                  karakterler=[k('anne', 'konus', CX - 200), k('yurumeye', 'dur', CX + 230)]))
    # 9) Güvenlik sınırı.
    P.append(Plan(c[9], c[10], MUTFAK, [(c[9], CX, 905, 1.07), (c[10], CX, 905, 1.1)],
                  karakterler=[k('baba', 'dur', CX - 210), k('yurumeye', 'ofke', CX + 230)]))
    # 10) Kendi seçimi: mavi montu seçti.
    P.append(Plan(c[10], c[11], COCUK, [(c[10], CX, 1300, 1.3), (c[11], CX, 1300, 1.38)],
                  karakterler=[k('yurumeye', 'dur', CX - 130)],
                  efektler=[mont(c[10], c[11], (CX + 210, 1440), MAVI, w=270)]))
    # 11) Doktor.
    P.append(Plan(c[11], c[12], SALON, [(c[11], CX, 905, 1.07), (c[12], CX, 905, 1.1)],
                  karakterler=[k('anne', 'konus', CX - 200), k('yurumeye', 'dur', CX + 230)]))
    # 12) Gönder: kancadaki kadraja dön, çocuk artık gülümsüyor.
    P.append(Plan(c[12], c[13], COCUK, [(c[12], CX, 1340, 1.56), (c[13], CX, 1330, 1.45)],
                  karakterler=[k('yurumeye', 'dur', CX)]))

    cues = [{'t': round(t, 3), 'type': 'whoosh'} for t in sorted(c[1:-1] + [b1, b2])]
    return {
        'planlar': P,
        'sure': son,
        'kapak': {'ust': 'her şeye', 'dev': 'hayır', 'alt': 'diyorsa iyi haber', 'until': c[1] - .05, 'y': .2},
        'kartlar': [(W('iki', 1) - .1, c[3] - .05, 'Çok yaygın', 'gelişimin normal parçası', .2),
                    (W('ben') - .1, c[4] - .05, '"Ben ayrı biriyim"', '"benim de fikrim var"', .2),
                    (W('söz', 1) - .1, c[5] - .05, 'Söz sahibi olmak', 'istiyor', .2),
                    (c[5] + .05, c[6] - .05, '1. İki seçenek sun', '"Kırmızı mı, mavi mi?"', .2),
                    (c[6] + .05, c[7] - .05, '2. Net söyle', '"Şimdi banyo zamanı."', .2),
                    (c[7] + .05, c[8] - .05, '3. Önceden haber ver', '"İki kere daha, sonra ev."', .2),
                    (c[8] + .05, c[9] - .05, '"Koşma" yerine', '"Yavaş yürü"', .2),
                    (c[9] + .05, c[10] - .05, 'Güvenlikte sınır net', 'sakin ve kararlı kal', .17),
                    (c[10] + .05, c[11] - .05, 'Kaynak', 'CDC, Zero to Three', .2),
                    (c[11] + .05, c[12] - .05, 'Endişen varsa', 'çocuk doktoruna danış', .2),
                    (c[12] + .05, son, 'Bir tanıdığına gönder', 'o da öğrensin', .2)],
        'altyazi_y': .8,
        'cues': cues,
    }
