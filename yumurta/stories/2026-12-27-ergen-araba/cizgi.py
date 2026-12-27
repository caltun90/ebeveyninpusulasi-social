# Evde susan ergen neden arabada açılır? (Bunu bilmiyordum). Çizgi stili, kütüphane.
# Araba kodla çizilir (önden görünüş): arka parça (kabin, koltuklar) karakterlerin arkasında, ön parça (ön cam çerçevesi,
# kaput, farlar, emniyet kemerleri, direksiyon) önünde durur; ikisi de motorun karakteri gibi yerleştirilir.
import math
import os
import tempfile
import numpy as np
import cv2
from PIL import Image, ImageDraw, ImageFont
from motor import Karakter as K, Plan, FONT_KAPAK

SALON, COCUK, MUTFAK, YEMEK, PARK, GECE, OKUL = ('salon.jpg', 'cocuk-odasi.jpg', 'mutfak.jpg', 'yemek-odasi.jpg',
                                                 'park.jpg', 'gece-odasi.jpg', 'okul-onu.jpg')
YER = 1720
CX = 1720
KONTUR = (74, 44, 30)
RENKLER = [(240, 176, 62), (64, 150, 140), (232, 110, 90)]

# ------------------------------------------------------------------ araba (1000 x 1120 birim tuval)
AW, AH = 1000, 1120
GOVDE, GOLGE, KREM = (232, 112, 84), (204, 88, 66), (255, 244, 222)


def _araba_ciz(yol):
    S = 2
    P = lambda pts: [(x * S, y * S) for x, y in pts]

    def yeni():
        im = Image.new('RGBA', (AW * S, AH * S), (0, 0, 0, 0))
        return im, ImageDraw.Draw(im)

    def yuvarlak(d, k, r, renk, kal=9):
        d.rounded_rectangle([v * S for v in k], r * S, fill=renk + (255,), outline=KONTUR + (255,), width=kal * S)

    def cizgi(d, pts, renk, kal):
        d.line(P(pts), fill=renk + (255,), width=kal * S, joint='curve')
        for x, y in (pts[0], pts[-1]):
            d.ellipse([(x - kal / 2) * S, (y - kal / 2) * S, (x + kal / 2) * S, (y + kal / 2) * S], fill=renk + (255,))

    CAM = [(205, 62), (795, 62), (872, 548), (128, 548)]       # ön cam boşluğu
    DIS = [(178, 14), (822, 14), (930, 590), (70, 590)]        # tavan ve direkler
    # arka: kabin içi ve koltuklar
    a, d = yeni()
    d.polygon(P([(190, 40), (810, 40), (890, 575), (110, 575)]), fill=(94, 118, 122, 255))
    d.polygon(P([(270, 70), (730, 70), (752, 230), (248, 230)]), fill=(176, 208, 204, 255), outline=KONTUR + (255,), width=6 * S)
    for x in (325, 675):
        yuvarlak(d, (x - 70, 120, x + 70, 250), 34, (150, 112, 84))
        yuvarlak(d, (x - 135, 225, x + 135, 640), 60, (166, 126, 94))
    a.resize((AW, AH), Image.LANCZOS).save(os.path.join(yol, 'arka.png'))
    # ön: kemerler, direksiyon, çerçeve, kaput
    o, d = yeni()
    for (p0, p1) in (((238, 330), (400, 600)), ((762, 330), (600, 600))):
        cizgi(d, [p0, p1], KONTUR, 34); cizgi(d, [p0, p1], (92, 84, 88), 22)
    d.arc([570 * S, 440 * S, 780 * S, 650 * S], 180, 360, fill=KONTUR + (255,), width=34 * S)
    d.arc([576 * S, 446 * S, 774 * S, 644 * S], 180, 360, fill=(70, 62, 66, 255), width=20 * S)
    cerceve = Image.new('L', o.size, 0); dc = ImageDraw.Draw(cerceve)
    dc.polygon(P(DIS), fill=255); dc.polygon(P(CAM), fill=0)
    o.paste(Image.new('RGBA', o.size, GOVDE + (255,)), (0, 0), cerceve)
    for poli in (DIS, CAM): d.line(P(poli + poli[:2]), fill=KONTUR + (255,), width=10 * S, joint='curve')
    for x0, x1 in ((6, 96), (904, 994)): yuvarlak(d, (x0, 430, x1, 520), 28, GOLGE)     # aynalar
    for x0, x1 in ((95, 245), (755, 905)): yuvarlak(d, (x0, 930, x1, 1110), 34, (62, 56, 62))  # tekerlekler
    yuvarlak(d, (40, 545, 960, 1010), 90, GOVDE, 10)
    d.line(P([(150, 690), (850, 690)]), fill=GOLGE + (255,), width=10 * S)
    d.line(P([(230, 580), (190, 680)]), fill=GOLGE + (255,), width=9 * S)
    d.line(P([(770, 580), (810, 680)]), fill=GOLGE + (255,), width=9 * S)
    for x in (175, 825):
        d.ellipse([(x - 82) * S, 725 * S, (x + 82) * S, 889 * S], fill=KREM + (255,), outline=KONTUR + (255,), width=10 * S)
        d.ellipse([(x - 44) * S, 763 * S, (x + 44) * S, 851 * S], fill=(255, 220, 130, 255), outline=KONTUR + (255,), width=6 * S)
    yuvarlak(d, (310, 750, 690, 865), 40, (96, 70, 62))
    for y in (780, 808, 836): d.line(P([(345, y), (655, y)]), fill=(150, 116, 98, 255), width=7 * S)
    yuvarlak(d, (20, 915, 980, 1015), 46, KREM)
    yuvarlak(d, (390, 930, 610, 1000), 14, (255, 255, 255), 6)
    # pusula motifi (plakanın yerinde yazı yok)
    d.polygon(P([(500, 938), (514, 965), (500, 992), (486, 965)]), fill=(64, 150, 140, 255), outline=KONTUR + (255,), width=3 * S)
    o.resize((AW, AH), Image.LANCZOS).save(os.path.join(yol, 'on.png'))


