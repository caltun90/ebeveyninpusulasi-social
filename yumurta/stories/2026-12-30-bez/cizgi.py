# "Biz bir yaşında bezi bıraktırdık" (Büyüklerin dediği ve bilim). Çizgi stili, kütüphane.
# Kodla çizilenler: ef_lazimlik (lazımlık, dus ile yere iner), ef_birikinti (su birikintisi, sil ile bezle silinir),
# ef_cizelge (iki çubuklu tahta: erken başlayan uzun, sonra başlayan kısa, bitiş aynı), ef_saat (duvar saati).
import math
import numpy as np
import cv2
from motor import Karakter as K, Plan, ease, etiket_img, over_paste

SALON, COCUK, BEBEK, BANYO, SINIF, PARK = ('salon.jpg', 'cocuk-odasi.jpg', 'bebek-odasi.jpg', 'banyo.jpg', 'sinif.jpg', 'park.jpg')
YER, CX = 1720, 1720
KONTUR = (74, 44, 30)
KREM, KIRMIZI, SARI, TEAL = (255, 250, 238), (222, 84, 70), (246, 190, 60), (64, 150, 140)
SU = (170, 214, 236)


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


def ef_lazimlik(over, t, t0, t1, xy, w=240, cam=None, dus=None, otur=None):
    """Sarı lazımlık (taban xy). dus: yukarıdan yere indiği an. otur: çocuk oturunca sırtlık onun arkasında kalır."""
    if not (t0 <= t < t1): return
    y = xy[1]
    if dus is not None:
        if t < dus - .3: return
        y -= 380 * (1 - ease((t - dus + .3) / .3))
    k = _Kalem(over, cam, xy[0], y, w)
    el = lambda cx, cy, rx, ry, a0=0.0, a1=2 * math.pi: [(cx + rx * math.cos(a), cy + ry * math.sin(a)) for a in np.linspace(a0, a1, 40)]
    if otur is None or t < otur: k.dolu([(-.34, -.42)] + el(0, -.46, .36, .42, math.pi, 2 * math.pi) + [(.34, -.42)], (250, 206, 92))   # sırtlık
    k.dolu([(-.46, -.4), (.46, -.4), (.36, -.05), (.42, 0), (-.42, 0), (-.36, -.05)], SARI)                 # gövde
    k.dolu(el(0, -.41, .5, .12), (255, 222, 122)); k.dolu(el(0, -.41, .31, .06), (206, 146, 40))            # oturak
    k.daire(0, -.19, .075, KREM)
    k.dolu([(-.02, -.19), (0, -.25), (.02, -.19), (0, -.13)], KIRMIZI)                                      # küçük pusula
    _bindir(over, k.lay)


def ef_birikinti(over, t, t0, t1, xy, w=260, cam=None, sil=None):
    """Yerde küçük su birikintisi; sil anında sarı bezle silinir."""
    if not (t0 <= t < t1): return
    g = 1.0 if sil is None else 1 - ease((t - sil) / .9)
    if g > .03:
        k = _Kalem(over, cam, xy[0], xy[1], w * (.35 + .65 * g))
        k.dolu([((.5 + .05 * math.sin(3 * a + 1)) * math.cos(a), (.15 + .02 * math.sin(4 * a)) * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 60, endpoint=False)], SU)
        k.cizgi([(-.3, -.03), (-.1, -.07)], (255, 255, 255), 1.3)
        _bindir(over, k.lay)
    if sil is not None and t >= sil - .3:
        k = _Kalem(over, cam, xy[0] + math.sin((t - sil) * 11) * .2 * w, xy[1] - w * .02, w)
        k.dolu([(-.2, -.07), (-.05, -.12), (.17, -.08), (.21, .05), (.04, .1), (-.17, .07)], SARI)
        _bindir(over, k.lay)


