# "Oyuncağını paylaş" deme, bunu söyle (Bunu söyleme, bunu söyle). Çizgi stili, kütüphane.
# Kütüphanede olmayanlar kodla çizilir (kalın kahve kontür, düz renk): ef_araba (oyuncak araba), ef_cikartma (yıldız),
# ef_zamanlayici (mutfak zamanlayıcısı, zil çalınca titrer), ef_kutu (oyuncak kutusu), ef_gozyasi.
import math
import numpy as np
import cv2
from motor import Karakter as K, Plan, ease

SALON, COCUK, MUTFAK, PARK, SINIF, YEMEK = ('salon.jpg', 'cocuk-odasi.jpg', 'mutfak.jpg', 'park.jpg', 'sinif.jpg', 'yemek-odasi.jpg')
YER = 1720
CX = 1720
KONTUR = (74, 44, 30)
KREM, KIRMIZI, SARI, TEAL = (255, 250, 238), (222, 84, 70), (246, 190, 60), (64, 150, 140)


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


def ef_araba(over, t, t0, t1, yol, w=190, cam=None, aci=0.0):
    """Kırmızı oyuncak araba (merkez)."""
    if not (t0 <= t < t1): return
    k = _Kalem(over, cam, *_yer(yol, t), w, aci)
    k.dolu([(-.26, -.08), (-.16, -.32), (.16, -.32), (.28, -.08)], KIRMIZI)
    k.dolu([(-.17, -.1), (-.11, -.26), (-.02, -.26), (-.02, -.1)], (190, 228, 240))
    k.dolu([(.04, -.1), (.04, -.26), (.13, -.26), (.2, -.1)], (190, 228, 240))
    k.dolu([(-.5, -.04), (-.44, -.1), (.4, -.1), (.5, -.02), (.5, .16), (-.5, .16)], KIRMIZI)
    k.daire(.44, .02, .045, SARI)
    for x in (-.27, .27): k.daire(x, .17, .125, (70, 62, 66)); k.daire(x, .17, .05, KREM)
    _bindir(over, k.lay)


def ef_cikartma(over, t, t0, t1, yol, w=120, cam=None, faz=0.0):
    """Beyaz kenarlı yıldız çıkartma."""
    if not (t0 <= t < t1): return
    k = _Kalem(over, cam, *_yer(yol, t), w * (.7 + .3 * ease((t - t0) / .2)), math.sin(t * 2.4 + faz) * 8)
    yildiz = lambda r: [(r * (1 if i % 2 == 0 else .52) * math.sin(i * math.pi / 5), -r * (1 if i % 2 == 0 else .52) * math.cos(i * math.pi / 5)) for i in range(10)]
    k.dolu(yildiz(.64), KREM); k.dolu(yildiz(.46), SARI)
    _bindir(over, k.lay)


def ef_zamanlayici(over, t, t0, t1, xy, w=230, cam=None, zil=None, sure=4.0):
    """Teal mutfak zamanlayıcısı: kırmızı dilim küçülür, zil anında titrer ve ses çizgileri çıkar."""
    if not (t0 <= t < t1): return
    cal = zil is not None and t >= zil
    k = _Kalem(over, cam, xy[0], xy[1], w, math.sin(t * 60) * 5 if cal else 0)
    k.dolu([(-.06, -.6), (.06, -.6), (.06, -.44), (-.06, -.44)], TEAL)
    for x in (-.3, .3): k.dolu([(x - .06, .38), (x + .06, .38), (x * 1.25 + .05, .54), (x * 1.25 - .05, .54)], TEAL)
    k.daire(0, 0, .48, TEAL); k.daire(0, 0, .37, KREM)
    kalan = max(0.0, 1 - (t - t0) / max(.1, (zil or t1) - t0)) * 270
    if kalan > 2:
        k.dolu([(0, 0)] + [(.31 * math.sin(math.radians(d)), -.31 * math.cos(math.radians(d))) for d in np.linspace(0, kalan, 40)], KIRMIZI)
    for i in range(12):
        a = i * math.pi / 6; k.cizgi([(.29 * math.sin(a), -.29 * math.cos(a)), (.33 * math.sin(a), -.33 * math.cos(a))], kat=.8)
    k.daire(0, 0, .04, KONTUR)
    if cal:
        for d in (-60, -35, 35, 60):
            a = math.radians(d); k.cizgi([(.6 * math.sin(a), -.6 * math.cos(a)), (.74 * math.sin(a), -.74 * math.cos(a))], SARI, 2.2)
    _bindir(over, k.lay)


