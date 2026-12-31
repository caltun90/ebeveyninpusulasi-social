# "Sıkıldım" diyorsa hemen eğlendirme (Çocuğun aslında şunu demek istiyor). Çizgi stili, kütüphane.
# Kodla çizilenler: ef_dusunce (soru işaretli düşünce balonu), ef_balon, ef_kavanoz (taburede fikir kavanozu, kâğıt çekilir),
# ef_tablet, ef_roket (karton kutu; 'ucus' anında kanat, pencere, alev ve yıldızlarla uzay gemisine dönüşür).
import math
import numpy as np
import cv2
from motor import Karakter as K, Plan, ease, etiket_img, over_paste

SALON, COCUK, MUTFAK, SINIF, PARK, YEMEK = ('salon.jpg', 'cocuk-odasi.jpg', 'mutfak.jpg', 'sinif.jpg', 'park.jpg', 'yemek-odasi.jpg')
YER, CX, MX = 1720, 1720, 1800
KONTUR = (74, 44, 30)
KREM, KIRMIZI, SARI, TEAL = (255, 250, 238), (222, 84, 70), (246, 190, 60), (64, 150, 140)
CAM = (214, 238, 242)
KARTON, KARTON_K = (222, 172, 112), (188, 134, 80)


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


def ef_dusunce(over, t, t0, t1, xy, w=430, cam=None):
    """Düşünce balonu: top, kalem, küp ve büyük soru işareti."""
    if not (t0 <= t < t1): return
    k = _Kalem(over, cam, xy[0], xy[1] + math.sin(t * 2) * 6, w * (.6 + .4 * ease((t - t0) / .3)))
    k.daire(-.36, .43, .045, KREM); k.daire(-.28, .33, .07, KREM)
    k.dolu([((.5 + .035 * math.cos(9 * a)) * math.cos(a), (.3 + .03 * math.cos(9 * a)) * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 160, endpoint=False)], KREM)
    k.daire(-.27, -.06, .085, KIRMIZI); k.cizgi([(-.35, -.08), (-.27, -.04), (-.19, -.08)], KREM, 1.4)
    k.dolu([(-.2, .07), (-.06, .07), (-.06, .2), (-.2, .2)], TEAL)
    k.dolu([(.23, .12), (.33, -.12), (.385, -.1), (.285, .145), (.235, .19)], SARI)
    k.cizgi([(.07 + .1 * math.cos(a), -.08 + .09 * math.sin(a)) for a in np.linspace(-math.pi, math.pi * .45, 24)] + [(.07, .04), (.07, .08)], KIRMIZI, 3.4)
    k.daire(.07, .15, .02, KIRMIZI)
    _bindir(over, k.lay)


KAGIT = [(-.17, -.12, 20, SARI), (.08, -.1, -15, KIRMIZI), (.18, -.2, 35, KREM), (-.05, -.24, -30, TEAL), (-.18, -.32, 10, KREM), (.12, -.36, -12, SARI)]


def _kagit(k, x, y, d, renk, b=.075):
    c, s = math.cos(math.radians(d)), math.sin(math.radians(d))
    k.dolu([(x + a * c - e * s, y + a * s + e * c) for a, e in [(-b, -b * .6), (b, -b * .6), (b, b * .6), (-b, b * .6)]], renk)


def ef_kavanoz(over, t, t0, t1, xy, w=300, cam=None, cek=None):
    """Taburede cam kavanoz, içinde renkli kâğıtlar. cek: bir kâğıt yukarı çıkar."""
    if not (t0 <= t < t1): return
    k = _Kalem(over, cam, xy[0], xy[1], w)
    for x in (-.36, .36): k.dolu([(x - .05, .1), (x + .05, .1), (x * 1.15 + .05, .8), (x * 1.15 - .05, .8)], (180, 122, 70))
    k.dolu([(-.52, -.02), (.52, -.02), (.52, .11), (-.52, .11)], (222, 164, 98))
    k.dolu([(-.3, -.5), (-.22, -.6), (.22, -.6), (.3, -.5), (.3, -.06), (.25, -.02), (-.25, -.02), (-.3, -.06)], CAM)
    for p in KAGIT: _kagit(k, *p)
    k.dolu([(-.25, -.69), (.25, -.69), (.25, -.6), (-.25, -.6)], CAM)
    k.cizgi([(-.24, -.48), (-.24, -.2)], (255, 255, 255), 1.5)
    if cek is not None and t >= cek:
        u = ease((t - cek) / .6)
        _kagit(k, .0, -.7 - .4 * u, -8 + 6 * math.sin(t * 5), KREM, .09 + .07 * u)
        if u > .6: k.cizgi([(-.07, -.72 - .4 * u), (.07, -.74 - .4 * u)], TEAL, 1.3)
    _bindir(over, k.lay)


