# Sen telefona bakınca çocuğun huysuzlaşıyor mu? (Ebeveynin kendisi; 1-3 yaş). Çizgi stili, kütüphane.
# Kodla çizilenler: ef_tel (mesaj gelen telefon, eldeyken ya da havada), ef_sepet (telefonun bırakıldığı hasır sepet),
# ef_dongu (dönen oklu halka, 'gevse' anında yeşile döner ve açılır), ef_resim (çocuğun gösterdiği resim), ef_balon.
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


def ef_tel(over, t, t0, t1, yol, w=110, cam=None, aci=-10.0, titre=False, sessiz=None):
    """Telefon: mesaj balonları ekranda sırayla belirir. titre: çalıyor. sessiz: o anda ekran kararır."""
    if not (t0 <= t < t1): return
    x, y = _yer(yol, t); w = w * (.7 + .3 * ease((t - t0) / .18))
    acik = sessiz is None or t < sessiz
    k = _Kalem(over, cam, x, y, w, aci + (7 * math.sin(t * 38) if titre and acik else 0)); k.kal = max(4, k.kal)
    k.dolu([(-.45, -.85), (.45, -.85), (.45, .85), (-.45, .85)], (52, 60, 72))
    k.dolu([(-.36, -.68), (.36, -.68), (.36, .68), (-.36, .68)], (150, 220, 240) if acik else (34, 40, 52))
    if acik:
        n = 1 + int((t - t0) / .45) % 4
        for i, (a, b) in enumerate([(-.28, .1), (-.1, .28), (-.28, .18)][:n]):
            yy = -.48 + i * .38
            k.dolu([(a, yy), (b, yy), (b, yy + .22), (a, yy + .22)], KREM if i % 2 == 0 else (110, 200, 130))
        if titre:
            for e in (-1, 1):
                for r in (.62, .8): k.cizgi([(e * r, -.3), (e * (r + .05), 0), (e * r, .3)], KIRMIZI, 1.8)
    _bindir(over, k.lay)


def ef_sepet(over, t, t0, t1, xy, w=300, cam=None, on=True):
    """Hasır sepet; on=False arka kenar (telefondan önce), on=True ön yüz (telefondan sonra)."""
    if not (t0 <= t < t1): return
    k = _Kalem(over, cam, xy[0], xy[1], w)
    if not on:
        k.dolu([(.5 * math.cos(a), -.25 + .12 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 40)], KARTON_K)
    else:
        kenar = [(.5 * math.cos(a), -.25 + .12 * math.sin(a)) for a in np.linspace(math.pi, 0, 24)]
        k.dolu(kenar + [(.4, .25), (.3, .31), (-.3, .31), (-.4, .25)], KARTON)
        for b in (.02, .14): k.cizgi([(-.45 + b * .2, b - .06), (-.2, b), (.2, b), (.45 - b * .2, b - .06)], KARTON_K, 1.3)
        for a in (-.3, -.1, .1, .3): k.cizgi([(a, -.13), (a * .85, .27)], KARTON_K, 1.0)
    _bindir(over, k.lay)


def ef_dongu(over, t, t0, t1, xy, r=420, cam=None, gevse=None):
    """Dönen iki oklu halka; gevse anından sonra yavaşlar, yeşile döner ve oklar kısalır."""
    if not (t0 <= t < t1): return
    u = 0 if gevse is None else ease((t - gevse) / .7)
    k = _Kalem(over, cam, xy[0], xy[1], r)
    faz = (min(t, gevse or t) - t0) * 1.5 + (.5 * (t - gevse) if u else 0)
    renk = tuple(int(a + (b - a) * u) for a, b in zip(KIRMIZI, TEAL)); boy = 2.5 - .9 * u
    for j in (0, math.pi):
        A = np.linspace(faz + j, faz + j + boy, 40)
        serit = [(1.05 * math.cos(a), 1.05 * math.sin(a)) for a in A] + [(.93 * math.cos(a), .93 * math.sin(a)) for a in A[::-1]]
        b = A[-1]; uc = b + .26
        k.dolu(serit, renk)
        k.dolu([(1.17 * math.cos(b), 1.17 * math.sin(b)), (.99 * math.cos(uc), .99 * math.sin(uc)), (.81 * math.cos(b), .81 * math.sin(b))], renk)
    _bindir(over, k.lay)


