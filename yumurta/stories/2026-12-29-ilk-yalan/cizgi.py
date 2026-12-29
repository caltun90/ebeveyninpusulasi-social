# İlk yalanı söyledi diye panik yapma (Bu normal mi?). Çizgi stili, kütüphane.
# Kütüphanede olmayanlar kodla çizilir: ef_sut (dökülen süt + bardak), ef_deney (ters bardak, altında şekerler, tabure),
# ef_dusunce (içinde bardak olan düşünce balonu), ef_balon (konuşma balonu, cizik=True ile üstü çizilir).
import math
import numpy as np
import cv2
from motor import Karakter as K, Plan, ease, etiket_img, over_paste

SALON, COCUK, MUTFAK, SINIF = ('salon.jpg', 'cocuk-odasi.jpg', 'mutfak.jpg', 'sinif.jpg')
YER, CX, MX = 1720, 1720, 1800
KONTUR = (74, 44, 30)
KREM, KIRMIZI, SARI, TEAL = (255, 250, 238), (222, 84, 70), (246, 190, 60), (64, 150, 140)
CAM, SUT = (196, 228, 236), (252, 252, 250)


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


class _Kalem:
    """Merkezi (x, y), birimi w olan küçük çizim yardımcısı (açı derece)."""
    def __init__(self, over, cam, x, y, w, aci=0.0):
        self.lay, self.cam, self.x, self.y, self.w = np.zeros_like(over), cam, x, y, w
        self.c, self.s = math.cos(math.radians(aci)), math.sin(math.radians(aci))
        o = self.P([(0, 0), (1, 0)]); self.kal = max(4, int(np.linalg.norm(o[1] - o[0]) * .03))

    def P(self, pts):
        q = [(self.x + self.w * (a * self.c - b * self.s), self.y + self.w * (a * self.s + b * self.c)) for a, b in pts]
        return self.cam(np.array(q, np.float32)).astype(np.int32)

    def dolu(self, pts, renk):
        q = self.P(pts)
        cv2.fillPoly(self.lay, [q], renk + (255,), cv2.LINE_AA)
        cv2.polylines(self.lay, [q], True, KONTUR + (255,), self.kal, cv2.LINE_AA)

    def daire(self, cx, cy, r, renk):
        self.dolu([(cx + r * math.cos(i * math.pi / 18), cy + r * math.sin(i * math.pi / 18)) for i in range(36)], renk)

    def cizgi(self, pts, renk=KONTUR, kat=1.0):
        cv2.polylines(self.lay, [self.P(pts)], False, renk + (255,), max(3, int(self.kal * kat)), cv2.LINE_AA)


def ef_balon(over, t, t0, t1, xy, yazi='hayır!', cam=None, size=60, cizik=None):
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
    if cizik is not None and t >= cizik:            # üstü kırmızıyla çizilir
        u = ease((t - cizik) / .3); w2, h2 = im.shape[1] / 2 + 14, im.shape[0] / 2 - 4
        lay = np.zeros_like(over); p, q = (int(x - w2), int(y + h2)), (int(x - w2 + 2 * w2 * u), int(y + h2 - 2 * h2 * u))
        cv2.line(lay, p, q, (74, 44, 30, 255), 26, cv2.LINE_AA); cv2.line(lay, p, q, (222, 64, 52, 255), 15, cv2.LINE_AA)
        _bindir(over, lay)


def _bardak(k, dy=0.0, sut=0.0, ters=False):
    """Cam bardak (yerel birim, taban y=0). ters: ağzı aşağı."""
    ust, alt = (.17, .22) if ters else (.24, .18)
    k.dolu([(-ust, dy - .62), (ust, dy - .62), (alt, dy), (-alt, dy)], CAM)
    if sut > 0:
        g = alt + (ust - alt) * sut
        k.dolu([(-g + .03, dy - .62 * sut), (g - .03, dy - .62 * sut), (alt - .03, dy - .03), (-alt + .03, dy - .03)], SUT)
    k.cizgi([(-ust * .55, dy - .52), (-alt * .62, dy - .16)], (255, 255, 255), 1.3)


