# Okula gitmek istemiyorsa şunlara bak (Ekran, telefon, okul; 6-12 yaş). Çizgi stili, kütüphane.
# Kodla çizilenler: ef_balon, ef_defter (yırtık defter + kırık kalem), ef_not (tarihli not sayfası, satırlar yazılır),
# ef_telefon (çalan telefon, 'cizik' anında üstü çizilir), ef_sanci (karın ağrısı işaretleri).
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


def ef_defter(over, t, t0, t1, xy, w=330, cam=None, yirt=None):
    """Açık defter; yirt anında sağ sayfa kopup kayar, yanında kırık kalem."""
    if not (t0 <= t < t1): return
    u = ease((t - yirt) / .3) if yirt is not None else 1
    k = _Kalem(over, cam, xy[0], xy[1], w, -6)
    k.dolu([(-.52, -.36), (.52, -.36), (.52, .36), (-.52, .36)], TEAL)
    k.dolu([(-.48, -.32), (0, -.32), (0, .32), (-.48, .32)], KREM)
    for i in range(4): k.cizgi([(-.42, -.2 + i * .13), (-.07, -.2 + i * .13)], (150, 170, 190), .8)
    zig = [(.06, -.32), (.01, -.2), (.09, -.08), (.02, .05), (.1, .17), (.04, .32)]
    k.dolu([(0, -.32)] + zig + [(0, .32)], KREM)
    _bindir(over, k.lay)
    q = _Kalem(over, cam, xy[0] + w * (.02 + .16 * u), xy[1] + w * .1 * u, w, -6 + 20 * u)
    q.dolu(zig + [(.48, .32), (.48, -.32)], KREM)
    for i in range(4): q.cizgi([(.15, -.2 + i * .13), (.42, -.2 + i * .13)], (150, 170, 190), .8)
    _bindir(over, q.lay)
    for dx, aci, uc in ((-.3, -18 - 8 * u, False), (-.3 + .36 + .1 * u, -18 + 34 * u, True)):   # kalem iki parça
        p = _Kalem(over, cam, xy[0] + w * dx, xy[1] + w * (.56 + .05 * u), w, aci)
        p.dolu([(-.17, -.045), (.15, -.045), (.19, -.01), (.15, .045), (-.17, .045)], SARI)
        if uc: p.dolu([(.15, -.045), (.28, 0), (.15, .045)], (238, 206, 152))
        else: p.dolu([(-.24, -.045), (-.17, -.045), (-.17, .045), (-.24, .045)], KIRMIZI)
        _bindir(over, p.lay)


def ef_not(over, t, t0, t1, xy, w=330, cam=None, yaz=None):
    """Not defteri: her satırda tarih kutusu ve çizgi, yaz anından sonra sırayla yazılır."""
    if not (t0 <= t < t1): return
    k = _Kalem(over, cam, xy[0], xy[1], w, 4)
    k.dolu([(-.46, -.56), (.46, -.56), (.46, .6), (-.46, .6)], KREM)
    k.dolu([(-.46, -.56), (.46, -.56), (.46, -.4), (-.46, -.4)], TEAL)
    for a in (-.3, -.1, .1, .3): k.cizgi([(a, -.64), (a, -.48)], KONTUR, 1.5)
    yaz = t0 if yaz is None else yaz
    for i in range(4):
        u = ease((t - yaz - i * .38) / .36)
        if u <= 0: break
        y = -.24 + i * .22; r = .07 * min(1, u * 2)
        k.dolu([(-.33 - r, y - r), (-.33 + r, y - r), (-.33 + r, y + r), (-.33 - r, y + r)], KIRMIZI if i % 2 == 0 else SARI)
        k.cizgi([(-.19, y), (-.19 + .54 * u, y)], (96, 108, 130), 1.6)
    _bindir(over, k.lay)


def ef_telefon(over, t, t0, t1, xy, w=230, cam=None, cizik=None):
    """Çalan telefon; cizik anında üstüne kırmızı yasak işareti gelir."""
    if not (t0 <= t < t1): return
    dur = cizik is not None and t >= cizik
    k = _Kalem(over, cam, xy[0], xy[1], w, 0 if dur else 7 * math.sin(t * 38))
    k.dolu([(-.42, -.8), (.42, -.8), (.42, .8), (-.42, .8)], (52, 60, 72))
    k.dolu([(-.35, -.66), (.35, -.66), (.35, .66), (-.35, .66)], (120, 205, 235))
    k.daire(0, -.24, .17, KREM)
    k.dolu([(-.24, .16), (-.16, .03), (.16, .03), (.24, .16)], KREM)
    k.daire(0, .42, .13, (90, 180, 110))
    if not dur:
        for e in (-1, 1):
            for r in (.58, .74): k.cizgi([(e * r, -.3), (e * (r + .05), 0), (e * r, .3)], KIRMIZI, 1.8)
    _bindir(over, k.lay)
    if dur:
        u = ease((t - cizik) / .3)
        q = _Kalem(over, cam, xy[0], xy[1], w * (1.35 - .35 * u))
        h = [(.92 * math.cos(a), .92 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 60)]
        for renk, kat in ((KONTUR, 5.6), (KIRMIZI, 3.6)):
            q.cizgi(h, renk, kat); q.cizgi([(-.65, .65), (-.65 + 1.3 * u, .65 - 1.3 * u)], renk, kat)
        _bindir(over, q.lay)


