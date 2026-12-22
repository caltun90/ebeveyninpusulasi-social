# Her akşam yatma savaşı mı? (Bu normal mi?). Çizgi stili, kütüphane.
# Kütüphanede yatak bileti ve tablet yok: ef_bilet ve ef_tablet ile kodla çizilir (kalın kahve kontür, düz renk).
import math
import numpy as np
import cv2
from motor import Karakter as K, Plan

SALON, COCUK, MUTFAK, YEMEK = 'salon.jpg', 'cocuk-odasi.jpg', 'mutfak.jpg', 'yemek-odasi.jpg'
GECE, BANYO = 'gece-odasi.jpg', 'banyo.jpg'
YER = 1720
CX = 1720

KONTUR = (74, 44, 30)


def _bindir(over, lay, a):
    lay = lay.copy()
    lay[..., 3] = (lay[..., 3].astype(np.float32) * a).astype(np.uint8)
    m = lay[..., 3:4].astype(np.float32) / 255
    return (over * (1 - m) + lay * m).astype(np.uint8)


def _yerel(x, y, aci, cam):
    ang = math.radians(aci)
    def P(px, py):
        q = np.array([[x + px * math.cos(ang) - py * math.sin(ang), y + px * math.sin(ang) + py * math.cos(ang)]], np.float32)
        return cam(q)[0] if cam else q[0]
    return P, lambda pts: np.array([P(*p) for p in pts], np.int32)