def ef_sut(over, t, t0, t1, xy, w=260, cam=None, dus=None, sil=None):
    """Yerde devrilmiş bardak ve süt birikintisi. dus: bardağın devrildiği an, sil: bezle silindiği an."""
    if not (t0 <= t < t1): return
    d = 1.0 if dus is None else ease((t - dus) / .28)
    g = 1.0 if dus is None else ease((t - dus - .15) / .7)
    if sil is not None: g *= 1 - ease((t - sil) / .9)
    if g > .03:
        k = _Kalem(over, cam, xy[0], xy[1], w * (.35 + .65 * g))
        k.dolu([(-.28 + (.62 + .07 * math.sin(3 * a + 1)) * math.cos(a), .05 + (.17 + .025 * math.sin(4 * a)) * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 60, endpoint=False)], SUT)
        k.cizgi([(-.62, .02), (-.42, -.03)], (214, 226, 232), 1.2)
        _bindir(over, k.lay)
    k = _Kalem(over, cam, xy[0] + w * .3, xy[1] + w * .06 - w * .14 * d, w * .8, -84 * d)
    _bardak(k, sut=0 if d > .5 else .8)
    _bindir(over, k.lay)
    if sil is not None and t >= sil - .3:
        s = math.sin((t - sil) * 11) * .22
        k = _Kalem(over, cam, xy[0] - w * .28 + s * w, xy[1] - w * .02, w, 0)
        k.dolu([(-.2, -.07), (-.05, -.12), (.17, -.08), (.21, .05), (.04, .1), (-.17, .07)], SARI)
        _bindir(over, k.lay)


def ef_dolu_bardak(over, t, t0, t1, xy, w=210, cam=None):
    if not (t0 <= t < t1): return
    k = _Kalem(over, cam, xy[0], xy[1], w); _bardak(k, sut=.78); _bindir(over, k.lay)


SEKER = [(-.15, -.05, KIRMIZI), (.0, -.06, SARI), (.14, -.05, TEAL), (-.08, -.15, SARI), (.07, -.15, KIRMIZI), (.0, -.24, TEAL)]
SAC = [(-.42, -.04), (-.2, -.05), (.4, -.03), (-.31, -.07), (.27, -.06), (.02, -.05)]


def ef_deney(over, t, t0, t1, xy, w=300, cam=None, kaldir=None):
    """Taburede ters bardak; kaldir anında yükselir, altındaki şekerler dağılır."""
    if not (t0 <= t < t1): return
    k = _Kalem(over, cam, xy[0], xy[1], w)
    for x in (-.36, .36): k.dolu([(x - .05, .1), (x + .05, .1), (x * 1.15 + .05, .85), (x * 1.15 - .05, .85)], (180, 122, 70))
    k.dolu([(-.52, -.02), (.52, -.02), (.52, .11), (-.52, .11)], (222, 164, 98))
    u = 0 if kaldir is None else ease((t - kaldir) / .45)
    if u > 0:
        for (x, y, r), (x2, y2) in zip(SEKER, SAC): k.daire(x + (x2 - x) * u, y + (y2 - y) * u, .065, r)
    _bindir(over, k.lay)
    k = _Kalem(over, cam, xy[0] + w * .12 * u, xy[1] - w * (.02 + .5 * u), w, 14 * u)
    k.dolu([(-.19, -.6), (.19, -.6), (.27, 0), (-.27, 0)], TEAL)
    k.cizgi([(-.12, -.5), (-.17, -.12)], (150, 212, 204), 1.6)
    _bindir(over, k.lay)


def ef_dusunce(over, t, t0, t1, xy, w=430, cam=None):
    """Düşünce balonu: içinde bardak ve soru işareti."""
    if not (t0 <= t < t1): return
    s = .6 + .4 * ease((t - t0) / .3)
    k = _Kalem(over, cam, xy[0], xy[1] + math.sin(t * 2) * 6, w * s)
    k.daire(-.36, .43, .045, KREM); k.daire(-.28, .33, .07, KREM)
    k.dolu([((.5 + .035 * math.cos(9 * a)) * math.cos(a), (.29 + .03 * math.cos(9 * a)) * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 160, endpoint=False)], KREM)
    k.dolu([(-.26, -.13), (-.12, -.13), (-.09, .12), (-.29, .12)], TEAL)
    k.cizgi([(.1 + .085 * math.cos(a), -.07 + .075 * math.sin(a)) for a in np.linspace(-math.pi, math.pi * .45, 24)] + [(.1, .035), (.1, .06)], KIRMIZI, 3)
    k.daire(.1, .13, .018, KIRMIZI)
    _bindir(over, k.lay)


