# "Bir kaşık daha" deme (Bunu söyleme, bunu söyle). Çizgi stili, kütüphane.
# Kütüphanede tabak yok: çorba kâsesi ve kaşık ef_tabak ile kodla çizilir (kalın kahve kontür, düz renk).
import math
import numpy as np
import cv2
from motor import Karakter as K, Plan

SALON, COCUK, MUTFAK, YEMEK = 'salon.jpg', 'cocuk-odasi.jpg', 'mutfak.jpg', 'yemek-odasi.jpg'
YER = 1720
CX = 1720

KONTUR = (74, 44, 30)


def ef_tabak(over, t, t0, t1, xy, w=150, cam=None, it=None, yemek=(236, 150, 60), kasik=True):
    """Masada bir kâse yemek (dünya koordinatında alt orta xy, genişlik w). it=(ta, tb, dx): ta-tb arasında dx kadar itilir."""
    if not (t0 <= t < t1): return
    a = min(1.0, (t - t0) / .2 if t0 > 0 else 1.0, (t1 - t) / .2)
    x, y = xy
    if it:
        ta, tb, dx = it
        u = min(1.0, max(0.0, (t - ta) / max(.01, tb - ta)))
        u = 1 - (1 - u) ** 3
        x += dx * u
    def P(px, py):
        q = np.array([[x + px, y + py]], np.float32)
        return cam(q)[0] if cam else q[0]
    def pt(px, py):
        return tuple(int(v) for v in P(px, py))
    def ax(rx, ry):
        p0, p1 = P(0, 0), P(rx, ry)
        return (max(1, int(abs(p1[0] - p0[0]))), max(1, int(abs(p1[1] - p0[1]))))
    lay = np.zeros_like(over)
    kal = max(3, int(np.linalg.norm(P(0, 0) - P(w * .035, 0))))
    hw = w / 2
    # tabak (altta geniş elips)
    cv2.ellipse(lay, pt(0, -w * .02), ax(hw * 1.25, w * .13), 0, 0, 360, (250, 246, 236, 255), -1, cv2.LINE_AA)
    cv2.ellipse(lay, pt(0, -w * .02), ax(hw * 1.25, w * .13), 0, 0, 360, KONTUR + (255,), kal, cv2.LINE_AA)
    # kâse gövdesi (yarım elips)
    govde = [P(hw * math.cos(math.radians(d)), -w * .28 + w * .38 * math.sin(math.radians(d))) for d in range(0, 181, 10)]
    govde = np.array(govde, np.int32)
    cv2.fillPoly(lay, [govde], (90, 170, 160, 255), cv2.LINE_AA)
    cv2.polylines(lay, [govde], True, KONTUR + (255,), kal, cv2.LINE_AA)
    # kâse ağzı ve içindeki yemek
    cv2.ellipse(lay, pt(0, -w * .28), ax(hw, w * .12), 0, 0, 360, (240, 236, 226, 255), -1, cv2.LINE_AA)
    cv2.ellipse(lay, pt(0, -w * .27), ax(hw * .84, w * .085), 0, 0, 360, yemek + (255,), -1, cv2.LINE_AA)
    cv2.ellipse(lay, pt(0, -w * .28), ax(hw, w * .12), 0, 0, 360, KONTUR + (255,), kal, cv2.LINE_AA)
    # buhar
    for i, ox in enumerate((-.2, .15)):
        ph = t * 2.2 + i * 1.7
        pts = np.array([P(w * ox + math.sin(ph + s * 3) * w * .05, -w * .42 - s * w * .35) for s in np.linspace(0, 1, 8)], np.int32)
        cv2.polylines(lay, [pts], False, (255, 255, 255, 170), max(2, kal - 1), cv2.LINE_AA)
    if kasik:
        sap = np.array([P(hw * .35, -w * .3), P(hw * 1.15, -w * .62)], np.int32)
        cv2.line(lay, tuple(sap[0]), tuple(sap[1]), KONTUR + (255,), kal + 3, cv2.LINE_AA)
        cv2.line(lay, tuple(sap[0]), tuple(sap[1]), (200, 205, 210, 255), max(2, kal - 1), cv2.LINE_AA)
    lay[..., 3] = (lay[..., 3].astype(np.float32) * a).astype(np.uint8)
    m = lay[..., 3:4].astype(np.float32) / 255
    over[...] = (over * (1 - m) + lay * m).astype(np.uint8)


