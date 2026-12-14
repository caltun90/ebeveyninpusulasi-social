# Henüz konuşmuyor ama kitap oku (Pazar: Bunu bilmiyordum, 0-1 yaş). Çizgi stili, kütüphane.
# Kütüphanede kitap yok: açık resimli kitap ef_kitap ile kodla çizilir (kalın kahve kontür, düz renk).
import math
import numpy as np
import cv2
from motor import Karakter as K, Plan

SALON, BEBEK_ODASI, GECE = 'salon.jpg', 'bebek-odasi.jpg', 'gece-odasi.jpg'
YER = 1720
CX = 1720

KONTUR = (74, 44, 30)


def ef_kitap(over, t, t0, t1, xy, w=230, cam=None, aci=0.0, salla=0.0):
    """Açık resimli bir kitap (dünya koordinatında merkez xy, genişlik w)."""
    if not (t0 <= t < t1): return
    a = min(1.0, (t - t0) / .2 if t0 > 0 else 1.0, (t1 - t) / .2)
    x, y = xy
    y += math.sin(t * 3.2) * salla
    hw, hh = w / 2, w * .34
    ang = math.radians(aci + math.sin(t * 2.1) * 2)
    def P(px, py):
        q = np.array([[x + px * math.cos(ang) - py * math.sin(ang), y + px * math.sin(ang) + py * math.cos(ang)]], np.float32)
        return cam(q)[0] if cam else q[0]
    def poly(pts):
        return np.array([P(*p) for p in pts], np.int32)
    lay = np.zeros_like(over)
    kal = max(3, int(np.linalg.norm(P(0, 0) - P(w * .03, 0))))
    kapak = poly([(-hw - 10, -hh + 8), (0, -hh + 22), (hw + 10, -hh + 8), (hw + 10, hh + 12), (0, hh + 24), (-hw - 10, hh + 12)])
    cv2.fillPoly(lay, [kapak], (38, 140, 130, 255), cv2.LINE_AA)
    cv2.polylines(lay, [kapak], True, KONTUR + (255,), kal, cv2.LINE_AA)
    for s in (-1, 1):
        sayfa = poly([(0, -hh + 14), (s * hw, -hh), (s * hw, hh), (0, hh + 14)])
        cv2.fillPoly(lay, [sayfa], (255, 246, 226, 255), cv2.LINE_AA)
        cv2.polylines(lay, [sayfa], True, KONTUR + (255,), kal, cv2.LINE_AA)
    # sol sayfa: güneş; sağ sayfa: kırmızı top
    def daire(px, py, r, renk):
        c = P(px, py); rr = int(np.linalg.norm(P(px + r, py) - c))
        cv2.circle(lay, tuple(int(v) for v in c), rr, renk + (255,), -1, cv2.LINE_AA)
        cv2.circle(lay, tuple(int(v) for v in c), rr, KONTUR + (255,), max(2, kal - 1), cv2.LINE_AA)
    daire(-hw * .5, -hh * .1, w * .11, (255, 196, 60))
    daire(hw * .5, hh * .05, w * .12, (230, 80, 70))
    lay[..., 3] = (lay[..., 3].astype(np.float32) * a).astype(np.uint8)
    m = lay[..., 3:4].astype(np.float32) / 255
    over[...] = (over * (1 - m) + lay * m).astype(np.uint8)


