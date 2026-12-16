# Yürüteç yürümeyi hızlandırmıyor (Çarşamba: Büyüklerin dediği ve bilim, 0-1 yaş). Çizgi stili, kütüphane.
# Kütüphanede yürüteç yok: ef_yurutec ile kodla çizilir (kalın kahve kontür, düz renk), bebek `otur` pozunun önüne biner.
import math
import numpy as np
import cv2
from motor import Karakter as K, Plan, keyed, ef_hiz_cizgileri

SALON, BEBEK_ODASI, MUTFAK, COCUK = 'salon.jpg', 'bebek-odasi.jpg', 'mutfak.jpg', 'cocuk-odasi.jpg'
YER = 1720
CX = 1720
KALK = 95            # yürüteçteki bebek yerden bu kadar yukarıda (oturak)

KONTUR = (74, 44, 30)
TEAL = (38, 150, 140)
KREM = (255, 240, 214)


def ef_yurutec(over, t, t0, t1, xy, cam=None, w=470):
    """Yürüteç: tekerlekli taban, iki ön ayak, düğmeli tepsi. xy = bebeğin ayak hizası (yerde), ya da t'ye göre fonksiyon."""
    if not (t0 <= t < t1): return
    x, y = xy(t) if callable(xy) else xy
    lay = np.zeros_like(over)
    z = float(np.linalg.norm(cam(np.array([[1, 0]], np.float32))[0] - cam(np.array([[0, 0]], np.float32))[0])) if cam else 1.0
    kal = max(3, int(9 * z))
    def C(px, py):
        q = np.array([[x + px, y + py]], np.float32)
        return cam(q)[0] if cam else q[0]
    def poly(pts):
        return np.array([C(*p) for p in pts], np.int32)
    def ciz(pts, renk):
        pp = poly(pts)
        cv2.fillPoly(lay, [pp], renk + (255,), cv2.LINE_AA)
        cv2.polylines(lay, [pp], True, KONTUR + (255,), kal, cv2.LINE_AA)
    def elips(cx_, cy_, rx, ry, a0=0, a1=360, n=40):
        return [(cx_ + rx * math.cos(math.radians(a0 + (a1 - a0) * i / n)),
                 cy_ + ry * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]
    hw = w / 2
    ty = -KALK - 150                      # tepsi hizası (bebeğin beli)
    # taban halkası (ön yarısı kalın bant)
    dis = elips(0, -28, hw + 20, 40, 0, 180)
    ic = elips(0, -28, hw - 10, 24, 180, 0)
    ciz(dis + ic, TEAL)
    # ön ayaklar (tepsiden tabana)
    for s in (-1, 1):
        ciz([(s * (hw - 40), ty + 20), (s * (hw - 10), ty + 20), (s * (hw + 8), -40), (s * (hw - 22), -40)], KREM)
    # tekerlekler
    for px in (-hw + 10, 0, hw - 10):
        c = C(px, -2); r = int(18 * z)
        cv2.circle(lay, tuple(int(v) for v in c), r, (90, 90, 96, 255), -1, cv2.LINE_AA)
        cv2.circle(lay, tuple(int(v) for v in c), r, KONTUR + (255,), max(2, kal - 2), cv2.LINE_AA)
    # tepsi: önde kalın bant (bebeğin önünden geçer)
    ust = elips(0, ty, hw + 10, 34, 0, 180)
    alt = elips(0, ty + 40, hw + 10, 40, 180, 0)
    ciz(ust + alt, (255, 196, 70))
    # tepsideki renkli düğmeler
    for px, renk in ((-130, (230, 80, 70)), (-40, (80, 160, 230)), (60, (120, 200, 90)), (150, (240, 140, 200))):
        c = C(px, ty + 52); r = int(15 * z)
        cv2.circle(lay, tuple(int(v) for v in c), r, renk + (255,), -1, cv2.LINE_AA)
        cv2.circle(lay, tuple(int(v) for v in c), r, KONTUR + (255,), max(2, kal - 3), cv2.LINE_AA)
    m = lay[..., 3:4].astype(np.float32) / 255
    over[...] = (over * (1 - m) + lay * m).astype(np.uint8)


def kur(s):
    W = s.W
    L = [ln['start'] for ln in s.lines]
    son = s.dur + .45
    c = [0.0] + [l - .05 for l in L[1:]] + [son]

    H = {'anne': {'cokme': 760, 'konus': 1120, 'dur': 1120, 'dusunceli': 1120, 'kucak': 1120},
         'anneanne': {'dur': 1080, 'konus': 1080},
         'bebek': {'otur': 430, 'gul': 450, 'agla': 470, 'emekle': 300}}

    def k(ad, poz, x, y=YER, **kw):
        p = poz if isinstance(poz, str) else poz[0][1]
        return K(ad, poz, x=x, y=y, h=kw.pop('h', H[ad][p]), **kw)

    def yurutecli(poz, x, t0, t1, yol=None, **kw):
        """Yürüteçteki bebek: karakter + yürüteç efekti (yol varsa birlikte gider)."""
        if yol:
            bebek = k('bebek', poz, x, y=YER - KALK, yol=[(a, b, YER - KALK) for a, b in yol], **kw)
            xy = lambda t: (keyed([(a, b) for a, b in yol], t)[0], YER)
        else:
            bebek = k('bebek', poz, x, y=YER - KALK, **kw)
            xy = (x, YER)
        return bebek, (lambda o, t, cam: ef_yurutec(o, t, t0, t1, xy, cam=cam))

    P = []
    # 0) Kanca: bebek odasında yürüteçteki bebek, tek başına; kapak yazısı.
    b, e = yurutecli('otur', CX, c[0], c[1])
    P.append(Plan(c[0], c[1], BEBEK_ODASI, [(0, CX, 1270, 1.4), (c[1], CX, 1280, 1.5)], karakterler=[b], efektler=[e]))
    # 1) Büyüklerimiz "alın, çabuk yürüsün" der: anneanne anlatıyor, anne dinliyor.
    P.append(Plan(c[1], c[2], SALON, [(c[1], CX - 60, 930, 1.08), (c[2], CX - 20, 930, 1.12)],
                  karakterler=[k('anneanne', 'konus', CX - 230), k('anne', 'dur', CX + 230, flip=True)]))
    # 2) Doktorlar tam tersini söylüyor: anne anlatıyor, yürüteçteki bebek.
    b, e = yurutecli('otur', CX + 200, c[2], c[3])
    P.append(Plan(c[2], c[3], MUTFAK, [(c[2], CX - 10, 1150, 1.06), (c[3], CX + 20, 1150, 1.1)],
                  karakterler=[k('anne', 'konus', CX - 240), b], efektler=[e]))
    # 3) Yerde öğrenir: emekleyen bebek salonda soldan sağa.
    P.append(Plan(c[3], c[4], SALON, [(c[3], CX - 120, 1450, 1.4), (c[4], CX + 120, 1460, 1.48)],
                  karakterler=[k('bebek', 'emekle', CX - 260, yol=[(c[3], CX - 260, YER), (c[4], CX + 220, YER)])]))
    # 4) Yürüteç tutunup kalkmayı öğretmez: yakın, bebek yürüteçte.
    b, e = yurutecli('otur', CX, c[4], c[5])
    P.append(Plan(c[4], c[5], BEBEK_ODASI, [(c[4], CX + 60, 1290, 1.35), (c[5], CX - 20, 1300, 1.45)], karakterler=[b], efektler=[e]))
    # 5) Saniyede neredeyse 1 metre: yürüteçli bebek mutfakta hızla kayıyor, hız çizgileri.
    yol5 = [(c[5], CX - 420), (c[5] + (c[6] - c[5]) * .5, CX + 60), (c[6], CX + 380)]
    b, e = yurutecli('gul', CX - 420, c[5], c[6], yol=yol5)
    hiz = lambda o, t, cam: ef_hiz_cizgileri(o, t, (keyed(yol5, t)[0] - 200, YER - 230), 1, cam=cam)
    P.append(Plan(c[5], c[6], MUTFAK, [(c[5], CX - 300, 1320, 1.22), (c[6], CX + 260, 1320, 1.22)], karakterler=[b], efektler=[e, hiz]))
    # 6) Merdivenden düşme; çoğu yetişkin yanındayken: anne düşünceli, bebek ağlıyor.
    b, e = yurutecli('agla', CX + 200, c[6], c[7], hareket='titre')
    P.append(Plan(c[6], c[7], SALON, [(c[6], CX - 10, 1150, 1.06), (c[7], CX + 20, 1150, 1.1)],
                  karakterler=[k('anne', 'dusunceli', CX - 240), b], efektler=[e]))
    # 7) Kanada yasakladı, AAP yasak istiyor: anne anlatıyor, anneanne dinliyor.
    P.append(Plan(c[7], c[8], SALON, [(c[7], CX + 20, 1000, 1.08), (c[8], CX - 20, 1000, 1.12)],
                  karakterler=[k('anne', 'konus', CX - 230), k('anneanne', 'dur', CX + 230)]))
    # 8) Yürüteç yerine şu üçü: anne çökmüş, bebek yerde gülüyor.
    P.append(Plan(c[8], c[9], BEBEK_ODASI, [(c[8], CX - 40, 1330, 1.14), (c[9], CX + 20, 1340, 1.22)],
                  karakterler=[k('anne', 'cokme', CX - 260), k('bebek', 'gul', CX + 200)]))
    # 9) İpucu 1: bol bol yerde: emekleyen bebek, anne çökmüş.
    P.append(Plan(c[9], c[10], COCUK, [(c[9], CX, 1330, 1.14), (c[10], CX + 40, 1340, 1.2)],
                  karakterler=[k('anne', 'cokme', CX - 300),
                               k('bebek', 'emekle', CX + 20, yol=[(c[9], CX - 10, YER), (c[10], CX + 200, YER)])]))
    # 10) İpucu 2: tutunacak sağlam koltuk: salonda bebek oturuyor, anne çökmüş.
    P.append(Plan(c[10], c[11], SALON, [(c[10], CX + 40, 1330, 1.14), (c[11], CX - 20, 1340, 1.22)],
                  karakterler=[k('anne', 'cokme', CX - 260), k('bebek', 'otur', CX + 200)]))
    # 11) İpucu 3: tekerleksiz, sabit oyun merkezi: anne anlatıyor, bebek gülüyor.
    P.append(Plan(c[11], c[12], MUTFAK, [(c[11], CX - 10, 1150, 1.06), (c[12], CX + 20, 1150, 1.1)],
                  karakterler=[k('anne', 'konus', CX - 220), k('bebek', 'gul', CX + 210)]))
    # 12) Gönder: kancadaki bebek odası kadrajına dön, bebek artık yerde, anne yanında.
    P.append(Plan(c[12], c[13], BEBEK_ODASI, [(c[12], CX - 20, 1330, 1.16), (c[13], CX, 1310, 1.4)],
                  karakterler=[k('anne', 'cokme', CX - 260), k('bebek', 'gul', CX + 200)]))

    cues = [{'t': round(t, 3), 'type': 'whoosh'} for t in c[1:-1]]
    return {
        'planlar': P,
        'sure': son,
        'kapak': {'ust': 'yürüteç yürümeyi', 'dev': 'hızlandırmaz', 'alt': 'bilim ne diyor?', 'until': c[1] - .05, 'y': .2},
        'kartlar': [(W('alın') - .1, c[2] - .05, '"Alın, çabuk yürüsün"', 'peki bilim ne diyor?', .2),
                    (W('geciktirebilir') - .3, c[3] - .05, 'Yürüteç yürümeyi', 'geciktirebilir', .42),
                    (c[3] + .05, c[4] - .05, 'Yürümeyi yerde öğrenir', 'emekle, tutun, kalk', .2),
                    (c[4] + .05, c[5] - .05, 'Dengeyi öğretmez', 'tutunup kalkmayı da', .2),
                    (W('saniyede') - .1, c[6] - .05, 'Saniyede ~1 metre', 'çok hızlı gider', .2),
                    (c[6] + .05, c[7] - .05, 'En sık kaza: merdiven', 'çoğu yetişkin yanındayken', .42),
                    (c[7] + .05, W('amerikan') - .1, 'Kanada: satış yasak', '2004\'ten beri', .2),
                    (W('amerikan') - .1, c[8] - .05, 'Kaynak', 'AAP, Harvard Health, Nationwide', .2),
                    (c[9] + .05, c[10] - .05, '1. Bol bol yerde', 'güvenli bir alanda', .2),
                    (c[10] + .05, c[11] - .05, '2. Tutunacak eşya', 'sağlam koltuk ya da sehpa', .2),
                    (c[11] + .05, c[12] - .05, '3. Tekerleksiz, sabit', 'oyun merkezi seç', .42),
                    (c[12] + .05, son, 'Bir tanıdığına gönder', 'işine yarayabilir', .2)],
        'altyazi_y': .8,
        'cues': cues,
    }