def ef_cizelge(over, t, t0, t1, xy, w=700, cam=None, b1=0.0, b2=0.0, vurgu=None):
    """Pano: iki çubuk aynı bitişe varır; erken başlayanın eğitimi daha uzun. b1, b2: çubukların uzamaya başladığı an."""
    if not (t0 <= t < t1): return
    k = _Kalem(over, cam, xy[0], xy[1], w)
    k.kal = max(5, k.kal // 3)
    k.dolu([(-.53, -.38), (.53, -.38), (.53, .38), (-.53, .38)], (222, 164, 98))
    k.dolu([(-.5, -.35), (.5, -.35), (.5, .35), (-.5, .35)], KREM)
    k.cizgi([(.4, -.3), (.4, .3)], KONTUR, 1.2)
    for x0, y, tb, renk in ((-.43, -.07, b1, KIRMIZI), (-.02, .21, b2, TEAL)):
        u = ease((t - tb) / 1.1)
        kal = .055
        if vurgu is not None and renk == KIRMIZI and t > vurgu: kal += .012 * abs(math.sin((t - vurgu) * 6))
        if u > .02: k.dolu([(x0, y - kal), (x0 + (.4 - x0) * u, y - kal), (x0 + (.4 - x0) * u, y + kal), (x0, y + kal)], renk)
    _bindir(over, k.lay)
    olc = np.linalg.norm(np.diff(k.P([(0, 0), (1, 0)]), axis=0)) / 760
    for yazi, x, y, tb in (('erken başlayan', -.2, -.2, b1), ('sonra başlayan', .16, .08, b2), ('bitiş', .4, -.27, t0)):
        if t >= tb:
            p = k.P([(x, y)])[0]
            im = etiket_img(yazi, max(20, int(46 * olc)), KONTUR, KREM)
            over_paste(over, im, p[0], p[1])


def kur(s):
    W = s.W
    L = [ln['start'] for ln in s.lines]
    son = s.dur + .45
    c = [0.0] + [l - .05 for l in L[1:]] + [son]
    m1 = W('acaba') - .08
    H = {'anne': {'cokme': 760, 'konus': 1120, 'dur': 1120, 'dusunceli': 1120}, 'baba': {'cokme': 780, 'dur': 1150},
         'anneanne': {'konus': 1080, 'dur': 1080}, 'okuloncesi': {'dur': 640}, 'bebek': {'otur': 430, 'emekle': 300, 'gul': 450},
         'yurumeye': {'dur': 540, 'ofke': 540}}

    def k(ad, poz, x, y=YER, **kw):
        p = poz if isinstance(poz, str) else poz[0][1]
        return K(ad, poz, x=x, y=y, h=kw.pop('h', H[ad][p]), **kw)

    def ef(f, *a, **kw): return lambda o, t, cam: f(o, t, *a, cam=cam, **kw)

    P = []
    # 0) Kanca: bir yaşında bebek, yanında lazımlık.
    P.append(Plan(c[0], c[1], SALON, [(0, CX, 1230, 1.5), (c[1], CX, 1240, 1.6)],
                  karakterler=[k('bebek', 'otur', CX - 125, y=1600)],
                  efektler=[ef(ef_lazimlik, 0, c[1], (CX + 160, 1590), w=240, dus=.12)]))
    # 1) Büyük söyler, anne "geç mi kaldım" diye düşünür.
    P.append(Plan(c[1], m1, SALON, [(c[1], CX, 905, 1.1), (m1, CX, 905, 1.14)], karakterler=[k('anneanne', 'konus', CX)]))
    P.append(Plan(m1, c[2], COCUK, [(m1, CX, 905, 1.08), (c[2], CX, 905, 1.13)], karakterler=[k('anne', 'dusunceli', CX)]))
    # 2) Bir yaş erken: bebek emekler.
    P.append(Plan(c[2], c[3], BEBEK, [(c[2], CX, 1330, 1.36), (c[3], CX, 1340, 1.44)],
                  karakterler=[K('bebek', 'emekle', x=CX, y=YER, h=300, yol=[(c[2], CX - 170, YER), (c[3], CX + 130, YER)])]))
    # 3) İşaretler 18-24 ay.
    P.append(Plan(c[3], c[4], COCUK, [(c[3], CX, 1250, 1.4), (c[4], CX, 1260, 1.5)], karakterler=[k('yurumeye', 'dur', CX)]))
    # 4-5) Araştırma: pano.
    P.append(Plan(c[4], c[5], SINIF, [(c[4], CX, 1000, 1.06), (c[5], CX, 1000, 1.1)],
                  efektler=[ef(ef_cizelge, c[4], c[5], (CX, 1060), w=700, b1=W('yirmi', 2) - .1, b2=W('bezi', 2) - .1)]))
    P.append(Plan(c[5], c[6], SINIF, [(c[5], CX, 1000, 1.1), (c[6], CX, 1000, 1.14)],
                  efektler=[ef(ef_cizelge, c[5], c[6], (CX, 1060), w=700, b1=c[4], b2=c[4], vurgu=c[5])]))
    # 6) Çok bekleme.
    P.append(Plan(c[6], c[7], SALON, [(c[6], CX, 905, 1.07), (c[7], CX, 905, 1.1)],
                  karakterler=[k('baba', 'dur', CX - 200), k('yurumeye', 'dur', CX + 220)]))
    # 7) İşaretler: saat ve çocuk.
    P.append(Plan(c[7], c[8], COCUK, [(c[7], CX, 1200, 1.24), (c[8], CX, 1210, 1.3)],
                  karakterler=[k('yurumeye', 'dur', CX - 130)],
                  efektler=[ef(ef_saat, W('iki', 2) - .1, c[8], (CX + 205, 1130), r=125, hizli=True)]))
    # 8) Lazımlık ortada, kıyafetiyle oturur (alt bacaklar lazımlığın arkasında).
    ot = W('kıyafetiyle') - .1
    P.append(Plan(c[8], c[9], BANYO, [(c[8], CX, 1180, 1.3), (c[9], CX, 1190, 1.38)],
                  karakterler=[k('yurumeye', 'dur', CX - 170, y=1560, yol=[(c[8], CX - 170, 1560), (ot, CX - 170, 1560), (ot + .5, CX + 110, 1580)], hop=26)],
                  efektler=[ef(ef_lazimlik, c[8], c[9], (CX + 110, 1555), w=290, dus=W('lazımlığı') + .1, otur=ot + .4)]))
    # 9) Kaçırırsa kızma, birlikte temizle.
    P.append(Plan(c[9], c[10], SALON, [(c[9], CX, 1310, 1.14), (c[10], CX, 1320, 1.2)],
                  karakterler=[k('anne', 'cokme', CX - 230, y=1650), k('yurumeye', 'dur', CX + 240, y=1650)],
                  efektler=[ef(ef_birikinti, c[9], c[10], (CX + 60, 1465), w=230, sil=W('temizleyelim') - .3)]))
    # 10) Yarış değil: parkta iki çocuk.
    P.append(Plan(c[10], c[11], PARK, [(c[10], CX, 1250, 1.24), (c[11], CX, 1260, 1.3)],
                  karakterler=[k('okuloncesi', 'dur', CX - 170), k('yurumeye', 'dur', CX + 180)]))
    # 11) Doktor.
    P.append(Plan(c[11], c[12], SALON, [(c[11], CX, 905, 1.08), (c[12], CX, 905, 1.12)], karakterler=[k('anne', 'dur', CX)]))
    # 12) Gönder: kancadaki kadraj, artık büyümüş çocuk ve lazımlık.
    P.append(Plan(c[12], c[13], SALON, [(c[12], CX, 1200, 1.44), (c[13], CX, 1200, 1.36)],
                  karakterler=[k('yurumeye', 'dur', CX - 125, y=1610)], efektler=[ef(ef_lazimlik, c[12], c[13], (CX + 180, 1595), w=240)]))

    cues = [{'t': round(t, 3), 'type': 'whoosh'} for t in sorted(c[1:-1] + [m1])]
    return {
        'planlar': P,
        'sure': son,
        'kapak': {'ust': 'bir yaşında', 'dev': 'bezi', 'alt': 'bıraktırdık', 'until': c[1] - .15, 'y': .17},
        'kartlar': [(m1 + .1, c[2] - .05, '"Geç mi kaldım?"', 'yalnız değilsin', .18),
                    (c[2] + .05, c[3] - .05, 'Bir yaş', 'çoğu çocuk için erken', .2),
                    (W('on', 1) - .1, c[4] - .05, '18-24 ay', 'ilk işaretler görülür', .2),
                    (c[4] + .05, c[5] - .05, 'Kaynak', 'Blum ve ark., 2003', .2),
                    (c[5] + .05, c[6] - .05, 'Erken başlayan', 'daha uzun uğraştı', .2),
                    (W('iki', 1) - .1, c[7] - .05, '2,5 yaşa kadar', 'başlamak iyi bir hedef', .17),
                    (c[7] + .05, c[8] - .05, '1. İşaretlere bak', '2 saat kuru, seni anlıyor', .2),
                    (c[8] + .05, c[9] - .05, '2. Lazımlığa alışsın', 'önce kıyafetiyle otursun', .2),
                    (c[9] + .05, W('olur') - .1, '3. Kaçırırsa kızma', 'öğrenmenin parçası', .2),
                    (W('olur') - .05, c[10] - .05, '"Olur böyle,', 'birlikte temizleyelim."', .2),
                    (c[10] + .05, c[11] - .05, 'Bu bir yarış değil', 'AAP, NHS, AAFP', .2),
                    (c[11] + .05, c[12] - .05, 'Endişen varsa', 'çocuk doktoruna danış', .2),
                    (c[12] + .05, son, 'Bir tanıdığına gönder', 'o da bilsin', .2)],
        'altyazi_y': .8,
        'cues': cues,
    }
