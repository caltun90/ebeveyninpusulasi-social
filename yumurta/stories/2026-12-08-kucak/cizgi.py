# "Kucağa alma, alışır" doğru mu? (0-1 yaş, Büyüklerin dediği ve bilim). Çizgi stili, kütüphane.
from motor import Karakter as K, Plan, ef_ok

SALON, BEBEK_ODASI, GECE, PARK = 'salon.jpg', 'bebek-odasi.jpg', 'gece-odasi.jpg', 'park.jpg'
YER = 1720
CX = 1720


def kur(s):
    W = s.W
    L = [ln['start'] for ln in s.lines]
    son = s.dur + .45
    c = [0.0] + [l - .05 for l in L[1:]] + [son]

    H = {'anne': {'cokme': 760, 'kucak': 1120, 'konus': 1120, 'dur': 1120, 'dusunceli': 1120},
         'anneanne': {'dur': 1080, 'konus': 1080},
         'bebek': {'otur': 430, 'gul': 450, 'agla': 470, 'emekle': 300},
         'okuloncesi': {'dur': 640, 'uzgun': 640}}

    def k(ad, poz, x, y=YER, **kw):
        p = poz if isinstance(poz, str) else poz[0][1]
        return K(ad, poz, x=x, y=y, h=kw.pop('h', H[ad][p]), **kw)

    P = []
    # 0) Kanca: anneanne parmağı havada, yanında bebek kucakta anne.
    P.append(Plan(c[0], c[1], SALON, [(0, CX - 100, 1060, 1.25), (c[1], CX - 90, 1070, 1.3)],
                  karakterler=[k('anneanne', 'konus', CX - 330), k('anne', 'kucak', CX + 280)]))
    # 1) Bilim tam tersini söylüyor: geniş kadraj.
    P.append(Plan(c[1], c[2], SALON, [(c[1], CX, 1250, 1.12), (c[2], CX, 1260, 1.05)],
                  karakterler=[k('anneanne', 'dur', CX - 330), k('anne', 'kucak', CX + 280)]))
    # 2) AAP: bebek ilgiyle şımartılamaz.
    P.append(Plan(c[2], c[3], BEBEK_ODASI, [(c[2], CX, 1060, 1.15), (c[3], CX, 1080, 1.22)],
                  karakterler=[k('anne', 'kucak', CX)]))
    # 3) Hemen karşılık verilen bebek daha az ağlar: gece, bebek ağlar, anne gelir, bebek güler.
    P.append(Plan(c[3], c[4], GECE, [(c[3], CX + 230, 1420, 1.4), (c[4], CX, 1330, 1.15)],
                  karakterler=[k('bebek', [(c[3], 'agla'), (W('az') - .1, 'gul')], CX + 230,
                                 hareket=[(c[3], 'titre'), (W('az') - .1, 'nefes')]),
                               k('anne', 'cokme', CX - 280, yol=[(c[3], CX - 900, YER), (W('karşılık'), CX - 280, YER)])]))
    # 4) Ağlamak onun bildiği tek dil.
    P.append(Plan(c[4], c[5], BEBEK_ODASI, [(c[4], CX, 1420, 1.55), (c[5], CX, 1440, 1.65)],
                  karakterler=[k('bebek', 'agla', CX, hareket='titre')]))
    # 5) Güvenebileceğim biri var: kucakta bebek, yakın.
    P.append(Plan(c[5], c[6], SALON, [(c[5], CX, 1080, 1.25), (c[6], CX, 1060, 1.35)],
                  karakterler=[k('anne', 'kucak', CX)]))
    # 6) İleride rahat, kendine güvenen çocuk: parkta okul öncesi kız.
    P.append(Plan(c[6], c[7], PARK, [(c[6], CX, 1300, 1.25), (c[7], CX, 1320, 1.15)],
                  karakterler=[k('anne', 'dur', CX - 300), k('okuloncesi', 'dur', CX + 220)]))
    # 7) Kucak güven dersi: anne ve anneanne.
    P.append(Plan(c[7], c[8], SALON, [(c[7], CX, 1250, 1.08), (c[8], CX, 1260, 1.15)],
                  karakterler=[k('anneanne', 'dur', CX - 330), k('anne', 'kucak', CX + 280)]))
    # 8) Anneanne, sen de onu kucağında büyüttün: anneanne yakın.
    P.append(Plan(c[8], c[9], SALON, [(c[8], CX - 300, 1150, 1.3), (c[9], CX - 280, 1160, 1.38)],
                  karakterler=[k('anneanne', 'dur', CX - 330), k('anne', 'kucak', CX + 280)]))
    # 9) Gönder: kancadaki kadraja dön.
    P.append(Plan(c[9], c[10], SALON, [(c[9], CX, 1250, 1.1), (c[10], CX - 100, 1060, 1.25)],
                  karakterler=[k('anneanne', 'konus', CX - 330), k('anne', 'kucak', CX + 280)]))

    cues = [{'t': round(t, 3), 'type': 'whoosh'} for t in c[1:-1]]
    return {
        'planlar': P,
        'sure': son,
        'kapak': {'ust': '"kucağa alma', 'dev': 'alışır"', 'alt': 'doğru mu?', 'until': W('bilim') - .1, 'y': .5},
        'kartlar': [(W('amerikan') - .1, c[3] - .05, 'Bebek ilgiyle şımartılmaz', 'Amerikan Pediatri Akademisi (AAP)', .42),
                    (W('az') - .3, c[4] - .05, 'Daha az ağlıyor', 'hemen karşılık verilen bebek', .42),
                    (W('güvenebileceğim') - .1, c[6] - .05, 'Güvendiğim biri var', 'bebeğin her kucakta öğrendiği', .42),
                    (W('kucak') - .1, c[8] - .05, 'Kucak bir güven dersi', 'kötü alışkanlık değil', .42),
                    (W('hem') - .05, c[9] - .05, 'Kaynak', 'AAP, Raising Children Network', .42),
                    (W('bunu') - .05, son, 'Anneanneye gönder', 'babaanneye de, "alışır" diyenlere', .42)],
        'altyazi_y': .8,
        'cues': cues,
    }