def ef_resim(over, t, t0, t1, xy, w=230, cam=None):
    """Çocuğun gösterdiği resim: güneş, ev ve çimen."""
    if not (t0 <= t < t1): return
    k = _Kalem(over, cam, xy[0], xy[1], w * (.6 + .4 * ease((t - t0) / .22)), 5 + 2 * math.sin(t * 5))
    k.dolu([(-.5, -.4), (.5, -.4), (.5, .4), (-.5, .4)], KREM)
    k.daire(.28, -.2, .1, SARI)
    k.cizgi([(-.42, .28), (.42, .28)], (100, 180, 110), 2.4)
    k.dolu([(-.3, .24), (-.3, -.04), (.04, -.04), (.04, .24)], (120, 190, 225))
    k.dolu([(-.36, -.04), (-.13, -.26), (.1, -.04)], KIRMIZI)
    _bindir(over, k.lay)


def kur(s):
    W = s.W
    L = [ln['start'] for ln in s.lines]
    son = s.dur + .45
    c = [0.0] + [l - .05 for l in L[1:]] + [son]
    PARK, YEMEK = 'park.jpg', 'yemek-odasi.jpg'
    H = {'anne': {'cokme': 760, 'konus': 1120, 'dur': 1120, 'dusunceli': 1120}, 'baba': {'cokme': 780, 'dur': 1150},
         'yurumeye': {'dur': 570, 'ofke': 570}}

    def k(ad, poz, x, y=YER, **kw):
        p = poz if isinstance(poz, str) else poz[0][1]
        return K(ad, poz, x=x, y=y, h=kw.pop('h', H[ad][p]), **kw)

    def ef(f, *a, **kw): return lambda o, t, cam: f(o, t, *a, cam=cam, **kw)
    def elde(x): return (x + 180, YER - 870)          # 'konus' pozundaki açık elin üstü

    P = []
    # 0) Kanca: anne telefonda, oğlan ayağını yere vuruyor.
    P.append(Plan(c[0], c[1], SALON, [(0, CX - 25, 915, 1.06), (c[1], CX - 25, 925, 1.12)],
                  karakterler=[k('anne', 'konus', CX - 200), k('yurumeye', 'ofke', CX + 215)],
                  efektler=[ef(ef_tel, -1, c[1], elde(CX - 200), w=125)]))
    # 1) Tek bir mesaj / bacağına yapıştı.
    g = W('çocuğun', 2) - .1
    P.append(Plan(c[1], c[2], MUTFAK, [(c[1], MX - 20, 905, 1.07), (c[2], MX - 20, 905, 1.12)],
                  karakterler=[k('anne', 'konus', MX - 180), k('yurumeye', 'ofke', MX + 190, giris=('sag', g))],
                  efektler=[ef(ef_tel, c[1], c[2], elde(MX - 180), w=125)]))
    # 2) Yalnız değilsin / araştırma: telefon üç kez araya girer.
    b1 = W('bir', 2) - .05
    P.append(Plan(c[2], b1, YEMEK, [(c[2], CX, 905, 1.1), (b1, CX, 905, 1.15)], karakterler=[k('anne', 'dusunceli', CX)]))
    g3 = [W('cihazların') - .05, W('üç', 1) - .05, W('araya', 1) - .05]
    ef3 = [ef(ef_tel, a, min(a + .75, b), (CX + 40, 1180), w=190, aci=0, titre=True) for a, b in zip(g3, g3[1:] + [c[3]])]
    P.append(Plan(b1, c[3], PARK, [(b1, CX, 1130, 1.08), (c[3], CX, 1130, 1.16)],
                  karakterler=[k('baba', 'cokme', CX - 205), k('yurumeye', [(b1, 'dur'), (g3[2], 'ofke')], CX + 240)], efektler=ef3))
    # 3) Huysuzluk daha sık.
    hz = W('huysuzluk') - .05
    P.append(Plan(c[3], c[4], COCUK, [(c[3], CX, 1130, 1.16), (c[4], CX, 1140, 1.24)],
                  karakterler=[k('yurumeye', [(c[3], 'dur'), (hz, 'ofke')], CX + 150, h=720)],
                  efektler=[ef(ef_tel, c[3], c[4], (CX - 190, 1330), w=195, aci=-6, titre=True)]))
    # 4) Bunalan anne baba telefona sığınıyor.
    tl = W('telefona', 2) - .1
    P.append(Plan(c[4], c[5], SALON, [(c[4], CX - 25, 905, 1.07), (c[5], CX - 25, 905, 1.11)],
                  karakterler=[k('anne', [(c[4], 'dusunceli'), (tl, 'konus')], CX - 200), k('yurumeye', 'ofke', CX + 215)],
                  efektler=[ef(ef_tel, tl, c[5], elde(CX - 200), w=125)]))
    # 5) Döngü.
    gv = W('gevşetmeyi') - .1
    P.append(Plan(c[5], c[6], COCUK, [(c[5], CX, 1180, 1.1), (c[6], CX, 1180, 1.14)],
                  karakterler=[k('yurumeye', [(c[5], 'ofke'), (gv, 'dur')], CX, y=1360, h=470)],
                  efektler=[ef(ef_dongu, c[5], c[6], (CX, 1130), r=315, gevse=gv)]))
    # 6) İpucu 1: telefon sepette, sessizde.
    d, SX = W('telefonun') - .1, CX + 190
    P.append(Plan(c[6], c[7], YEMEK, [(c[6], CX, 905, 1.07), (c[7], CX, 905, 1.12)],
                  karakterler=[k('anne', 'dur', CX - 220)],
                  efektler=[ef(ef_sepet, c[6], c[7], (SX, 1170), on=False),
                            ef(ef_tel, c[6], c[7], [(d, SX, 830), (d + .45, SX, 1075)], w=130, aci=6, sessiz=W('sessizde') - .05),
                            ef(ef_sepet, c[6], c[7], (SX, 1170))]))
    # 7) İpucu 2: sesli söyle.
    m, sn = W('babana') - .05, W('sonra') - .05
    P.append(Plan(c[7], c[8], MUTFAK, [(c[7], MX - 20, 905, 1.07), (c[8], MX - 20, 905, 1.1)],
                  karakterler=[k('anne', 'konus', MX - 200), k('yurumeye', 'dur', MX + 215)],
                  efektler=[ef(ef_tel, c[7], c[8], elde(MX - 200), w=125),
                            ef(ef_balon, m, sn, (MX + 125, 615), 'mesaj yazıyorum', size=44),
                            ef(ef_balon, sn, c[8], (MX + 125, 615), 'sonra sendeyim', size=46)]))
    # 8) İpucu 3: telefonu bırak, göz hizasına in.
    br, bn = W('bırak') - .15, W('bana') - .05
    P.append(Plan(c[8], c[9], COCUK, [(c[8], CX, 1250, 1.12), (c[9], CX, 1260, 1.18)],
                  karakterler=[k('anne', 'cokme', CX - 220), k('yurumeye', 'dur', CX + 220)],
                  efektler=[ef(ef_tel, c[8], br + .5, [(br, CX + 20, 1290), (br + .45, CX - 900, 1500)], w=115),
                            ef(ef_resim, bn, c[9], (CX + 55, 1210), w=240)]))
    # 9) Birlikteyken yanında olmak.
    P.append(Plan(c[9], c[10], PARK, [(c[9], CX, 1250, 1.1), (c[10], CX, 1260, 1.18)],
                  karakterler=[k('baba', 'cokme', CX - 200), k('yurumeye', 'dur', CX + 230, yol=[(c[9], CX + 620, YER), (c[9] + 1.0, CX + 230, YER)], hop=24)]))
    # 10) Gönder: kancadaki kadraj, telefon yok, ikisi de gülümsüyor.
    P.append(Plan(c[10], c[11], SALON, [(c[10], CX - 25, 925, 1.12), (c[11], CX - 25, 915, 1.06)],
                  karakterler=[k('anne', 'konus', CX - 200), k('yurumeye', 'dur', CX + 215)]))

    cues = [{'t': round(t, 3), 'type': 'whoosh'} for t in sorted(c[1:-1] + [b1])]
    return {
        'planlar': P,
        'sure': son,
        'kapak': {'dev': 'telefona', 'ust': '', 'alt': 'bakınca huysuz mu?', 'until': c[1] - .3, 'y': .17},
        'kartlar': [(b1 + .05, g3[0] - .05, 'Anne babaların', 'yaklaşık yarısı', .2),
                    (g3[0] + .05, c[3] - .05, 'Günde en az 3 kez', 'telefon araya giriyor', .2),
                    (c[3] + .05, c[4] - .05, 'Kaynak', 'Zero to Three, Pediatric Research', .2),
                    (c[5] + .05, gv - .05, 'Bu bir döngü', 'huysuzluk, telefon, huysuzluk', .17),
                    (gv, c[6] - .05, '3 küçük alışkanlık', 'döngüyü gevşetmek için', .17),
                    (c[6] + .05, c[7] - .05, '1. Telefona yer seç', 'yemekte ve oyunda sessizde', .17),
                    (c[7] + .05, c[8] - .05, '2. Sesli söyle', 'ne yaptığını bilsin', .17),
                    (c[8] + .05, c[9] - .05, '3. Göz hizasına in', '"Bana ne gösterecektin?"', .2),
                    (c[9] + .05, c[10] - .05, 'Birlikteyken', 'gerçekten yanında ol', .2),
                    (c[10] + .05, son, 'Bir tanıdığına gönder', 'o da öğrensin', .17)],
        'altyazi_y': .8,
        'cues': cues,
    }