def ef_sanci(over, t, t0, t1, xy, cam=None, r=120):
    """Ağrı işaretleri: nabız gibi atan kısa kırmızı şimşekler."""
    if not (t0 <= t < t1): return
    k = _Kalem(over, cam, xy[0], xy[1], r * (1 + .1 * math.sin(t * 9)))
    for e in (-1, 1):
        for d in (-28, 8):
            a = math.radians(d); c, s = math.cos(a) * e, math.sin(a)
            k.dolu([(1.25 * c + x * e, 1.25 * s + y) for x, y in [(0, -.12), (.28, -.2), (.2, -.03), (.46, -.06), (.1, .2), (.18, .03), (0, .06)]], KIRMIZI)
    _bindir(over, k.lay)


def kur(s):
    W = s.W
    L = [ln['start'] for ln in s.lines]
    son = s.dur + .45
    c = [0.0] + [l - .05 for l in L[1:]] + [son]
    m1, m2 = W('sonra') - .05, W('ama', 1) - .05
    GECE, OKUL = 'gece-odasi.jpg', 'okul-onu.jpg'
    SOKAK, OX = 1600, 2130   # bayrak yazının altında kalmasın diye okul kapısı tarafı
    H = {'anne': {'cokme': 760, 'konus': 1120, 'dur': 1120, 'dusunceli': 1120}, 'baba': {'cokme': 780, 'dur': 1150},
         'okul': {'dur': 880, 'uzgun': 860}, 'okuloncesi': {'dur': 700}}

    def k(ad, poz, x, y=YER, **kw):
        p = poz if isinstance(poz, str) else poz[0][1]
        return K(ad, poz, x=x, y=y, h=kw.pop('h', H[ad][p]), **kw)

    def ef(f, *a, **kw): return lambda o, t, cam: f(o, t, *a, cam=cam, **kw)

    P = []
    # 0) Kanca: okulun önünde oğlan, elleri başında.
    P.append(Plan(c[0], c[1], OKUL, [(0, OX, 920, 1.3), (c[1], OX, 925, 1.42)], karakterler=[k('okul', 'uzgun', OX, y=SOKAK)]))
    # 1) Sabah karnı ağrıyor / "Bugün gitmesem olmaz mı?"
    P.append(Plan(c[1], m1, COCUK, [(c[1], CX, 1100, 1.25), (m1, CX, 1110, 1.32)], karakterler=[k('okul', 'uzgun', CX)],
                  efektler=[ef(ef_sanci, W('karnı', 1) - .05, m1, (CX + 15, 1335), r=165)]))
    P.append(Plan(m1, c[2], MUTFAK, [(m1, MX, 905, 1.07), (c[2], MX, 905, 1.1)],
                  karakterler=[k('anne', 'dusunceli', MX - 210), k('okul', 'uzgun', MX + 220, giris=('sag', m1))],
                  efektler=[ef(ef_balon, W('bugün', 1) - .05, c[2], (MX + 130, 660), 'gitmesem olmaz mı?', size=46)]))
    # 2) Belki yorgun / arkasında zorbalık olabilir.
    P.append(Plan(c[2], m2, SALON, [(c[2], CX, 905, 1.1), (m2, CX, 905, 1.14)], karakterler=[k('anne', 'dusunceli', CX)]))
    P.append(Plan(m2, c[3], SINIF, [(m2, CX - 60, 1150, 1.2), (c[3], CX + 40, 1150, 1.28)], karakterler=[k('okul', 'uzgun', CX, y=1780)]))
    # 3) Eşyaları kayboluyor, bozuluyor: yırtık defter.
    P.append(Plan(c[3], c[4], COCUK, [(c[3], CX, 1130, 1.16), (c[4], CX, 1130, 1.22)],
                  karakterler=[k('okul', 'uzgun', CX - 180)], efektler=[ef(ef_defter, c[3], c[4], (CX + 180, 1330), w=300, yirt=W('bozuluyor') - .1)]))
    # 4) Geceleri kötü uyuyor.
    P.append(Plan(c[4], c[5], GECE, [(c[4], CX - 40, 1100, 1.22), (c[5], CX + 30, 1110, 1.3)], karakterler=[k('okul', 'uzgun', CX)]))
    # 5) Arkadaşları azaldı: arkadaşı uzaklaşır.
    gt = c[5] + .25
    P.append(Plan(c[5], c[6], PARK, [(c[5], CX, 1130, 1.14), (c[6], CX - 40, 1130, 1.2)],
                  karakterler=[k('okul', [(c[5], 'dur'), (W('azaldı') - .05, 'uzgun')], CX - 190),
                               k('okuloncesi', 'dur', CX + 220, yol=[(gt, CX + 220, YER), (c[6] - .1, CX + 1050, YER)], hop=18)]))
    # 6) Tek başına kanıt değil, konuşmak için neden.
    P.append(Plan(c[6], c[7], SALON, [(c[6], CX, 905, 1.06), (c[7], CX, 905, 1.1)],
                  karakterler=[k('anne', [(c[6], 'dusunceli'), (W('ama', 2) - .05, 'konus')], CX - 210), k('okul', 'uzgun', CX + 220)]))
    # 7) İpucu 1.
    P.append(Plan(c[7], c[8], COCUK, [(c[7], CX, 1250, 1.12), (c[8], CX, 1260, 1.18)],
                  karakterler=[k('anne', 'cokme', CX - 220), k('okul', [(c[7], 'uzgun'), (W('diye') - .1, 'dur')], CX + 210)]))
    # 8) İpucu 2.
    P.append(Plan(c[8], c[9], SALON, [(c[8], CX, 1250, 1.12), (c[9], CX, 1260, 1.18)],
                  karakterler=[k('baba', 'cokme', CX - 230), k('okul', [(c[8], 'uzgun'), (W('suçun') - .05, 'dur')], CX + 210)]))
    # 9) İpucu 3: tarihli notlar.
    P.append(Plan(c[9], c[10], MUTFAK, [(c[9], MX, 905, 1.07), (c[10], MX, 905, 1.11)],
                  karakterler=[k('anne', 'dur', MX - 210)], efektler=[ef(ef_not, c[9], c[10], (MX + 215, 1110), w=340, yaz=W('tarihiyle') - .1)]))
    # 10) Diğer aileyi kendin arama.
    P.append(Plan(c[10], c[11], YEMEK, [(c[10], CX, 905, 1.06), (c[11], CX, 905, 1.1)],
                  karakterler=[k('baba', 'dur', CX - 210)], efektler=[ef(ef_telefon, c[10], c[11], (CX + 215, 1090), w=225, cizik=W('arama') - .05)]))
    # 11) Doktor.
    P.append(Plan(c[11], c[12], COCUK, [(c[11], CX, 1250, 1.12), (c[12], CX, 1260, 1.18)],
                  karakterler=[k('anne', 'cokme', CX - 220), k('okul', 'dur', CX + 210)]))
    # 12) Gönder: kancadaki kadraj, oğlan gülümsüyor.
    P.append(Plan(c[12], c[13], OKUL, [(c[12], OX, 925, 1.42), (c[13], OX, 920, 1.3)], karakterler=[k('okul', 'dur', OX, y=SOKAK)]))

    cues = [{'t': round(t, 3), 'type': 'whoosh'} for t in sorted(c[1:-1] + [m1, m2])]
    return {
        'planlar': P,
        'sure': son,
        'kapak': {'dev': 'okula', 'ust': '', 'alt': 'gitmek istemiyorsa şunlara bak', 'until': c[1] - .3, 'y': .17},
        'kartlar': [(m2 + .05, c[3] - .05, 'Bazen arkasında', 'zorbalık olabilir', .18),
                    (c[3] + .05, c[4] - .05, 'Eşyaları', 'kayboluyor, bozuluyor', .18),
                    (c[4] + .05, c[5] - .05, 'Sık ağrı', 've kötü uyku', .18),
                    (c[5] + .05, c[6] - .05, 'Arkadaşları', 'birden azaldı', .18),
                    (c[6] + .05, W('ama', 2) - .1, 'Tek başına', 'kanıt değil', .17),
                    (W('ama', 2) - .05, c[7] - .05, 'Kaynak', 'StopBullying, UNICEF, AAP', .17),
                    (c[7] + .05, c[8] - .05, '1. Sorguya çekme', '"Teneffüste ne yaptın?"', .2),
                    (c[8] + .05, c[9] - .05, '2. Sözünü kesme', '"Bu senin suçun değil."', .2),
                    (c[9] + .05, c[10] - .05, '3. Tarihiyle not al', 'öğretmeniyle görüş', .17),
                    (c[10] + .05, c[11] - .05, 'Diğer aileyi', 'kendin arama', .17),
                    (c[11] + .05, c[12] - .05, 'Endişen varsa', 'çocuk doktoruna danış', .2),
                    (c[12] + .05, son, 'Bir tanıdığına gönder', 'o da bilsin', .17)],
        'altyazi_y': .8,
        'cues': cues,
    }
