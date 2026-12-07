# Bebeğin "agu"su: ver ve al (0-1 yaş). Çizgi stili, karakter ve mekân kütüphanesi (karakter/, arkaplan/).
from motor import Karakter as K, Plan, ef_ok, ef_vurgu

SALON, BEBEK_ODASI, MUTFAK = 'salon.jpg', 'bebek-odasi.jpg', 'mutfak.jpg'
YER = 1720          # salon ve bebek odasında halının ortası (dünya pikseli; arka plan yüksekliği 1920)
CX = 1720           # sahnenin ortası


def kur(s):
    W = s.W
    L = [ln['start'] for ln in s.lines]
    son = s.dur + .45
    c = [0.0] + [l - .05 for l in L[1:]] + [son]

    def anne(poz='cokme', **kw):
        h = {'cokme': 760, 'kucak': 1120, 'konus': 1120, 'dur': 1120, 'dusunceli': 1120}[poz if isinstance(poz, str) else poz[0][1]]
        d = dict(x=CX - 330, y=YER, h=h); d.update(kw); return K('anne', poz, **d)

    def bebek(poz='otur', **kw):
        h = {'otur': 430, 'gul': 450, 'agla': 470, 'emekle': 300}[poz if isinstance(poz, str) else poz[0][1]]
        d = dict(x=CX + 260, y=YER, h=h); d.update(kw); return K('bebek', poz, **d)

    yakin = lambda t0, t1, x=CX, y=1380, z0=1.35, z1=1.45: [(t0, x, y, z0), (t1, x, y + 20, z1)]
    P = []
    # 0) Kanca: bebek tek başına, top elinde, kapak yazısı.
    P.append(Plan(c[0], c[1], SALON, [(0, CX + 260, 1420, 1.55), (c[1], CX + 260, 1440, 1.62)],
                  karakterler=[bebek('otur')]))
    # 1) O minik ses aslında sana atılmış bir top: bebek güler, top anneye uçar.
    P.append(Plan(c[1], c[2], SALON, [(c[1], CX, 1300, 1.1), (c[2], CX - 40, 1320, 1.18)],
                  karakterler=[anne('cokme'), bebek('gul')],
                  efektler=[lambda o, t, cam: ef_ok(o, t, W('atılmış') - .15, c[2], (CX + 200, 1420), (CX - 180, 1300), 'top', cam, renk=(255, 170, 60), yazi_yeri=(CX, 1180))]))
    # 2) Harvard: ver ve al (kart).
    P.append(Plan(c[2], c[3], SALON, [(c[2], CX, 1250, 1.0), (c[3], CX, 1280, 1.06)],
                  karakterler=[anne('konus', x=CX - 380), bebek('otur')]))
    # 3) Bebek bir sesle, bir bakışla ya da ağlayarak topu atar.
    P.append(Plan(c[3], c[4], BEBEK_ODASI, [(c[3], CX, 1400, 1.4), (c[4], CX, 1420, 1.5)],
                  karakterler=[bebek([(c[3], 'otur'), (W('ağlayarak') - .1, 'agla')], x=CX, hareket=[(c[3], 'nefes'), (W('ağlayarak') - .1, 'titre')])]))
    # 4) Göz göze gelip cevap verdiğinde top geri döner.
    P.append(Plan(c[4], c[5], SALON, [(c[4], CX - 60, 1300, 1.2), (c[5], CX, 1320, 1.12)],
                  karakterler=[anne('cokme'), bebek([(c[4], 'otur'), (W('döner') - .1, 'gul')])],
                  efektler=[lambda o, t, cam: ef_ok(o, t, W('cevap') - .1, c[5], (CX - 180, 1260), (CX + 200, 1420), None, cam, renk=(255, 170, 60))]))
    # 5) Karşılıklı oyun beyindeki bağlantıları kurar: kucakta bebek.
    P.append(Plan(c[5], c[6], BEBEK_ODASI, [(c[5], CX, 1150, 1.25), (c[6], CX, 1180, 1.35)],
                  karakterler=[anne('kucak', x=CX)]))
    # 6) Konuşmadan dil merkezlerini besler: bebek emekler.
    P.append(Plan(c[6], c[7], SALON, [(c[6], CX, 1450, 1.45), (c[7], CX + 120, 1450, 1.45)],
                  karakterler=[K('bebek', 'emekle', 0, 0, 300, yol=[(c[6], CX - 250, YER), (c[7], CX + 250, YER)])]))
    # 7) Peki evde ne yapabilirsin?
    P.append(Plan(c[7], c[8], MUTFAK, [(c[7], 1700, 1250, 1.2), (c[8], 1700, 1220, 1.3)],
                  karakterler=[anne('dusunceli', x=1700, y=1760)]))
    # 8-10) Üç ipucu: anne ve bebek halıda.
    P.append(Plan(c[8], c[9], SALON, [(c[8], CX - 40, 1330, 1.12), (c[9], CX, 1350, 1.2)],
                  karakterler=[anne('cokme'), bebek('otur')]))
    P.append(Plan(c[9], c[10], SALON, [(c[9], CX - 200, 1250, 1.3), (c[10], CX - 160, 1260, 1.2)],
                  karakterler=[anne('konus', x=CX - 380), bebek('otur')]))
    P.append(Plan(c[10], c[11], SALON, [(c[10], CX - 20, 1330, 1.12), (c[11], CX + 40, 1360, 1.22)],
                  karakterler=[anne('cokme'), bebek([(c[10], 'otur'), (W('bırak') + .1, 'gul')])]))
    # 11) Mükemmel olmak zorunda değilsin.
    P.append(Plan(c[11], c[12], SALON, [(c[11], CX, 1150, 1.2), (c[12], CX, 1180, 1.1)],
                  karakterler=[anne('kucak', x=CX - 100)]))
    # 12) Döngü: kancadaki kadraja dön.
    P.append(Plan(c[12], c[13], SALON, [(c[12], CX + 60, 1360, 1.25), (c[13], CX + 260, 1420, 1.55)],
                  karakterler=[anne('cokme'), bebek('otur')]))

    cues = [{'t': round(t, 3), 'type': 'whoosh'} for t in c[1:-1]]
    return {
        'planlar': P,
        'sure': son,
        'kapak': {'ust': 'bebeğin', 'dev': 'agu', 'alt': 'aslında bir soru', 'until': W('minik') - .2, 'y': .15},
        'kartlar': [(W('harvard') - .1, c[3] - .05, 'ver ve al', 'Harvard Çocuk Gelişimi Merkezi', .42),
                    (W('bağlantıları') - .2, c[6] - .05, 'Beyin bağlantıları', 'karşılıklı oyunla kurulur ve güçlenir', .42),
                    (W('bir', 4) - .05, c[9] - .05, '1. Onun baktığına bak', 'ilgisini takip et', .42),
                    (W('iki') - .05, c[10] - .05, '2. Adını söyle', '"Bu bir top!"', .42),
                    (W('üç') - .05, c[11] - .05, '3. Sus, sıra onda', 'cevap vermesini bekle', .42),
                    (W('mükemmel') - .1, c[12] - .05, 'Kaynak', 'Harvard Developing Child, NAEYC', .42)],
        'altyazi_y': .8,
        'cues': cues,
    }