def ef_roket(over, t, t0, t1, yol, w=430, cam=None, ucus=None):
    """Karton kutunun ön yüzü (merkez). ucus: pencere, kanatlar, alev ve yıldızlar açılır."""
    if not (t0 <= t < t1): return
    x, y = _yer(yol, t)
    u = 0 if ucus is None else ease((t - ucus) / .35)
    k = _Kalem(over, cam, x, y, w)
    if u > .02:
        for i, (a, b) in enumerate([(-.86, -1.05), (.88, -.95), (-.82, -.3), (.86, -.2), (-.62, -1.5), (.62, -1.48)]):
            r = .075 * u * (1 + .25 * math.sin(t * 6 + i * 1.7))
            k.dolu([(a + r * (1 if j % 2 == 0 else .45) * math.sin(j * math.pi / 5), b - r * (1 if j % 2 == 0 else .45) * math.cos(j * math.pi / 5)) for j in range(10)], SARI)
        f = u * (.26 + .06 * math.sin(t * 31))
        for a in (-.24, .24):
            k.dolu([(a - .13, .3), (a + .13, .3), (a + .05, .3 + f * .7), (a, .3 + f), (a - .05, .3 + f * .7)], (240, 130, 50))
            k.dolu([(a - .06, .3), (a + .06, .3), (a, .3 + f * .55)], SARI)
        for e in (-1, 1): k.dolu([(e * .46, -.12), (e * (.46 + .24 * u), .18), (e * (.46 + .24 * u), .38), (e * .44, .3)], KIRMIZI)
    k.dolu([(-.5, -.34), (-.66, -.2), (-.62, -.14), (-.48, -.28)], KARTON_K); k.dolu([(.5, -.34), (.66, -.2), (.62, -.14), (.48, -.28)], KARTON_K)
    k.dolu([(-.5, -.34), (.5, -.34), (.46, .34), (-.46, .34)], KARTON)
    k.dolu([(-.06, -.34), (.06, -.34), (.06, -.16 - .02 * u), (-.06, -.16 - .02 * u)], (238, 206, 152))
    if u > .02: k.daire(0, .06, .17 * u, TEAL); k.daire(0, .06, .11 * u, CAM)
    _bindir(over, k.lay)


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


