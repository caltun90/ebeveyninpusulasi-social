# Tableti alınca neden kriz çıkıyor? (Ekran, telefon, okul). Çizgi stili, kütüphane.
# Kütüphanede tablet ve saat yok: ef_tablet (açık/kapalı ekran), ef_saat kodla çizilir (kalın kahve kontür, düz renk).
import math
import numpy as np
import cv2
from motor import Karakter as K, Plan, ease

SALON, COCUK, MUTFAK, YEMEK, PARK, GECE = ('salon.jpg', 'cocuk-odasi.jpg', 'mutfak.jpg', 'yemek-odasi.jpg', 'park.jpg', 'gece-odasi.jpg')
YER = 1720
CX = 1720
KONTUR = (74, 44, 30)


def _bindir(over, lay, a=1.0):
    """lay katmanını over üstüne koyar (çarpılmamış alfa: solarken kararmaz)."""
    m = lay[..., 3:4].astype(np.float32) / 255 * a
    ba = over[..., 3:4].astype(np.float32) / 255 * (1 - m)
    top = m + ba
    renk = (lay[..., :3] * m + over[..., :3] * ba) / np.maximum(top, 1e-4)
    over[...] = np.concatenate([renk, top * 255], 2).astype(np.uint8)


def _yer(yol, t):
    """yol: (x, y) ya da [(t, x, y)] -> o andaki yer."""
    if isinstance(yol, tuple): return yol
    if t <= yol[0][0]: return yol[0][1:]
    for (a, *p), (b, *q) in zip(yol, yol[1:]):
        if a <= t <= b:
            u = ease((t - a) / max(1e-6, b - a))
            return tuple(i + (j - i) * u for i, j in zip(p, q))
    return yol[-1][1:]


def ef_tablet(over, t, t0, t1, yol, w=170, cam=None, aci=0.0, kapan=None, simge='oynat'):
    """Tablet (dünya koordinatında merkez). kapan: o anda ekran kararır. simge: 'oynat' ya da 'dur'."""
    if not (t0 <= t < t1): return
    x, y = _yer(yol, t)
    hw, hh = w / 2, w * .36
    ang = math.radians(aci + math.sin(t * 1.9) * 1.5)
    def poly(pts):
        q = [(x + a * math.cos(ang) - b * math.sin(ang), y + a * math.sin(ang) + b * math.cos(ang)) for a, b in pts]
        return cam(np.array(q, np.float32)).astype(np.int32)
    acik = kapan is None or t < kapan
    o = poly([(0, 0), (w, 0)]); kal = max(4, int(np.linalg.norm(o[1] - o[0]) * .03))
    lay = np.zeros_like(over)
    if acik:
        cv2.fillPoly(lay, [poly([(-hw - 22, -hh - 22), (hw + 22, -hh - 22), (hw + 22, hh + 22), (-hw - 22, hh + 22)])], (150, 220, 255, 120), cv2.LINE_AA)
        kk = (kal * 5) | 1
        lay = cv2.GaussianBlur(lay, (kk, kk), 0)
    govde = poly([(-hw, -hh), (hw, -hh), (hw, hh), (-hw, hh)])
    cv2.fillPoly(lay, [govde], (52, 60, 72, 255), cv2.LINE_AA)
    cv2.polylines(lay, [govde], True, KONTUR + (255,), kal, cv2.LINE_AA)
    e = w * .07
    cv2.fillPoly(lay, [poly([(-hw + e, -hh + e), (hw - e, -hh + e), (hw - e, hh - e), (-hw + e, hh - e)])],
                 ((120, 205, 235) if acik else (28, 32, 42)) + (255,), cv2.LINE_AA)
    if acik:
        cv2.fillPoly(lay, [poly([(-hw + e, hh - e), (-hw * .35, hh * .05), (hw * .2, hh * .45), (hw * .6, hh * .1), (hw - e, hh * .4), (hw - e, hh - e)])], (110, 190, 120, 255), cv2.LINE_AA)
        if simge == 'oynat':
            cv2.fillPoly(lay, [poly([(-w * .08, -w * .1), (w * .11, 0), (-w * .08, w * .1)])], (255, 255, 255, 255), cv2.LINE_AA)
        else:
            for s in (-1, 1):
                cv2.fillPoly(lay, [poly([(s * w * .06 - w * .025, -w * .1), (s * w * .06 + w * .025, -w * .1), (s * w * .06 + w * .025, w * .1), (s * w * .06 - w * .025, w * .1)])], (255, 255, 255, 255), cv2.LINE_AA)
    else:
        cv2.fillPoly(lay, [poly([(-hw * .5, -hh + e), (-hw * .2, -hh + e), (-hw * .55, hh - e), (-hw * .85, hh - e)])], (62, 70, 86, 255), cv2.LINE_AA)
    _bindir(over, lay)