def kur(s):
    W = s.W
    L = [ln['start'] for ln in s.lines]
    son = s.dur + .45
    c = [0.0] + [l - .05 for l in L[1:]] + [son]

    H = {'anne': {'cokme': 760, 'konus': 1120, 'dur': 1120, 'dusunceli': 1120, 'kucak': 1120},
         'bebek': {'otur': 430, 'gul': 450, 'agla': 470, 'emekle': 300}}

    def k(ad, poz, x, y=YER, **kw):
        p = poz if isinstance(poz, str) else poz[0][1]
        return K(ad, poz, x=x, y=y, h=kw.pop('h', H[ad][p]), **kw)

    def kitap(t0, t1, xy, **kw):
        return lambda o, t, cam: ef_kitap(o, t, t0, t1, xy, cam=cam, **kw)

    AX, BX = CX - 260, CX + 200          # anne ve bebek
    KX, KY = CX - 60, YER - 280          # aralarındaki kitap
    P = []
    # 0) Kanca: bebek tek başına, önünde açık kitap; kapak yazısı.
    P.append(Plan(c[0], c[1], BEBEK_ODASI, [(0, CX, 1290, 1.45), (c[1], CX, 1300, 1.55)],
                  karakterler=[k('bebek', 'otur', CX + 40)],
                  efektler=[kitap(c[0], c[1], (CX + 205, YER - 90), w=190, aci=8)]))
    # 1) AAP doğumdan itibaren öneriyor: anne anlatıyor, bebek oturuyor.
    P.append(Plan(c[1], c[2], SALON, [(c[1], CX - 30, 1000, 1.08), (c[2], CX - 30, 1000, 1.12)],
                  karakterler=[k('anne', 'konus', CX - 250), k('bebek', 'otur', CX + 230)]))
    # 2) Kelimeleri anlamasa da sesini öğreniyor: kucakta bebek.
    P.append(Plan(c[2], c[3], BEBEK_ODASI, [(c[2], CX, 1150, 1.25), (c[3], CX, 1170, 1.35)],
                  karakterler=[k('anne', 'kucak', CX)]))
    # 3) Kucağında geçen dakikalar: anne çökmüş, bebek gülüyor, kitap ortada.
    P.append(Plan(c[3], c[4], SALON, [(c[3], CX - 40, 1330, 1.14), (c[4], CX, 1340, 1.22)],
                  karakterler=[k('anne', 'cokme', AX), k('bebek', 'gul', BX)],
                  efektler=[kitap(c[3], c[4], (KX, KY))]))
    # 4) İpucu 1: resimleri göster.
    P.append(Plan(c[4], c[5], BEBEK_ODASI, [(c[4], CX + 60, 1330, 1.16), (c[5], CX - 20, 1330, 1.24)],
                  karakterler=[k('anne', 'cokme', AX), k('bebek', 'otur', BX)],
                  efektler=[kitap(c[4], c[5], (KX, KY))]))
    # 5) İpucu 2: sesini değiştir, hayvan sesleri.
    P.append(Plan(c[5], c[6], SALON, [(c[5], CX - 30, 1000, 1.08), (c[6], CX - 30, 1000, 1.12)],
                  karakterler=[k('anne', 'konus', CX - 250), k('bebek', 'gul', CX + 230, hareket='kahkaha')]))
    # 6) İpucu 3: kitabı ağzına götürürse kızma.
    P.append(Plan(c[6], c[7], BEBEK_ODASI, [(c[6], CX, 1330, 1.45), (c[7], CX, 1340, 1.55)],
                  karakterler=[k('bebek', 'otur', CX + 40)],
                  efektler=[kitap(c[6], c[7], (CX + 110, YER - 200), w=150, aci=-25, salla=8)]))
    # 7) Huzursuzlanıyorsa kapat.
    P.append(Plan(c[7], c[8], BEBEK_ODASI, [(c[7], CX, 1000, 1.08), (c[8], CX, 1000, 1.12)],
                  karakterler=[k('anne', 'dusunceli', CX - 250), k('bebek', 'agla', CX + 230, hareket='titre')]))
    # 8) Aynı kitabı defalarca isterse: salon, kitap ortada.
    P.append(Plan(c[8], c[9], SALON, [(c[8], CX + 40, 1330, 1.16), (c[9], CX - 40, 1330, 1.22)],
                  karakterler=[k('anne', 'cokme', AX), k('bebek', 'gul', BX)],
                  efektler=[kitap(c[8], c[9], (KX, KY))]))
    # 9) Ekran yerine basılı kitap.
    P.append(Plan(c[9], c[10], BEBEK_ODASI, [(c[9], CX - 20, 1330, 1.14), (c[10], CX + 20, 1340, 1.2)],
                  karakterler=[k('anne', 'cokme', AX), k('bebek', 'otur', BX)],
                  efektler=[kitap(c[9], c[10], (KX, KY))]))
    # 10) Uykudan önce kısa bir kitap: gece odası, kucakta bebek.
    P.append(Plan(c[10], c[11], GECE, [(c[10], CX, 1150, 1.25), (c[11], CX, 1170, 1.33)],
                  karakterler=[k('anne', 'kucak', CX)]))
    # 11) Gönder: kancadaki bebek odası kadrajına dön, anne yanında.
    P.append(Plan(c[11], c[12], BEBEK_ODASI, [(c[11], CX - 20, 1330, 1.16), (c[12], CX, 1310, 1.4)],
                  karakterler=[k('anne', 'cokme', AX), k('bebek', 'gul', BX)],
                  efektler=[kitap(c[11], c[12], (KX, KY))]))

    cues = [{'t': round(t, 3), 'type': 'whoosh'} for t in c[1:-1]]
    return {
        'planlar': P,
        'sure': son,
        'kapak': {'ust': 'konuşmasa da', 'dev': 'kitap', 'alt': 'oku', 'until': c[1] - .05, 'y': .2},
        'kartlar': [(W('doğumdan') - .1, c[2] - .05, 'Doğumdan itibaren', 'Amerikan Pediatri Akademisi', .2),
                    (c[4] + .05, c[5] - .05, '1. Resimleri göster', 'adlarını söyle', .2),
                    (c[5] + .05, c[6] - .05, '2. Sesini değiştir', 'hayvan seslerini çıkar', .2),
                    (c[6] + .05, c[7] - .05, '3. Kemirirse kızma', 'bu yaşta çok normal', .2),
                    (c[7] + .05, c[8] - .05, 'Huzursuzsa kapat', 'bitirmek zorunda değilsin', .2),
                    (c[8] + .05, c[9] - .05, 'Tekrarı sever', 've tekrarla öğrenir', .2),
                    (c[9] + .05, c[10] - .05, 'Ekran yerine kitap', 'sohbeti o başlatır', .2),
                    (c[10] + .05, c[11] - .05, 'Kaynak', 'AAP, HSE (İrlanda), NHS', .2),
                    (c[11] + .05, son, 'Bir tanıdığına gönder', 'o da bilsin', .2)],
        'altyazi_y': .8,
        'cues': cues,
    }