def kur(s):
    W = s.W
    L = [ln['start'] for ln in s.lines]
    son = s.dur + .45
    c = [0.0] + [l - .05 for l in L[1:]] + [son]
    m1, m5 = W('anne') - .05, W('serbest') - .05
    H = {'anne': {'cokme': 760, 'konus': 1120, 'dur': 1120, 'dusunceli': 1120}, 'baba': {'cokme': 780},
         'okul': {'dur': 880, 'uzgun': 860}, 'okuloncesi': {'dur': 640}}

    def k(ad, poz, x, y=YER, **kw):
        p = poz if isinstance(poz, str) else poz[0][1]
        return K(ad, poz, x=x, y=y, h=kw.pop('h', H[ad][p]), **kw)

    def ef(f, *a, **kw): return lambda o, t, cam: f(o, t, *a, cam=cam, **kw)

    P = []
    # 0) Kanca: çocuk odasında oğlan, elleri başında.
    P.append(Plan(c[0], c[1], COCUK, [(0, CX, 1000, 1.32), (c[1], CX, 1000, 1.42)], karakterler=[k('okul', 'uzgun', CX)]))
    # 1) Oda oyuncak dolu / annenin peşinde.
    P.append(Plan(c[1], m1, COCUK, [(c[1], CX - 120, 1100, 1.05), (m1, CX + 60, 1100, 1.1)], karakterler=[k('okul', 'uzgun', CX)]))
    P.append(Plan(m1, c[2], MUTFAK, [(m1, MX, 905, 1.07), (c[2], MX, 905, 1.1)],
                  karakterler=[k('anne', 'dusunceli', MX - 210), k('okul', 'uzgun', MX + 220, giris=('sag', m1))],
                  efektler=[ef(ef_balon, W('çok', 1) - .05, c[2], (MX + 170, 700), 'çok sıkıldım!', size=50)]))
    # 2) Aslında: düşünce balonu.
    P.append(Plan(c[2], c[3], COCUK, [(c[2], CX, 1130, 1.16), (c[3], CX, 1140, 1.22)],
                  karakterler=[k('okul', 'dur', CX - 170)], efektler=[ef(ef_dusunce, W('bir', 1) - .15, c[3], (CX + 195, 940), w=350)]))
    # 3) Tanım: parkta tek başına.
    P.append(Plan(c[3], c[4], PARK, [(c[3], CX - 60, 1130, 1.3), (c[4], CX + 40, 1140, 1.38)], karakterler=[k('okul', 'uzgun', CX)]))
    # 4) Boşluğu hep sen doldurursan.
    P.append(Plan(c[4], c[5], SALON, [(c[4], CX, 1250, 1.12), (c[5], CX, 1260, 1.18)],
                  karakterler=[k('anne', 'cokme', CX - 220), k('okul', 'dur', CX + 210)]))
    # 5) Araştırma: sınıf / park.
    P.append(Plan(c[5], m5, SINIF, [(c[5], CX, 1200, 1.14), (m5, CX, 1210, 1.2)],
                  karakterler=[k('okul', 'dur', CX - 190, y=1780), k('okuloncesi', 'dur', CX + 210, y=1780)]))
    P.append(Plan(m5, c[6], PARK, [(m5, CX, 1060, 1.26), (c[6], CX, 1060, 1.33)], karakterler=[k('okul', 'dur', CX)]))
    # 6) İpucu 1.
    P.append(Plan(c[6], c[7], SALON, [(c[6], CX, 1250, 1.12), (c[7], CX, 1260, 1.18)],
                  karakterler=[k('anne', 'cokme', CX - 220), k('okul', [(c[6], 'uzgun'), (W('anlıyorum') - .05, 'dur')], CX + 210)]))
    # 7) İpucu 2.
    P.append(Plan(c[7], c[8], YEMEK, [(c[7], CX, 1250, 1.12), (c[8], CX, 1260, 1.18)],
                  karakterler=[k('baba', 'cokme', CX - 230), k('okul', 'dur', CX + 210)]))
    # 8) İpucu 3: fikir kavanozu.
    P.append(Plan(c[8], c[9], COCUK, [(c[8], CX, 1130, 1.18), (c[9], CX, 1130, 1.24)],
                  karakterler=[k('okul', 'dur', CX - 170)], efektler=[ef(ef_kavanoz, c[8], c[9], (CX + 190, 1430), w=300, cek=W('oradan') - .3)]))
    # 9) Tablet uzatma: gelir, geri gider.
    tb = W('yoksa') - .1
    P.append(Plan(c[9], c[10], SALON, [(c[9], CX, 1100, 1.2), (c[10], CX, 1100, 1.26)],
                  karakterler=[k('okul', 'dur', CX - 150)],
                  efektler=[ef(ef_tablet, c[9], c[10], [(c[9], CX + 560, 1330), (c[9] + .7, CX + 165, 1300), (tb, CX + 165, 1300), (tb + .7, CX + 620, 1360)], w=250)]))
    # 10) Bazen istediği sensin.
    P.append(Plan(c[10], c[11], COCUK, [(c[10], CX, 1250, 1.12), (c[11], CX, 1260, 1.2)],
                  karakterler=[k('anne', 'cokme', CX - 220), k('okul', 'dur', CX + 200)]))
    # 11) Kutu uzay gemisi olur.
    uc = W('uzay') - .1
    yk = 260
    P.append(Plan(c[11], c[12], SALON, [(c[11], CX, 1150, 1.14), (c[12], CX, 1130, 1.18)],
                  karakterler=[k('okul', 'dur', CX, yol=[(uc, CX, YER - 30), (uc + .9, CX, YER - 30 - yk)])],
                  efektler=[ef(ef_roket, c[11], c[12], [(uc, CX, YER - 175), (uc + .9, CX, YER - 175 - yk)], w=470, ucus=uc)]))
    # 12) Gönder: kancadaki kadraj, oğlan gülümsüyor.
    P.append(Plan(c[12], c[13], COCUK, [(c[12], CX, 1000, 1.42), (c[13], CX, 1000, 1.32)], karakterler=[k('okul', 'dur', CX)]))

    cues = [{'t': round(t, 3), 'type': 'whoosh'} for t in sorted(c[1:-1] + [m1, m5])]
    return {
        'planlar': P,
        'sure': son,
        'kapak': {'dev': '"sıkıldım"', 'ust': '', 'alt': 'diyorsa hemen eğlendirme', 'until': c[1] - .3, 'y': .17},
        'kartlar': [(W('bir', 1) - .1, c[3] - .05, '"Bir şey istiyorum,', 'ama ne, bulamadım."', .17),
                    (c[3] + .05, c[4] - .05, 'Kaynak', 'Eastwood ve ark., 2012', .17),
                    (c[4] + .05, c[5] - .05, 'Hep sen doldurursan', 'oyun kurmaya fırsat kalmaz', .2),
                    (c[5] + .05, m5 - .05, 'Colorado Üniv.', '6-7 yaş, 70 çocuk', .2),
                    (m5 + .05, c[6] - .05, 'Serbest zamanı çoksa', 'kendi işini daha iyi yönetti', .17),
                    (c[6] + .05, c[7] - .05, '1. Duyguyu kabul et', '"Zor, anlıyorum."', .2),
                    (c[7] + .05, c[8] - .05, '2. Fikir verme, sor', '"Sence ne yapabilirsin?"', .2),
                    (c[8] + .05, c[9] - .05, '3. Fikir kavanozu', 'sıkılınca oradan çeksin', .18),
                    (c[9] + .05, c[10] - .05, 'Tableti hemen', 'uzatma', .18),
                    (c[10] + .05, c[11] - .05, 'Bazen istediği sensin', '5 dakika yanına otur', .2),
                    (c[12] + .05, son, 'Bir tanıdığına gönder', 'o da öğrensin', .17)],
        'altyazi_y': .8,
        'cues': cues,
    }