ARABA = os.path.join(tempfile.gettempdir(), 'cizgi-araba')
os.makedirs(ARABA, exist_ok=True)
_araba_ciz(ARABA)
_KUTU = {}
for _p in ('arka', 'on'):
    _a = np.array(Image.open(os.path.join(ARABA, _p + '.png')))[..., 3]
    _ys, _xs = np.where(_a > 40)
    _KUTU[_p] = (_xs.min(), _ys.min(), _xs.max(), _ys.max())


def _bindir(over, lay, a=1.0):
    """lay katmanını over üstüne koyar (çarpılmamış alfa: solarken kararmaz)."""
    m = lay[..., 3:4].astype(np.float32) / 255 * a
    ba = over[..., 3:4].astype(np.float32) / 255 * (1 - m)
    top = m + ba
    renk = (lay[..., :3] * m + over[..., :3] * ba) / np.maximum(top, 1e-4)
    over[...] = np.concatenate([renk, top * 255], 2).astype(np.uint8)


def ef_nota(over, t, t0, t1, yerler, cam=None, boy=62):
    """Yükselip solan notalar. yerler: dünya (x, y) başlangıç noktaları."""
    if not (t0 <= t < t1): return
    for i, (x, y) in enumerate(yerler):
        u = (t - t0) / 1.5 - i * .3
        if u < 0: continue
        u %= 1.0
        px, py = x + math.sin(u * 6 + i) * 18, y - u * 170
        P = lambda a, b: tuple(int(v) for v in cam(np.array([(px + a * boy, py + b * boy)], np.float32))[0])
        o, b = P(0, 0), P(1, 0)
        r = max(6, int((b[0] - o[0]) * .27)); kal = max(4, int(r * .5))
        lay = np.zeros_like(over); renk = RENKLER[i % 3]
        for genis, c in ((kal + 8, KONTUR), (kal, renk)):
            cv2.line(lay, P(.24, 0), P(.24, -1.05), c + (255,), genis, cv2.LINE_AA)
            cv2.line(lay, P(.24, -1.05), P(.68, -.72), c + (255,), genis, cv2.LINE_AA)
            cv2.ellipse(lay, o, (r + (4 if c is KONTUR else 0), int(r * .75) + (4 if c is KONTUR else 0)), -18, 0, 360, c + (255,), -1, cv2.LINE_AA)
        _bindir(over, lay, min(1, u / .12, (1 - u) / .3))