def kur(s):
    W = s.W
    L = [ln['start'] for ln in s.lines]
    son = s.dur + .45
    c = [0.0] + [l - .05 for l in L[1:]] + [son]
    m1 = W('o', 1) - .05
    H = {'anne': {'cokme': 760, 'konus': 1120, 'dur': 1120, 'dusunceli': 1120}, 'baba': {'cokme': 780}, 'okuloncesi': {'dur': 640, 'uzgun': 640}}

    def k(ad, poz, x, y=YER, **kw):
        p = poz if isinstance(poz, str) else poz[0][1]
        return K(ad, poz, x=x, y=y, h=kw.pop('h', H[ad][p]), **kw)

    def ef(f, *a, **kw): return lambda o, t, cam: f(o, t, *a, cam=cam, **kw)

    P = []
    KY = 1650
    # 0) Kanca: mutfak, kızın yanında bardak devrilir.
    P.append(Plan(c[0], c[1], MUTFAK, [(0, MX, 1170, 1.3), (c[1], MX, 1180, 1.4)],
                  karakterler=[k('okuloncesi', 'dur', MX - 100, y=KY)],
                  efektler=[ef(ef_sut, 0, c[1], (MX + 215, 1560), w=250, dus=.35)]))
    # 1) Süt yerde, bardak devrilmiş / o ise "ben yapmadım".
    P.append(Plan(c[1], m1, MUTFAK, [(c[1], MX, 1400, 1.9), (m1, MX, 1410, 2.05)],
                  efektler=[ef(ef_sut, c[1], m1, (MX + 30, 1450), w=330)]))
    P.append(Plan(m1, c[2], MUTFAK, [(m1, MX, 1200, 1.36), (c[2], MX, 1210, 1.46)],
                  karakterler=[k('okuloncesi', 'dur', MX - 90, y=KY)],
                  efektler=[ef(ef_sut, m1, c[2], (MX + 215, 1560), w=240), ef(ef_balon, W('ben', 1) - .05, c[2], (MX + 20, 880), 'ben yapmadım!')]))
    # 2) Kızmadan önce: anne düşünür.
    P.append(Plan(c[2], c[3], MUTFAK, [(c[2], MX, 905, 1.08), (c[3], MX, 905, 1.13)], karakterler=[k('anne', 'dusunceli', MX)]))
    # 3) Deney: ters bardak.
    SY, BX, BY = 1770, CX + 190, 1480
    P.append(Plan(c[3], c[4], SINIF, [(c[3], CX, 1290, 1.24), (c[4], CX, 1300, 1.32)],
                  karakterler=[k('okuloncesi', 'dur', CX - 150, y=SY)], efektler=[ef(ef_deney, c[3], c[4], (BX, BY), w=280)]))
    # 4) Gizlice kaldırır, "ben kaldırmadım".
    P.append(Plan(c[4], c[5], SINIF, [(c[4], CX, 1290, 1.24), (c[5], CX, 1300, 1.32)],
                  karakterler=[k('okuloncesi', 'dur', CX - 150, y=SY)],
                  efektler=[ef(ef_deney, c[4], c[5], (BX, BY), w=280, kaldir=W('kaldıran') - .1), ef(ef_balon, W('ben', 2) - .05, c[5], (CX + 10, 1010), 'ben kaldırmadım!', size=54)]))
    # 5) Karşındakinin ne bildiğini düşünmek.
    P.append(Plan(c[5], c[6], COCUK, [(c[5], CX, 1200, 1.24), (c[6], CX, 1210, 1.3)],
                  karakterler=[k('okuloncesi', 'dur', CX - 170)], efektler=[ef(ef_dusunce, W('karşındakinin') - .15, c[6], (CX + 175, 1130), w=330)]))
    # 6) Dürüstlüğü seninle öğrenecek.
    P.append(Plan(c[6], c[7], SALON, [(c[6], CX, 1310, 1.14), (c[7], CX, 1320, 1.2)],
                  karakterler=[k('anne', 'cokme', CX - 220), k('okuloncesi', 'dur', CX + 220)]))
    # 7) Köşeye sıkıştırma.
    P.append(Plan(c[7], c[8], MUTFAK, [(c[7], MX, 905, 1.07), (c[8], MX, 905, 1.1)],
                  karakterler=[k('anne', 'konus', MX - 200), k('okuloncesi', 'uzgun', MX + 210)]))
    # 8) Birlikte silelim.
    P.append(Plan(c[8], c[9], MUTFAK, [(c[8], MX, 1310, 1.12), (c[9], MX, 1320, 1.18)],
                  karakterler=[k('anne', 'cokme', MX - 230, y=1650), k('okuloncesi', [(c[8], 'uzgun'), (W('gel') - .05, 'dur')], MX + 240, y=1650)],
                  efektler=[ef(ef_sut, c[8], c[9], (MX + 45, 1465), w=200, sil=W('silelim') - .35)]))
    # 9) Teşekkür et.
    P.append(Plan(c[9], c[10], SALON, [(c[9], CX, 1310, 1.14), (c[10], CX, 1320, 1.2)],
                  karakterler=[k('baba', 'cokme', CX - 220), k('okuloncesi', [(c[9], 'uzgun'), (W('teşekkür') - .1, 'dur')], CX + 230)]))
    # 10) Yalancı deme: söz çizilir.
    P.append(Plan(c[10], c[11], COCUK, [(c[10], CX, 1250, 1.34), (c[11], CX, 1260, 1.42)],
                  karakterler=[k('okuloncesi', 'uzgun', CX)],
                  efektler=[ef(ef_balon, W('yalancı') - .1, c[11], (CX + 10, 985), 'yalancı', cizik=W('deme') - .05)]))
    # 11) Doktor.
    P.append(Plan(c[11], c[12], SALON, [(c[11], CX, 905, 1.08), (c[12], CX, 905, 1.12)], karakterler=[k('anne', 'dur', CX)]))
    # 12) Gönder: kancadaki kadraj, yer temiz, bardak dolu.
    P.append(Plan(c[12], c[13], MUTFAK, [(c[12], MX, 1180, 1.4), (c[13], MX, 1170, 1.3)],
                  karakterler=[k('okuloncesi', 'dur', MX - 100, y=KY)], efektler=[ef(ef_dolu_bardak, c[12], c[13], (MX + 215, 1590), w=230)]))

    cues = [{'t': round(t, 3), 'type': 'whoosh'} for t in sorted(c[1:-1] + [m1])]
    return {
        'planlar': P,
        'sure': son,
        'kapak': {'ust': 'ilk yalanı söyledi', 'dev': 'panik', 'alt': 'yapma', 'until': c[1] - .3, 'y': .17},
        'kartlar': [(W('bu', 1) - .1, c[3] - .05, 'Bu yaşlarda', 'yalan çok yaygın', .2),
                    (c[3] + .05, c[4] - .05, 'Kaynak', 'Evans, Xu ve Lee, 2011', .2),
                    (W('beş', 2) - .1, c[5] - .05, "%87'si gizledi", 'kaldıran 5 yaşındakiler', .2),
                    (c[5] + .05, c[6] - .05, 'Yalan söylemek', 'karşındakini düşünmeyi gerektirir', .2),
                    (c[6] + .05, c[7] - .05, 'Zihni gelişiyor', 'dürüstlüğü seninle öğrenir', .2),
                    (c[7] + .05, c[8] - .05, '1. Köşeye sıkıştırma', 'cevabını bildiğin soruyla', .2),
                    (W('süt', 2) - .1, c[9] - .05, '"Süt dökülmüş,', 'gel birlikte silelim."', .2),
                    (c[9] + .05, c[10] - .05, '2. Teşekkür et', 'doğruyu söylediği için', .2),
                    (c[10] + .05, c[11] - .05, '3. "Yalancı" deme', 'buna kendisi de inanabilir', .15),
                    (c[11] + .05, c[12] - .05, 'Endişen varsa', 'çocuk doktoruna danış', .2),
                    (c[12] + .05, son, 'Bir tanıdığına gönder', 'o da öğrensin', .2)],
        'altyazi_y': .8,
        'cues': cues,
    }