def ef_kutu(over, t, t0, t1, xy, w=300, cam=None, on=True):
    """Ahşap oyuncak kutusu. on=False: arka duvar ve iç (nesne arada kalır), on=True: ön yüz."""
    if not (t0 <= t < t1): return
    k = _Kalem(over, cam, xy[0], xy[1], w)
    if not on: k.dolu([(-.44, -.34), (.44, -.34), (.5, -.18), (-.5, -.18)], (142, 94, 58))
    else:
        k.dolu([(-.5, -.18), (.5, -.18), (.46, .36), (-.46, .36)], (222, 164, 98))
        k.cizgi([(-.48, .08), (.48, .08)], (180, 122, 70))
        k.dolu([(-.12, -.06), (.12, -.06), (.12, .02), (-.12, .02)], (142, 94, 58))
    _bindir(over, k.lay)


def ef_gozyasi(over, t, t0, t1, gozler, r=13, yol=60, cam=None):
    """Gözlerden yanağa süzülen damlalar (dünya koordinatı)."""
    if not (t0 <= t < t1): return
    lay = np.zeros_like(over)
    for i, (x, y) in enumerate(gozler):
        u = ((t - t0) / 1.2 + i * .45 + .35) % 1.0
        A = int(255 * max(0, min(1.0, u / .15, (1 - u) / .2)))
        rr = r * (.6 + .4 * min(1, u / .3)); yy = y + yol * u * u
        pts = [(x + rr * math.sin(math.radians(d)), yy - rr * math.cos(math.radians(d))) for d in range(50, 311, 10)] + [(x, yy - rr * 2.1)]
        q = np.array(cam(np.array(pts, np.float32)), np.int32)
        cv2.fillPoly(lay, [q], (120, 200, 240, A), cv2.LINE_AA); cv2.polylines(lay, [q], True, KONTUR + (A,), 4, cv2.LINE_AA)
    _bindir(over, lay)