def ef_saat(over, t, t0, t1, xy, r=95, cam=None, saat=17.0, hizli=False):
    """Yuvarlak duvar saati. hizli: yelkovan döner."""
    if not (t0 <= t < t1): return
    r = r * (.6 + .4 * ease((t - t0) / .22))
    P = lambda pts: cam(np.array([(xy[0] + r * a, xy[1] + r * b) for a, b in pts], np.float32)).astype(np.int32)
    o = P([(0, 0), (1, 0)]); R = int(np.linalg.norm(o[1] - o[0])); kal = max(4, int(R * .08))
    lay = np.zeros_like(over); c = tuple(int(v) for v in o[0])
    cv2.circle(lay, c, R, (240, 176, 62, 255), -1, cv2.LINE_AA); cv2.circle(lay, c, R, KONTUR + (255,), kal, cv2.LINE_AA)
    cv2.circle(lay, c, int(R * .8), (255, 250, 238, 255), -1, cv2.LINE_AA); cv2.circle(lay, c, int(R * .8), KONTUR + (255,), max(3, kal // 2), cv2.LINE_AA)
    for i in range(12):
        a = i * math.pi / 6
        cv2.line(lay, *[tuple(int(v) for v in p) for p in P([(.62 * math.sin(a), -.62 * math.cos(a)), (.71 * math.sin(a), -.71 * math.cos(a))])], KONTUR + (255,), max(3, kal // 2), cv2.LINE_AA)
    dk = (t - t0) * 2.4 if hizli else 0.0
    sa = (saat % 12) * math.pi / 6 + dk / 12
    for a, L, renk in ((sa, .38, KONTUR), (dk, .58, (214, 62, 52))):
        cv2.line(lay, c, tuple(int(v) for v in P([(L * math.sin(a), -L * math.cos(a))])[0]), renk + (255,), kal, cv2.LINE_AA)
    cv2.circle(lay, c, kal, KONTUR + (255,), -1, cv2.LINE_AA)
    _bindir(over, lay)


def kur(s):
    W = s.W
    L = [ln['start'] for ln in s.lines]
    son = s.dur + .45
    c = [0.0] + [l - .05 for l in L[1:]] + [son]
    al = W('alınca')                       # tablet elinden gider
    kap = W('kapanınca', 1)                # ekran kararır
    kap2 = W('kapanınca', 2)
    bit = W('bitince')
    oto = W('kapat')

    H = {'anne': {'cokme': 760, 'konus': 1120, 'dur': 1120, 'dusunceli': 1120},
         'baba': {'cokme': 780, 'dur': 1150},
         'okuloncesi': {'dur': 640, 'uzgun': 640}, 'yurumeye': {'dur': 540, 'ofke': 540}}

    def k(ad, poz, x, y=YER, **kw):
        p = poz if isinstance(poz, str) else poz[0][1]
        return K(ad, poz, x=x, y=y, h=kw.pop('h', H[ad][p]), **kw)

    def tab(t0, t1, yol, **kw): return lambda o, t, cam: ef_tablet(o, t, t0, t1, yol, cam=cam, **kw)
    def saat(t0, t1, xy, **kw): return lambda o, t, cam: ef_saat(o, t, t0, t1, xy, cam=cam, **kw)

    P = []
    # 0) Kanca: tablet elinden kayıp gidiyor, kızın yüzü düşüyor.
    P.append(Plan(c[0], c[1], SALON, [(0, CX, 1250, 1.4), (c[1], CX, 1260, 1.52)],
                  karakterler=[k('okuloncesi', [(0, 'dur'), (al + .12, 'uzgun')], CX)],
                  efektler=[tab(0, c[1], [(0, CX + 10, YER - 290), (al, CX + 10, YER - 290), (al + .45, CX + 640, YER - 420)], w=180, aci=-6)]))
    # 1) Şımarıklık değil: anne diz çökmüş, kız üzgün.
    P.append(Plan(c[1], c[2], SALON, [(c[1], CX, 1310, 1.14), (c[2], CX, 1320, 1.2)],
                  karakterler=[k('anne', 'cokme', CX - 220), k('okuloncesi', 'uzgun', CX + 220)]))
    # 2) Ekran yorgunluğu örtebilir: akşam, kız tablete dalmış.
    P.append(Plan(c[2], c[3], GECE, [(c[2], CX, 1255, 1.42), (c[3], CX, 1265, 1.5)],
                  karakterler=[k('okuloncesi', 'dur', CX)],
                  efektler=[tab(c[2], c[3], (CX + 10, YER - 290), w=180, aci=5)]))
    # 3) Ekran kapanınca duygular geri gelir.
    P.append(Plan(c[3], c[4], GECE, [(c[3], CX, 1265, 1.5), (c[4], CX, 1255, 1.6)],
                  karakterler=[k('okuloncesi', [(c[3], 'dur'), (kap + .35, 'uzgun')], CX - 90)],
                  efektler=[tab(c[3], c[4], (CX + 200, YER - 230), w=180, aci=5, kapan=kap)]))
    # 4) Araştırma: anne düşünceli, mutfakta.
    P.append(Plan(c[4], c[5], MUTFAK, [(c[4], CX, 905, 1.07), (c[5], CX, 905, 1.1)],
                  karakterler=[k('anne', 'dusunceli', CX - 200), k('okuloncesi', 'dur', CX + 210)],
                  efektler=[tab(c[4], c[5], (CX + 220, YER - 290), w=160, aci=-4)]))
    # 5) "İki dakika kaldı": saat döner, ekran kapanınca ufaklık tepinir.
    P.append(Plan(c[5], c[6], COCUK, [(c[5], CX, 1300, 1.28), (c[6], CX, 1310, 1.36)],
                  karakterler=[k('yurumeye', [(c[5], 'dur'), (kap2, 'ofke')], CX - 120)],
                  efektler=[saat(c[5], c[6], (CX + 210, 1290), r=115, hizli=True),
                            tab(c[5], c[6], (CX + 205, YER - 225), w=170, aci=4, kapan=kap2)]))
    # 6) Şu üçünü dene.
    P.append(Plan(c[6], c[7], SALON, [(c[6], CX + 20, 905, 1.07), (c[7], CX - 20, 905, 1.1)],
                  karakterler=[k('anne', 'konus', CX - 200), k('okuloncesi', 'dur', CX + 210)]))
    # 7) Bölümle bitir: baba diz çökmüş, bölüm bitince ekran kapanır, kız gülümser.
    P.append(Plan(c[7], c[8], COCUK, [(c[7], CX, 1310, 1.14), (c[8], CX, 1320, 1.2)],
                  karakterler=[k('baba', 'cokme', CX - 240), k('okuloncesi', 'dur', CX + 230)],
                  efektler=[tab(c[7], c[8], (CX + 240, YER - 290), w=170, aci=-3, kapan=bit)]))
    # 8) Aynı saat: saat yanında ufaklık.
    P.append(Plan(c[8], c[9], MUTFAK, [(c[8], CX, 1300, 1.28), (c[9], CX, 1310, 1.36)],
                  karakterler=[k('yurumeye', 'dur', CX - 130)],
                  efektler=[saat(c[8], c[9], (CX + 200, 1330), r=125, saat=17),
                            tab(W('saate') - .1, c[9], (CX + 200, YER - 205), w=170, aci=-4)]))
    # 9) Otomatik oynatmayı kapat: dev tablet, oynat simgesi durur.
    P.append(Plan(c[9], c[10], SALON, [(c[9], CX, 1290, 1.3), (c[10], CX, 1300, 1.38)],
                  karakterler=[k('okuloncesi', 'dur', CX - 190)],
                  efektler=[tab(c[9], oto, (CX + 165, YER - 310), w=330, aci=3),
                            tab(oto, c[10], (CX + 165, YER - 310), w=330, aci=3, simge='dur')]))
    # 10) Az konuş, sakin kal: anne diz çökmüş, ufaklık öfkeli.
    P.append(Plan(c[10], c[11], YEMEK, [(c[10], CX, 1310, 1.14), (c[11], CX, 1320, 1.2)],
                  karakterler=[k('anne', 'cokme', CX - 220), k('yurumeye', 'ofke', CX + 230)]))
    # 11) Doktor.
    P.append(Plan(c[11], c[12], PARK, [(c[11], CX, 905, 1.07), (c[12], CX, 905, 1.1)],
                  karakterler=[k('anne', 'konus', CX - 200), k('okuloncesi', 'dur', CX + 210)]))
    # 12) Gönder: kancadaki kadraja dön, tablet yok, kız gülümsüyor.
    P.append(Plan(c[12], c[13], SALON, [(c[12], CX, 1260, 1.52), (c[13], CX, 1250, 1.4)],
                  karakterler=[k('okuloncesi', 'dur', CX)]))

    cues = [{'t': round(t, 3), 'type': 'whoosh'} for t in c[1:-1]]
    return {
        'planlar': P,
        'sure': son,
        'kapak': {'ust': 'tableti alınca', 'dev': 'neden kriz', 'alt': 'çıkıyor?', 'until': c[1] - .05, 'y': .2},
        'kartlar': [(c[1] + .35, c[2] - .05, 'Şımarıklık değil', 'bu beceriyi henüz öğreniyor', .2),
                    (c[2] + .1, c[3] - .05, 'Ekran duyguyu örter', 'yorgunluk, sıkıntı...', .2),
                    (kap, c[4] - .05, 'Ekran kapanınca', 'o duygular geri gelir', .2),
                    (c[4] + .1, c[5] - .05, 'Kaynak', 'Washington Üniv., AAP', .2),
                    (c[5] + .1, c[6] - .05, '"İki dakika kaldı"', 'daha çok üzüldüler', .2),
                    (c[6] + .05, c[7] - .05, 'Şu üçünü dene', 'ekranı kapatırken', .2),
                    (c[7] + .05, c[8] - .05, '1. Bölümle bitir', '"Bölüm bitince kapatıyoruz."', .2),
                    (c[8] + .05, c[9] - .05, '2. Hep aynı saat', 'düzeni bilince kolaylaşır', .2),
                    (c[9] + .05, c[10] - .05, '3. Otomatik oynatma', 'kapalı olsun', .2),
                    (c[10] + .05, c[11] - .05, 'Yine de ağlarsa', 'az konuş, sakin kal', .2),
                    (c[11] + .05, c[12] - .05, 'Endişen varsa', 'çocuk doktoruna danış', .2),
                    (c[12] + .05, son, 'Bir tanıdığına gönder', 'o da öğrensin', .2)],
        'altyazi_y': .8,
        'cues': cues,
    }