def ef_bilet(over, t, t0, t1, xy, w=200, cam=None, git=None):
    """Ay ve yıldızlı sarı yatak bileti (dünya koordinatında merkez xy, genişlik w). git=(ta, tb, x, y): oraya süzülür."""
    if not (t0 <= t < t1): return
    a = min(1.0, (t - t0) / .2 if t0 > 0 else 1.0, (t1 - t) / .2)
    x, y = xy
    if git:
        ta, tb, gx, gy = git
        u = min(1.0, max(0.0, (t - ta) / max(.01, tb - ta)))
        u = u * u * (3 - 2 * u)
        x, y = x + (gx - x) * u, y + (gy - y) * u - math.sin(math.pi * u) * 60
    y += math.sin(t * 2.6) * 6
    P, poly = _yerel(x, y, -6 + math.sin(t * 1.8) * 3, cam)
    hw, hh, r = w / 2, w * .29, w * .07
    # iki yanı yarım daire çentikli bilet
    pts = [(-hw, -hh), (hw, -hh)]
    pts += [(hw - r * math.cos(math.radians(d)), r * math.sin(math.radians(d))) for d in range(-90, 91, 15)]
    pts += [(hw, hh), (-hw, hh)]
    pts += [(-hw + r * math.cos(math.radians(d)), -r * math.sin(math.radians(d))) for d in range(-90, 91, 15)]
    olcek = float(np.linalg.norm(P(w, 0) - P(0, 0))) / w
    kal = max(3, int(w * .03 * olcek))
    lay = np.zeros_like(over)
    cv2.fillPoly(lay, [poly(pts)], (255, 214, 96, 255), cv2.LINE_AA)
    cv2.polylines(lay, [poly(pts)], True, KONTUR + (255,), kal, cv2.LINE_AA)
    # koparma çizgisi
    for i in range(5):
        yy = -hh * .72 + i * hh * .33
        cv2.line(lay, tuple(int(v) for v in P(hw * .42, yy)), tuple(int(v) for v in P(hw * .42, yy + hh * .17)), KONTUR + (255,), max(2, kal // 2), cv2.LINE_AA)
    # hilal
    ay = [(-hw * .3 + hh * .62 * math.cos(math.radians(d)), hh * .62 * math.sin(math.radians(d))) for d in range(50, 311, 10)]
    ic = [(-hw * .3 + hh * .27 + hh * .5 * math.cos(math.radians(d)), hh * .5 * math.sin(math.radians(d))) for d in range(290, 69, -10)]
    cv2.fillPoly(lay, [poly(ay + ic)], (46, 122, 128, 255), cv2.LINE_AA)
    # yıldızlar
    for sx, sy, sr in ((hw * .1, -hh * .15, hh * .27), (hw * .7, 0, hh * .25)):
        yl = [(sx + (sr if i % 2 == 0 else sr * .45) * math.sin(i * math.pi / 5), sy - (sr if i % 2 == 0 else sr * .45) * math.cos(i * math.pi / 5)) for i in range(10)]
        cv2.fillPoly(lay, [poly(yl)], (255, 250, 232, 255), cv2.LINE_AA)
        cv2.polylines(lay, [poly(yl)], True, KONTUR + (255,), max(2, kal // 2), cv2.LINE_AA)
    over[...] = _bindir(over, lay, a)


def ef_tablet(over, t, t0, t1, xy, w=170, cam=None, kapan=1e9):
    """Tablet (dünya koordinatında merkez xy). kapan anında ekranı kararır."""
    if not (t0 <= t < t1): return
    a = min(1.0, (t - t0) / .2, (t1 - t) / .2)
    P, poly = _yerel(xy[0], xy[1], math.sin(t * 1.9) * 1.5, cam)
    hw, hh, e = w / 2, w * .36, w * .07
    kal = max(3, int(np.linalg.norm(P(0, 0) - P(w * .03, 0))))
    u = min(1.0, max(0.0, (t - kapan) / .2))
    def renk(c, k=(30, 38, 50)):
        return tuple(int(p + (q - p) * u) for p, q in zip(c, k)) + (255,)
    lay = np.zeros_like(over)
    govde = poly([(-hw, -hh), (hw, -hh), (hw, hh), (-hw, hh)])
    cv2.fillPoly(lay, [govde], (52, 60, 72, 255), cv2.LINE_AA)
    cv2.polylines(lay, [govde], True, KONTUR + (255,), kal, cv2.LINE_AA)
    cv2.fillPoly(lay, [poly([(-hw + e, -hh + e), (hw - e, -hh + e), (hw - e, hh - e), (-hw + e, hh - e)])], renk((120, 205, 235)), cv2.LINE_AA)
    cv2.fillPoly(lay, [poly([(-w * .08, -w * .1), (w * .11, 0), (-w * .08, w * .1)])], renk((255, 255, 255)), cv2.LINE_AA)
    over[...] = _bindir(over, lay, a)


def kur(s):
    W = s.W
    L = [ln['start'] for ln in s.lines]
    son = s.dur + .45
    c = [0.0] + [l - .05 for l in L[1:]] + [son]
    s1, s2 = W('sonra', 1) - .05, W('sonra', 2) - .05   # ikinci satırın üç bahanesi

    H = {'anne': {'cokme': 760, 'konus': 1120, 'dur': 1120, 'dusunceli': 1120},
         'baba': {'cokme': 780, 'dur': 1150},
         'okuloncesi': {'dur': 760, 'uzgun': 740}}

    def k(ad, poz, x, y=YER, **kw):
        return K(ad, poz, x=x, y=y, h=kw.pop('h', H[ad][poz]), **kw)

    def bilet(t0, t1, xy, **kw):
        return lambda o, t, cam: ef_bilet(o, t, t0, t1, xy, cam=cam, **kw)

    P = []
    # 0) Kanca: gece odasında tavşanına sarılmış, uyumak istemeyen kız.
    P.append(Plan(c[0], c[1], GECE, [(0, CX, 1205, 1.38), (c[1], CX, 1215, 1.5)],
                  karakterler=[k('okuloncesi', 'uzgun', CX)]))
    # 1) Üç bahane: su (mutfak), tuvalet (banyo), masal (gece odası).
    P.append(Plan(c[1], s1, MUTFAK, [(c[1], 2300, 1205, 1.38), (s1, 2320, 1205, 1.45)],
                  karakterler=[k('okuloncesi', 'dur', 2300)]))
    P.append(Plan(s1, s2, BANYO, [(s1, 1900, 1205, 1.38), (s2, 1920, 1205, 1.45)],
                  karakterler=[k('okuloncesi', 'dur', 1900)]))
    P.append(Plan(s2, c[2], GECE, [(s2, CX - 260, 1205, 1.38), (c[2], CX - 280, 1205, 1.45)],
                  karakterler=[k('okuloncesi', 'uzgun', CX - 270)]))
    # 2) Yalnız değilsin: anne düşünceli, kız yanında.
    P.append(Plan(c[2], c[3], SALON, [(c[2], CX, 1000, 1.06), (c[3], CX, 1000, 1.1)],
                  karakterler=[k('anne', 'dusunceli', CX - 200), k('okuloncesi', 'dur', CX + 200)]))
    # 3) Neden: kendini frenlemeyi öğreniyor.
    P.append(Plan(c[3], c[4], COCUK, [(c[3], CX, 1205, 1.38), (c[4], CX, 1205, 1.46)],
                  karakterler=[k('okuloncesi', 'dur', CX)]))
    # 4) İpucu 1: aynı saat, aynı sıra. Banyoda baba ve kız.
    P.append(Plan(c[4], c[5], BANYO, [(c[4], 1600, 1000, 1.06), (c[5], 1600, 1000, 1.1)],
                  karakterler=[k('baba', 'dur', 1390), k('okuloncesi', 'dur', 1810)]))
    # 5) İpucu 2: ekranlar kapanır.
    P.append(Plan(c[5], c[6], SALON, [(c[5], CX, 1205, 1.3), (c[6], CX, 1205, 1.36)],
                  karakterler=[k('okuloncesi', 'dur', CX - 140)],
                  efektler=[lambda o, t, cam: ef_tablet(o, t, c[5], c[6], (CX + 190, 1420), w=230, cam=cam, kapan=W('kapat'))]))
    # 6) İpucu 3: yatak bileti. Anne diz çökmüş, bilet anneden kıza gider.
    P.append(Plan(c[6], c[7], GECE, [(c[6], CX, 1300, 1.12), (c[7], CX, 1310, 1.2)],
                  karakterler=[k('anne', 'cokme', CX - 230), k('okuloncesi', 'dur', CX + 210)],
                  efektler=[bilet(W('yatak') - .15, c[7], (CX - 10, 1330), w=210)]))
    # 7) Bir bilet, bir çıkış.
    P.append(Plan(c[7], c[8], GECE, [(c[7], CX + 60, 1205, 1.3), (c[8], CX + 60, 1205, 1.4)],
                  karakterler=[k('okuloncesi', 'dur', CX - 80)],
                  efektler=[bilet(c[7], c[8], (CX + 240, 1400), w=230)]))
    # 8) Bileti verir, yine kalkarsa sakince yatağa: baba diz çökmüş.
    P.append(Plan(c[8], c[9], GECE, [(c[8], CX, 1300, 1.12), (c[9], CX, 1310, 1.2)],
                  karakterler=[k('baba', 'cokme', CX - 230), k('okuloncesi', 'dur', CX + 210)],
                  efektler=[bilet(c[8], W('yine') + .1, (CX + 60, 1410), w=190, git=(W('kullanınca'), W('verir'), CX - 60, 1330))]))
    # 9) Araştırma.
    P.append(Plan(c[9], c[10], COCUK, [(c[9], CX + 40, 1205, 1.3), (c[10], CX + 40, 1205, 1.38)],
                  karakterler=[k('okuloncesi', 'dur', CX - 100)],
                  efektler=[bilet(c[9], c[10], (CX + 220, 1400), w=210)]))
    # 10) Üç ay sonra.
    P.append(Plan(c[10], c[11], GECE, [(c[10], CX, 1000, 1.06), (c[11], CX, 1000, 1.1)],
                  karakterler=[k('anne', 'dur', CX - 200), k('okuloncesi', 'dur', CX + 200)]))
    # 11) Doktor.
    P.append(Plan(c[11], c[12], SALON, [(c[11], CX, 1000, 1.06), (c[12], CX, 1000, 1.1)],
                  karakterler=[k('anne', 'konus', CX - 200), k('okuloncesi', 'dur', CX + 200)]))
    # 12) Gönder: kancadaki kadraja dön, kız artık sakin, bileti yanında.
    P.append(Plan(c[12], c[13], GECE, [(c[12], CX, 1215, 1.5), (c[13], CX, 1205, 1.38)],
                  karakterler=[k('okuloncesi', 'dur', CX)]))

    cues = [{'t': round(t, 3), 'type': 'whoosh'} for t in sorted(c[1:-1] + [s1, s2])]
    return {
        'planlar': P,
        'sure': son,
        'kapak': {'ust': 'her akşam', 'dev': 'yatma savaşı', 'alt': 'mı?', 'until': c[1] - .05, 'y': .2},
        'kartlar': [(c[1] + .05, s1 - .05, '"Su istiyorum"', 'bahane 1', .2),
                    (s1 + .05, s2 - .05, '"Tuvaletim geldi"', 'bahane 2', .2),
                    (s2 + .05, c[2] - .05, '"Bir masal daha"', 'bahane 3', .2),
                    (W('en') - .1, c[3] - .05, 'Çok yaygın', 'en sık 3-6 yaşta', .2),
                    (W('frenlemeyi') - .1, c[4] - .05, 'Kendini durdurmayı', 'henüz öğreniyor', .2),
                    (c[4] + .05, c[5] - .05, '1. Hep aynı sıra', 'banyo, pijama, masal', .2),
                    (c[5] + .05, c[6] - .05, '2. Ekranları kapat', 'yatmadan 1 saat önce', .2),
                    (c[6] + .05, c[7] - .05, '3. Yatak bileti', 'her gece bir tane', .2),
                    (W('yalnızca') - .1, c[8] - .05, '1 bilet = 1 çıkış', 'su, tuvalet, sarılma', .2),
                    (W('yine') - .1, c[9] - .05, 'Yine kalkarsa', 'sakince yatağına', .2),
                    (c[9] + .05, c[10] - .05, 'Araştırma, 2007', '19 çocuk, 3-6 yaş', .2),
                    (c[10] + .05, W('kullanmadan') - .1, '3 ay sonra', 'düzen sürüyordu', .2),
                    (W('kullanmadan') - .05, c[11] - .05, 'Kaynak', 'NHS, J. Pediatr. Psychol. (2007)', .2),
                    (c[11] + .05, c[12] - .05, 'Endişen varsa', 'çocuk doktoruna danış', .2),
                    (c[12] + .05, son, 'Bir tanıdığına gönder', 'o da öğrensin', .2)],
        'altyazi_y': .8,
        'cues': cues,
    }