def kur(s):
    W = s.W
    L = [ln['start'] for ln in s.lines]
    son = s.dur + .45
    c = [0.0] + [l - .05 for l in L[1:]] + [son]

    H = {'anne': {'cokme': 760, 'konus': 1120, 'dur': 1120},
         'baba': {'cokme': 780, 'dur': 1150},
         'okuloncesi': {'dur': 760, 'uzgun': 740},
         'yurumeye': {'dur': 560, 'ofke': 560}}

    def k(ad, poz, x, y=YER, **kw):
        p = poz if isinstance(poz, str) else poz[0][1]
        return K(ad, poz, x=x, y=y, h=kw.pop('h', H[ad][p]), **kw)

    def tabak(t0, t1, xy, **kw):
        return lambda o, t, cam: ef_tabak(o, t, t0, t1, xy, cam=cam, **kw)

    MASA = 1238   # yemek odası masasının ön kenarı (dünya y)
    MMASA = 1060  # mutfaktaki küçük masanın üstü
    P = []
    # 0) Kanca: yemek odasında 2 yaşındaki oğlan kızgın, masadaki kâseyi itiyor.
    P.append(Plan(c[0], c[1], YEMEK, [(0, CX + 20, 1300, 1.42), (c[1], CX + 30, 1310, 1.5)],
                  karakterler=[k('yurumeye', 'ofke', CX - 110)],
                  efektler=[tabak(c[0], c[1], (CX + 150, MASA), w=140, it=(W('itiyorsa') - .1, W('itiyorsa') + .35, 110))]))
    # 1) Israr ters teper: anne anlatıyor, oğlan kızgın.
    P.append(Plan(c[1], c[2], YEMEK, [(c[1], CX, 1150, 1.06), (c[2], CX, 1150, 1.1)],
                  karakterler=[k('anne', 'konus', CX - 200), k('yurumeye', 'ofke', CX + 200)]))
    # 2) Araştırma: mutfakta 4-5 yaşında kız, küçük masada çorba.
    P.append(Plan(c[2], c[3], MUTFAK, [(c[2], 2420, 1130, 1.35), (c[3], 2450, 1130, 1.42)],
                  karakterler=[k('okuloncesi', 'dur', 2250)],
                  efektler=[tabak(c[2], c[3], (2680, MMASA), w=130)]))
    # 3) Baskı yokken daha çok yediler: yemek odasında kız, kâse yanında.
    P.append(Plan(c[3], c[4], YEMEK, [(c[3], CX - 60, 1140, 1.4), (c[4], CX - 60, 1140, 1.47)],
                  karakterler=[k('okuloncesi', 'dur', CX - 170)],
                  efektler=[tabak(c[3], c[4], (CX + 70, MASA), w=130, yemek=(240, 190, 70))]))
    # 4) Baskı varken şikâyet beş kat: mutfakta kız üzgün.
    P.append(Plan(c[4], c[5], MUTFAK, [(c[4], 2440, 1140, 1.4), (c[5], 2440, 1140, 1.47)],
                  karakterler=[k('okuloncesi', 'uzgun', 2260, hareket='titre')],
                  efektler=[tabak(c[4], c[5], (2680, MMASA), w=130)]))
    # 5) On deneme ve fazlası: çocuk odasında oğlan.
    P.append(Plan(c[5], c[6], COCUK, [(c[5], CX, 1300, 1.38), (c[6], CX, 1310, 1.45)],
                  karakterler=[k('yurumeye', 'dur', CX)]))
    # 6) Bugün yememesi hiç sevmeyeceği demek değil: salonda anne diz çökmüş, oğlan.
    P.append(Plan(c[6], c[7], SALON, [(c[6], CX, 1320, 1.12), (c[7], CX, 1330, 1.2)],
                  karakterler=[k('anne', 'cokme', CX - 220), k('yurumeye', 'dur', CX + 190)]))
    # 7) Bunu söyle: yemek odasında anne diz çökmüş, oğlan.
    P.append(Plan(c[7], c[8], YEMEK, [(c[7], CX, 1330, 1.12), (c[8], CX, 1340, 1.2)],
                  karakterler=[k('anne', 'cokme', CX - 220), k('yurumeye', 'dur', CX + 190)]))
    # 8) İpucu 1: sevdiğinin yanına biraz yeni. Mutfakta anne ve oğlan, masada kâse.
    P.append(Plan(c[8], c[9], MUTFAK, [(c[8], 2330, 1000, 1.08), (c[9], 2350, 1000, 1.1)],
                  karakterler=[k('anne', 'dur', 2060), k('yurumeye', 'dur', 2380)],
                  efektler=[tabak(c[8], c[9], (2680, MMASA), w=130, yemek=(130, 190, 90))]))
    # 9) İpucu 2: birlikte ye. Yemek odasında baba ve oğlan.
    P.append(Plan(c[9], c[10], YEMEK, [(c[9], CX, 960, 1.08), (c[10], CX, 960, 1.1)],
                  karakterler=[k('baba', 'dur', CX - 250), k('yurumeye', 'dur', CX + 220)]))
    # 10) İpucu 3: ödüle çevirme. Salonda anne anlatıyor, kız dinliyor.
    P.append(Plan(c[10], c[11], SALON, [(c[10], CX, 1000, 1.08), (c[11], CX, 1000, 1.1)],
                  karakterler=[k('anne', 'konus', CX - 200), k('okuloncesi', 'dur', CX + 200)]))
    # 11) Büyüme yavaşlar, iştah azalır: çocuk odasında oğlan.
    P.append(Plan(c[11], c[12], COCUK, [(c[11], CX - 40, 1300, 1.38), (c[12], CX - 40, 1310, 1.45)],
                  karakterler=[k('yurumeye', 'dur', CX - 40)]))
    # 12) Endişen varsa doktora: salonda anne anlatıyor, oğlan.
    P.append(Plan(c[12], c[13], SALON, [(c[12], CX - 20, 1000, 1.08), (c[13], CX - 20, 1000, 1.1)],
                  karakterler=[k('anne', 'konus', CX - 250), k('yurumeye', 'dur', CX + 230)]))
    # 13) Gönder: kancadaki kadraja dön, oğlan artık sakin, kâse yerinde.
    P.append(Plan(c[13], c[14], YEMEK, [(c[13], CX + 30, 1310, 1.5), (c[14], CX + 20, 1300, 1.42)],
                  karakterler=[k('yurumeye', 'dur', CX - 110)],
                  efektler=[tabak(c[13], c[14], (CX + 150, MASA), w=140)]))

    cues = [{'t': round(t, 3), 'type': 'whoosh'} for t in c[1:-1]]
    return {
        'planlar': P,
        'sure': son,
        'kapak': {'ust': 'tabağı itiyorsa', 'dev': '"bir kaşık daha"', 'alt': 'deme', 'until': c[1] - .05, 'y': .2},
        'kartlar': [(W('araştırmada') - .1, c[3] - .05, 'Penn State araştırması', '3-5 yaş, "Çorbanı bitir"', .2),
                    (W('yokken') - .1, c[4] - .05, 'Baskı yokken', 'daha çok yediler', .2),
                    (W('varken') - .1, c[5] - .05, 'Baskı varken', 'şikâyet 5 kat arttı', .2),
                    (W('deneme') - .1, c[6] - .05, '10 deneme ve fazlası', 'yeni tada alışmak için', .2),
                    (W('şunu') - .1, c[8] - .05, '"Ne kadar yiyeceğine', 'sen karar ver."', .2),
                    (c[8] + .05, c[9] - .05, '1. Tanıdık + yeni', 'sevdiğinin yanına biraz yeni', .42),
                    (c[9] + .05, c[10] - .05, '2. Birlikte ye', 'seni izleyerek öğrenir', .2),
                    (c[10] + .05, c[11] - .05, '3. Ödül yapma', 'tatlı pazarlığı yok', .2),
                    (c[11] + .05, W('azalması') - .1, 'İştah azalabilir', 'büyüme yavaşlar', .2),
                    (W('azalması') - .05, c[12] - .05, 'Kaynak', 'AAP, CDC, NHS, Appetite (2006)', .2),
                    (c[12] + .05, c[13] - .05, 'Endişen varsa', 'çocuk doktoruna danış', .2),
                    (c[13] + .05, son, 'Bir tanıdığına gönder', 'işine yarayabilir', .2)],
        'altyazi_y': .8,
        'cues': cues,
    }