def kur(s):
    W = s.W
    L = [ln['start'] for ln in s.lines]
    son = s.dur + .45
    c = [0.0] + [l - .05 for l in L[1:]] + [son]
    m1, m2 = W('sen') - .05, W('o', 1) - .05        # ikinci satırın üç görüntüsü
    ver = W('veren'); zil = W('zil')

    H = {'anne': {'cokme': 760, 'konus': 1120, 'dur': 1120, 'dusunceli': 1120},
         'baba': {'cokme': 780, 'dur': 1150},
         'okuloncesi': {'dur': 640, 'uzgun': 640}, 'yurumeye': {'dur': 540, 'ofke': 540}}

    def k(ad, poz, x, y=YER, **kw):
        p = poz if isinstance(poz, str) else poz[0][1]
        return K(ad, poz, x=x, y=y, h=kw.pop('h', H[ad][p]), **kw)

    def ef(f, *a, **kw): return lambda o, t, cam: f(o, t, *a, cam=cam, **kw)
    def yas(t0, t1, x, y=YER): return ef(ef_gozyasi, t0, t1, [(x - 24, y - 405), (x + 45, y - 405)])

    P = []
    # 0) Kanca: kız tavşanına sarılmış, vermek istemiyor.
    P.append(Plan(c[0], c[1], COCUK, [(0, CX, 1250, 1.4), (c[1], CX, 1260, 1.52)],
                  karakterler=[k('okuloncesi', 'uzgun', CX)]))
    # 1) Arkadaşı ağlıyor / sen mahcupsun / o ise tavşanına sarılmış.
    P.append(Plan(c[1], m1, COCUK, [(c[1], CX, 1330, 1.4), (m1, CX, 1335, 1.48)],
                  karakterler=[k('yurumeye', 'ofke', CX, hareket='titre')], efektler=[yas(c[1], m1, CX)]))
    P.append(Plan(m1, m2, COCUK, [(m1, CX, 905, 1.2), (m2, CX, 905, 1.24)], karakterler=[k('anne', 'dusunceli', CX)]))
    P.append(Plan(m2, c[2], COCUK, [(m2, CX, 1240, 1.55), (c[2], CX, 1230, 1.68)], karakterler=[k('okuloncesi', 'uzgun', CX)]))
    # 2) Bencillik değil: anne diz çökmüş.
    P.append(Plan(c[2], c[3], SALON, [(c[2], CX, 1310, 1.14), (c[3], CX, 1320, 1.2)],
                  karakterler=[k('anne', 'cokme', CX - 220), k('okuloncesi', 'uzgun', CX + 220)]))
    # 3) 3,5-4 yaş: parkta iki çocuk.
    P.append(Plan(c[3], c[4], PARK, [(c[3], CX, 1290, 1.16), (c[4], CX, 1300, 1.24)],
                  karakterler=[k('okuloncesi', 'dur', CX - 200), k('yurumeye', 'dur', CX + 210)]))
    # 4) Cornell deneyi: sınıf, yıldız çıkartma.
    SY = 1770
    P.append(Plan(c[4], c[5], SINIF, [(c[4], CX, 1300, 1.3), (c[5], CX, 1310, 1.38)],
                  karakterler=[k('okuloncesi', 'dur', CX - 90, y=SY)],
                  efektler=[ef(ef_cikartma, W('çocuklarla') - .1, c[5], (CX + 200, SY - 330), w=170)]))
    # 5) Kendi isteğiyle verir: çıkartma kızdan oğlana geçer.
    P.append(Plan(c[5], c[6], SINIF, [(c[5], CX, 1290, 1.16), (c[6], CX, 1300, 1.24)],
                  karakterler=[k('okuloncesi', 'dur', CX - 210, y=SY),
                               k('yurumeye', 'dur', CX + 210, y=SY, hop=45, yol=[(ver + .5, CX + 210, SY), (ver + .9, CX + 210, SY), (ver + 1.3, CX + 210, SY)])],
                  efektler=[ef(ef_cikartma, c[5], c[6], [(ver - .1, CX - 40, SY - 340), (ver + .5, CX + 210, SY - 625)], w=150)]))
    # 6) Zorunda bırakılan: kız üzgün, çıkartma elinden gitmiş.
    zor = W('zorunda')
    P.append(Plan(c[6], c[7], SINIF, [(c[6], CX, 1300, 1.34), (c[7], CX, 1310, 1.42)],
                  karakterler=[k('okuloncesi', 'uzgun', CX - 60, y=SY)],
                  efektler=[ef(ef_cikartma, c[6], c[7], [(zor, CX + 190, SY - 300), (zor + .7, CX + 620, SY - 420)], w=130)]))
    # 7) Bunu söyle: anne anlatır, kız rahatlar.
    P.append(Plan(c[7], c[8], SALON, [(c[7], CX, 1310, 1.14), (c[8], CX, 1320, 1.2)],
                  karakterler=[k('anne', 'cokme', CX - 220), k('okuloncesi', [(c[7], 'uzgun'), (W('sıra'), 'dur')], CX + 220)]))
    # 8) Oyununa doysun: kız arabayla oynuyor.
    P.append(Plan(c[8], c[9], COCUK, [(c[8], CX, 1300, 1.3), (c[9], CX, 1310, 1.38)],
                  karakterler=[k('okuloncesi', 'dur', CX - 110)],
                  efektler=[ef(ef_araba, c[8], c[9], [(c[8], CX + 130, YER - 40), (c[8] + 1.1, CX + 250, YER - 40), (c[8] + 2.2, CX + 130, YER - 40), (c[9], CX + 240, YER - 40)], w=210)]))
    # 9) Bekleyen çocuk: baba diz çökmüş, oğlan sakinleşir.
    P.append(Plan(c[9], c[10], SALON, [(c[9], CX, 1310, 1.14), (c[10], CX, 1320, 1.2)],
                  karakterler=[k('baba', 'cokme', CX - 220), k('yurumeye', [(c[9], 'ofke'), (W('biliyorum'), 'dur')], CX + 230)]))
    # 10) Zamanlayıcı: zil çalınca araba kızdan oğlana geçer.
    P.append(Plan(c[10], c[11], COCUK, [(c[10], CX, 1290, 1.12), (c[11], CX, 1300, 1.18)],
                  karakterler=[k('okuloncesi', 'dur', CX - 260), k('yurumeye', 'dur', CX + 270)],
                  efektler=[ef(ef_zamanlayici, c[10], c[11], (CX + 15, 1390), w=230, zil=zil),
                            ef(ef_araba, c[10], c[11], [(zil + .1, CX - 100, YER + 10), (zil + .7, CX + 120, YER + 10)], w=190)]))
    # 11) Misafirden önce: araba kutuya girer.
    kal = W('birlikte')
    KX, KY = CX + 200, YER - 60
    P.append(Plan(c[11], c[12], MUTFAK, [(c[11], CX, 1300, 1.26), (c[12], CX, 1310, 1.34)],
                  karakterler=[k('okuloncesi', 'dur', CX - 170)],
                  efektler=[ef(ef_kutu, c[11], c[12], (KX, KY), on=False),
                            ef(ef_araba, c[11], c[12], [(kal - .1, KX, KY - 260), (kal + .5, KX, KY - 10)], w=190),
                            ef(ef_kutu, c[11], c[12], (KX, KY))]))
    # 12) Kendiliğinden paylaşınca söyle.
    P.append(Plan(c[12], c[13], PARK, [(c[12], CX, 905, 1.07), (c[13], CX, 905, 1.1)],
                  karakterler=[k('anne', 'konus', CX - 200), k('okuloncesi', 'dur', CX + 210)]))
    # 13) Gönder: kancadaki kadraj, kız gülümsüyor.
    P.append(Plan(c[13], c[14], COCUK, [(c[13], CX, 1260, 1.52), (c[14], CX, 1250, 1.4)],
                  karakterler=[k('okuloncesi', 'dur', CX)]))

    cues = [{'t': round(t, 3), 'type': 'whoosh'} for t in sorted(c[1:-1] + [m1, m2])]
    return {
        'planlar': P,
        'sure': son,
        'kapak': {'ust': '"oyuncağını', 'dev': 'paylaş"', 'alt': 'deme, bunu söyle', 'until': c[1] - .05, 'y': .17},
        'kartlar': [(c[2] + .1, c[3] - .05, 'Bencillik değil', 'henüz öğreniyor', .2),
                    (W('üç', 1) - .1, c[4] - .05, '3,5 ile 4 yaş', 'paylaşma becerisi gelişir', .2),
                    (c[4] + .05, c[5] - .05, 'Kaynak', 'Cornell Üniv., 3-5 yaş', .2),
                    (W('kendi') - .1, c[6] - .05, 'Kendi seçince', 'sonra daha çok paylaştı', .2),
                    (c[6] + .05, c[7] - .05, 'Zorlanınca', 'daha az paylaştı', .2),
                    (W('İşin') - .1, c[8] - .05, '"İşin bitince', 'sıra arkadaşında."', .2),
                    (c[8] + .05, c[9] - .05, '1. Acele ettirme', 'oyununa doysun', .2),
                    (c[9] + .05, c[10] - .05, '2. Bekleyeni de gör', '"Beklemek zor, biliyorum."', .2),
                    (c[10] + .05, c[11] - .05, '3. Zamanlayıcı kur', 'sırayı zil söylesin', .2),
                    (c[11] + .05, c[12] - .05, 'Misafirden önce', 'en sevdiğini kaldırın', .2),
                    (c[12] + .05, c[13] - .05, 'Paylaşınca', 'fark et ve söyle', .2),
                    (c[13] + .05, son, 'Bir tanıdığına gönder', 'o da öğrensin', .2)],
        'altyazi_y': .8,
        'cues': cues,
    }