def ef_balon(over, t, t0, t1, xy, uc, yazi, cam=None, boy=60):
    """Konuşma balonu: xy balon merkezi, uc kuyruğun ucu (dünya koordinatı), boy ekran pikseli."""
    if not (t0 <= t < t1): return
    (x, y), (ux, uy) = cam(np.array([xy, uc], np.float32))
    f = ImageFont.truetype(FONT_KAPAK, boy)
    im = Image.new('RGBA', (over.shape[1], over.shape[0]), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    satir = yazi.split('\n')
    g = max(f.getlength(l) for l in satir) / 2 + boy * .55
    h = len(satir) * boy * .6 + boy * .42
    kuy = [(x - boy * .35, y + (h - 8) * (1 if uy > y else -1)), (ux, uy), (x + boy * .35, y + (h - 8) * (1 if uy > y else -1))]
    d.line(kuy, fill=KONTUR + (255,), width=16, joint='curve')
    d.rounded_rectangle([x - g, y - h, x + g, y + h], boy * .6, fill=(255, 255, 255, 255), outline=KONTUR + (255,), width=8)
    d.polygon(kuy, fill=(255, 255, 255, 255))
    for i, l in enumerate(satir):
        d.text((x, y + (i - (len(satir) - 1) / 2) * boy * 1.2), l, font=f, fill=KONTUR + (255,), anchor='mm')
    _bindir(over, np.array(im), min(1, (t - t0) / .15, (t1 - t) / .15))


def kur(s):
    W = s.W
    L = [ln['start'] for ln in s.lines]
    son = s.dur + .45
    c = [0.0] + [l - .05 for l in L[1:]] + [son]
    H = {'anne': 1120, 'baba': 1150, 'ergen': 1030}

    def k(ad, poz, x, y=YER, **kw):
        return K(ad, poz, x=x, y=y, h=kw.pop('h', H.get(ad)), **kw)

    def yuru(t0, t1, x0, x1, y=YER, adim=.42):
        n = max(1, int((t1 - t0) / adim))
        return [(t0 + (t1 - t0) * i / n, x0 + (x1 - x0) * i / n, y) for i in range(n + 1)]

    def araba(t0, t1, x=CX, y=1840, w=900, sofor='anne', ergen='dur'):
        """Araba + içindekiler; hepsi aynı ritimle hafifçe sallanır."""
        o = w / AW
        sol, ust = x - w / 2, y - AH * o
        ortak = lambda px, py: dict(hop=9, yol=yuru(t0, t1, px, px, py, adim=.36))
        def parca(p, z):
            x0, y0, x1, y1 = _KUTU[p]
            px, py = sol + (x0 + x1) / 2 * o, ust + y1 * o
            return K(ARABA, p, x=px, y=py, h=(y1 - y0) * o, hareket=None, z=z, **ortak(px, py))
        def kisi(ad, poz, ux, h):
            px, py = sol + ux * o, ust + 92 * o + h * o
            return K(ad, poz, x=px, y=py, h=h * o, z=1, **ortak(px, py))
        return [parca('arka', 0), kisi('ergen', ergen, 322, 900), kisi(sofor, 'dur', 680, 915), parca('on', 2)]

    P = []
    # 0) Kanca: anne ile ergen arabada yan yana.
    P.append(Plan(c[0], c[1], OKUL, [(0, 2300, 960, 1.0), (c[1], 2300, 980, 1.05)], karakterler=araba(0, c[1], x=2300)))
    # 1) Evde: anne soruyor, ergen "Hiç."
    P.append(Plan(c[1], c[2], SALON, [(c[1], CX, 905, 1.07), (c[2], CX, 905, 1.1)],
                  karakterler=[k('anne', 'konus', CX - 190), k('ergen', 'kizgin', CX + 210, flip=True, z=1)],
                  efektler=[lambda o, t, cam: ef_balon(o, t, W('hiç') - .08, c[2], (CX + 190, 500), (CX + 200, 660), 'Hiç.', cam=cam, boy=70)]))
    # 2) Yan yana, göz göze gelmeden.
    P.append(Plan(c[2], c[3], OKUL, [(c[2], 2300, 1000, 1.08), (c[3], 2300, 1050, 1.18)], karakterler=araba(c[2], c[3], x=2300)))
    # 3) Uzmanlara göre: ergen yakın plan.
    P.append(Plan(c[3], c[4], PARK, [(c[3], CX, 905, 1.08), (c[4], CX, 905, 1.14)],
                  karakterler=[k('ergen', 'dur', CX)]))
    # 4) Tepkini görmeyince: araba, baba direksiyonda.
    P.append(Plan(c[4], c[5], OKUL, [(c[4], 2300, 1050, 1.18), (c[5], 2300, 1000, 1.08)],
                  karakterler=araba(c[4], c[5], x=2300, sofor='baba')))
    # 5) 1. ipucu: açık soru.
    P.append(Plan(c[5], c[6], COCUK, [(c[5], CX, 905, 1.07), (c[6], CX, 905, 1.1)],
                  karakterler=[k('anne', 'konus', CX - 190), k('ergen', 'dur', CX + 210, flip=True, z=1)]))
    # 6) 2. ipucu: sözünü kesme, dinle.
    P.append(Plan(c[6], c[7], SALON, [(c[6], CX, 905, 1.07), (c[7], CX, 905, 1.1)],
                  karakterler=[k('ergen', 'dur', CX - 190), k('baba', 'dur', CX + 200, flip=True, z=1)]))
    # 7) 3. ipucu: zorlama, müzik.
    P.append(Plan(c[7], c[8], OKUL, [(c[7], 2300, 960, 1.0), (c[8], 2300, 980, 1.05)], karakterler=araba(c[7], c[8], x=2300),
                  efektler=[lambda o, t, cam: ef_nota(o, t, W('müzik') - .3, c[8], [(2040, 830), (2500, 830), (2290, 800)], cam=cam)]))
    # 8) Araştırma.
    P.append(Plan(c[8], c[9], COCUK, [(c[8], CX, 905, 1.07), (c[9], CX, 905, 1.12)],
                  karakterler=[k('anne', 'dur', CX - 190), k('ergen', 'dur', CX + 210, flip=True, z=1)]))
    # 9) Araban yoksa: parkta yürüyüş, sonra mutfak.
    yemek = W('yemek') - .15
    P.append(Plan(c[9], yemek, PARK, [(c[9], CX - 60, 905, 1.07), (yemek, CX + 60, 905, 1.1)],
                  karakterler=[k('anne', 'dur', CX - 210, hop=24, yol=yuru(c[9], yemek, CX - 250, CX - 130)),
                               k('ergen', 'dur', CX + 190, hop=24, yol=yuru(c[9], yemek, CX + 150, CX + 270, adim=.46), z=1)]))
    P.append(Plan(yemek, c[10], MUTFAK, [(yemek, CX, 905, 1.07), (c[10], CX, 905, 1.1)],
                  karakterler=[k('baba', 'dur', CX - 190), k('ergen', 'dur', CX + 210, flip=True, z=1)]))
    # 10) Endişe: anne düşünceli.
    P.append(Plan(c[10], c[11], YEMEK, [(c[10], CX, 905, 1.08), (c[11], CX, 905, 1.13)],
                  karakterler=[k('anne', 'dusunceli', CX)]))
    # 11) Gönder: kancadaki kadraja dön.
    P.append(Plan(c[11], c[12], OKUL, [(c[11], 2300, 980, 1.05), (c[12], 2300, 960, 1.0)], karakterler=araba(c[11], c[12], x=2300)))

    cues = [{'t': round(t, 3), 'type': 'whoosh'} for t in c[1:-1]]
    return {
        'planlar': P,
        'sure': son,
        'kapak': {'ust': 'evde susan ergen', 'dev': 'arabada', 'alt': 'neden açılır?', 'until': c[1] - .4, 'y': .155},
        'kartlar': [(c[2] + .05, c[3] - .05, 'Yan yana', 'göz göze gelmeden', .2),
                    (c[3] + .05, c[4] - .05, 'Kaynak', 'ABD Sağlık Bakanlığı, Cleveland Clinic', .17),
                    (c[4] + .05, c[5] - .05, 'Tepkini görmeyince', 'anlatmak kolaylaşır', .2),
                    (c[5] + .05, c[6] - .05, '1. Açık soru sor', '"En zor kısmı neydi?"', .17),
                    (c[6] + .05, c[7] - .05, '2. Sadece dinle', 'öğüt vermeden', .17),
                    (c[7] + .05, c[8] - .05, '3. Zorlama', 'müzik de olur', .2),
                    (c[8] + .05, W('dikkatle') - .05, 'Kaynak', 'Reading Üniv., 13-16 yaş', .17),
                    (W('dikkatle'), c[9] - .05, 'Dinlenen ergen', 'yine anlatmak istiyor', .17),
                    (c[9] + .05, yemek - .05, 'Araba yoksa', 'birlikte yürüyün', .17),
                    (yemek + .05, c[10] - .05, 'Ya da mutfakta', 'birlikte yemek yapın', .17),
                    (c[10] + .05, c[11] - .05, 'Endişen varsa', 'çocuk doktoruna danış', .17),
                    (c[11] + .05, son, 'Bir tanıdığına gönder', 'o da öğrensin', .2)],
        'altyazi_y': .8,
        'cues': cues,
    }
