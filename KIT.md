# Ebeveynin Pusulası video kiti

Instagram (@ebeveyninpusulasi) ve TikTok için günde 1 dikey, yaklaşık 1 dakikalık çocuk gelişimi videosu.
Üretim yöntemi: **çizgi stili** (`cizgi/README.md`, Demek O Yüzden'den alındı). Karakterler `karakter/`, mekânlar `arkaplan/`
kütüphanesinden gelir, `cizgi/motor.py` bunları kamera, kart, altyazı ve efektle canlandırır. Ses, WhisperX hizalama ve müzik
`yumurta/README.md`'deki gibidir (ses.py, hizala.yml, muzik.yml, mix.py). Bu dosya kanala özel kuralları yazar; çelişirse
bu dosya geçerlidir.
Cem'e yazılan her şey Türkçe, kısa ve sade; uzun tire (em dash) asla kullanılmaz.

## Ücretsiz kuralı (Cem, 7 Aralık 2026: "paralı birşey yapma")
- Günlük görev YENİ GÖRSEL ÜRETMEZ. Yalnızca `karakter/` ve `arkaplan/` kütüphanesini kullanır. Kütüphane 7 Aralık 2026'da
  bir kez çizildi (karakterler ChatGPT Plus aboneliğiyle, mekânlar Gemini uygulamasıyla; ek ücret yok). Yeni karakter ya da
  mekân gerekirse en yakın mevcut olanı kullan ve raporda "kütüphaneye eklenmesi iyi olur: ..." diye yaz.
- OpenAI API, gpt-image API, Supabase gorsel-uret, Gemini görsel API (ücretli), vidIQ ve para ya da kredi harcatan hiçbir
  araç kullanılmaz.
- Ses: Gemini API ücretsiz katmanı (bu kanala ayrılmış anahtar). Render ve WhisperX: herkese açık depoda GitHub Actions.
  Müzik: yalnızca CC0. Yayın: Buffer ücretsiz plan.

## Hazır video (önce buna bak)
- Akışın 2. adımından (konu) ÖNCE `hazir/<bugünün tarihi>.json` var mı bak (Europe/Istanbul günü). Varsa Cem o videoyu
  önceden onaylamıştır: YENİ VİDEO ÜRETME, konu seçme, ses üretme. Dosyadaki `video` yolunun raw.githubusercontent adresinin
  200 döndüğünü doğrula, Buffer adımına geç: `aciklama` metniyle iki kanala bugün 20:30 (customScheduled) planla, log.json'a
  dosyadaki alanlarla (+ instagram_post, tiktok_post) kayıt ekle, raporda "hazır video planlandı" de. Diğer kurallar aynı.

## Konu
- Hedef kitle: Türkiye'deki anne babalar. Ton sıcak, suçlamayan, "sen de yalnız değilsin" hissi veren; korkutmayan.
- Niş (Cem, 7 Aralık 2026): "Anne babanın yanlış bildiği ya da bilmediği küçük gelişim gerçekleri, evde hemen kullanılacak
  bir cümleyle." Herkesi ilgilendiren davranış ve iletişim konuları önce gelir. Ayrıntılı niş çalışması ve öncelikli 30 konu
  `KONULAR.md` içinde: konu seçerken önce bu listeden, log.json'da olmayan en üstteki uygun konuyu al. Liste bitince aynı
  formata ve aynı paylaşılma mantığına uyan yeni konu bul ve KONULAR.md'ye ekle.
- Her konu izleyicinin birine GÖNDERECEĞİ bir video olmalı (Instagram'da en güçlü sinyal "sends per reach"). Şu dört duygudan
  birini taşısın: "bu tam bizim ev", "bunu bilmiyordum", "bunu söyle, bunu söyleme", "suçlu değilsin".
- Formata göre haftalık sıra (Europe/Istanbul günü):
  - Pazartesi: Bunu söyleme, bunu söyle (hazır cümle değişimi)
  - Salı: Bu normal mi? (yaşa göre davranış, endişeyi azaltır)
  - Çarşamba: Büyüklerin dediği ve bilim (kucağa alma, yürüteç, "üşütürsün" gibi yaygın inançları kaynakla düzelt)
  - Perşembe: Çocuğun aslında şunu demek istiyor (davranışın arkasındaki neden)
  - Cuma: Ekran, telefon, okul (en geniş kitle)
  - Cumartesi: Ebeveynin kendisi (suçluluk, yorgunluk, sabır, eşler arası)
  - Pazar: Bunu bilmiyordum (şaşırtıcı ama kaynaklı bilgi)
- Yaş çeşitliliği: aynı yaş grubu (0-1, 1-3, 3-6, 6-12, ergen) haftada en fazla 2 kez. Bebeğe özel teknik konular
  (emzirme pozisyonu, mama miktarı) haftada en fazla 1 kez.
- log.json'daki konuları tekrar etme. Her konu tek soruya cevap verir ve izleyicinin kendini tanıdığı bir an ile açılır.
- Her bilgi en az iki güvenilir kaynakla doğrulanır: WHO, UNICEF, AAP (healthychildren.org), CDC (Learn the Signs, Act Early),
  NHS, Harvard Center on the Developing Child, Zero to Three, T.C. Sağlık Bakanlığı, hakemli yayınlar. Yaş dönüm noktalarında
  CDC/AAP aralıklarını kullan. Emin olmadığın rakamı söyleme.
- Teşhis, tedavi, ilaç, doz önerisi YOK. Gelişim gecikmesi, uyku, beslenme, ruh sağlığı gibi konularda son kartta
  "Endişen varsa çocuk doktoruna danış." yazar (seslendirmede de tek cümle). Kriz, istismar, intihar, ağır hastalık konuları seçilmez.
- Gerçek kişi, marka, logo, telifli karakter çizilmez.

## Senaryo
- 45-60 sn, 110-150 kelime, her satır tek cümle. Yapı: kanca (en fazla 8 kelime, 2 sn dolmadan biter; ebeveynin yaşadığı an
  ya da sorusu: "İki yaşında hâlâ konuşmuyor mu?") → neden oluyor (1-2 satır, gelişimsel açıklama) → 2-3 pratik ipucu
  (her biri tek satır, somut, evde hemen yapılabilir) → gerekirse "ne zaman doktora" satırı → GÖNDER kapanışı (son satır, aşağıda).
- GÖNDER kapanışı (Cem, 7 Aralık 2026, güncel): son seslendirme satırı ve son kart YUMUŞAK bir gönderme çağrısıdır.
  Belirli birini hedef gösterme: "anneanneye gönder", "eşine gönder", "şu diyen kişiye gönder" gibi suçlayan ya da işaret eden
  kapanış YOK. Kalıp: "Bunu, ilgilenecek bir tanıdığına gönder, o da öğrensin." Konuya göre küçük farklar olabilir
  ("Bunu, işine yarayacak bir tanıdığına gönder.", "Bunu, merak eden bir tanıdığına gönder, o da bilsin.") ama ton hep
  yumuşak, paylaşmaya davet eden ve kimseyi suçlamayan. Son kart: "Bir tanıdığına gönder" + alt satır "o da öğrensin".
  Genel "beğen, paylaş, takip et" asla yok. Doktor satırı varsa gönder cümlesinden önce gelir; gönder cümlesi her zaman en
  sondadır. Kapanış 12 kelimeyi geçmez.
- Anlatılan kişi ebeveyndir ("sen"). Karakterler: anne, baba, çocuk (yaşa uygun: bebek, yürümeye başlayan, okul çocuğu, ergen).
  Komiklik varsa yumuşak ve sevecen; çocukla alay yok.
- Ekranda: kapak yazısı (cizgi.py `kapak`, küçük harf), ipucu kartları ("1. ...", "2. ...", "3. ..." başlıklı), kaynak kartı,
  gerekiyorsa doktor kartı (cizgi.py `kartlar`, y .42). Altyazı `altyazi_y` .8.
- Görsel kimlik: teal-yeşil ve sıcak krem tonları, pusula motifi (kart köşesinde ya da kapanışta küçük pusula), ev içi sıcak
  mekânlar (salon, çocuk odası, mutfak, park). Aynı mekân art arda iki videoda ana set olmaz.

## Kütüphane (karakter/<ad>/<poz>.png, şeffaf, tam boy; arkaplan/<ad>.jpg, 2752x1536 yatay)
- anne (30'lu yaş, topuz saç, teal kazak): dur, konus (el açık anlatıyor), cokme (diz çökmüş, sağa bakar), kucak (bebek kucakta),
  dusunceli. Boy (h): ayakta 1120, cokme 760.
- baba (sakallı, hardal kazak): dur, cokme (tek diz, kollar açık, sağa bakar).
- bebek (8 ay, çizgili tulum): otur (top elinde), gul, agla, emekle (yatay, sağa). h: otur 430, emekle 300.
- yurumeye (2 yaş, kıvırcık oğlan, yıldızlı teal tişört): dur, ofke.
- okuloncesi (5 yaş, iki kuyruk, hardal elbise): dur, uzgun (tavşan sarılı).
- okul (9 yaş, gözlüklü, turuncu kapüşonlu, sırt çantası): dur, uzgun (eller başında).
- ergen (14 yaş kız, lila kapüşonlu): dur (telefonla), kizgin (kollar bağlı).
- anneanne (60'lı yaş, gri kıvırcık saç, gözlük, bordo hırka, hardal etek): dur (eller önde, gülümser),
  konus (işaret parmağı yukarıda, el belde; "büyüklerin dediği" sahneleri). Anneanne ya da babaanne olarak kullanılır. h yaklaşık 1080.
- dede (kel, beyaz bıyık, gözlük, kahve süveter yelek): dur (eller arkada), konus (el açık anlatıyor). h yaklaşık 1120.
- Mekânlar: salon, mutfak, cocuk-odasi, gece-odasi, bebek-odasi, yemek-odasi (akşam), banyo, park, okul-onu, sinif (ilkokul sınıfı, boş yeşil tahta, sıralar).
  Dünya: yükseklik 1920 (genişlik 3440). Ev içi sahnelerde zemin/halı ortası y yaklaşık 1700-1760, sahne ortası x yaklaşık 1720.
- Pozlarda karakter.json yok (konuşan ağız yok, anlatıcı sesi var). Göz kırpma için isteğe bağlı `gozler` eklenebilir.
- Örnek hikâye: `yumurta/stories/2026-12-07-agu/cizgi.py`. Yeni videoyu bundan kopyalayarak başla.

## İlk 2 saniye ve kapak
- 0:00 karesi dolu, ses en geç 0,5 sn'de başlar, kanca 2,0 sn'den önce biter. Logo, selam, boş kare yok.
- Kapak yazısı ve yüzler ekran yüksekliğinin yüzde 15-85 aralığında (IG/TikTok ızgarası 3:4 keser).
- Kare kontrolü: 0,0 / 0,5 / 1,0 / 1,5 / 1,9 sn ve her plandan bir kare Read ile açılır; ilk kare 3:4'e kırpılıp ayrıca açılır.

## Paylaşım
- Dosya: `videos/<YYYY-MM-DD>-<slug>-dikey.mp4` (1080x1920, 30 fps, yaklaşık -14 LUFS). Herkese açık adres:
  `https://raw.githubusercontent.com/caltun90/ebeveyninpusulasi-social/main/videos/<dosya>` (olmazsa jsDelivr).
- Yayın saati 20:30 (Europe/Istanbul), Buffer API ile customScheduled. Buffer'ın kendi saat dilimleri (queue) kullanılmaz.
- Instagram: Reel, akışta da görünsün, isAiGenerated true. TikTok: video.
- Açıklama: kanca cümlesi + 2-3 cümlelik özet + videodaki gönder cümlesi (ör. "Bunu, ilgilenecek bir tanıdığına gönder, o da öğrensin.") + "Senin çocuğunda nasıldı? Yorumlara yaz." tarzı tek soru + "Kaynak: <kurum>"
  + en fazla 6 etiket (#ebeveyninpusulasi #çocukgelişimi dahil).
- log.json kaydı: {date, slug, format, yas_grubu, konu, baslik, kaynaklar, sure_sn, instagram_post, tiktok_post}.

## Öğrenilenler
- Ses: Gemini sesi **Sulafat**. Build: `ses.py build --tempo 1.1 --kanca 1.45` (kanca 2 sn altında bitsin diye).
- Hikâye klasörü örneği: `yumurta/stories/2026-12-07-agu` (salon seti, anne + bebek, kartlar). Yeni videoda buradan başla.
- Güneş arkadan (duvarın arkasından) gelirse arka duvar kararır, zemin turuncu olur: güneş yönü kameranın tarafında olsun (`sunDir` z negatif), renk `#fff0d6`, güç 2.4 civarı.
- Anne için `smile` (yarı kapalı göz) kendini beğenmiş gibi duruyor. Konuşurken `grin`, dinlerken `laugh` kullan.
- `W('kelime', n)`: aynı kelime metinde birden çok geçiyorsa doğru sırayı ver (ör. ipucu 1 için `bir` 4. geçiş).
- GÜVENLİ ALAN (Cem, 24 Aralık: "Instagram ekrana sığmıyor"): uzun telefonlarda Instagram 9:16 videoyu büyütüp her yandan 97 piksele
  kadar kırpar. Okunması gereken hiçbir yazı x 130-950 dışına çıkmaz. Kart, kapak ve altyazıyı `motor.py` (KENAR, ALTYAZI_W) kendisi
  sığdırır, bu değerleri küçültme. Hikâyeye özel `ef_` yazılarını (balon, etiket, bilet) sen bu aralıkta tut; kare kontrolünde her
  kareye bir de iki yanından 97 piksel kırpılmış haliyle bak. Kart alt yazısını yine kısa yaz: iki satıra bölünürse kart uzar, yüze binebilir.
- Kart alt yazıları kart genişliğini aşmasın: uzun kurum adlarında font `h*.1`.
- İlk still render'ı yavaş olabilir: `timeout 500` kullan.
- mix.wav .gitignore'da: render için `git add -f audio/mix.wav` gerekir.
- Çizgi stili (7 Aralık 2026): render bu oturumda `python3 cizgi/motor.py yumurta/stories/<ad> --out videos/<ad>-dikey.mp4` (40 sn yaklaşık 2 dk). Önce `bash cizgi/kur.sh` ve `python3 -m pip install --break-system-packages opencv-python-headless`. Fontlar `cizgi/fonts/` içinde. yumurta-render.yml ve story.js artık kullanılmaz.
- Kare kontrolü: `python3 cizgi/motor.py <hikaye> --stills 0,0.5,1.0,1.9,... --scale 0.35`, kareler `out/kare/`. Karakter kadraj dışında kalmasın: iki karakterli planlarda zoom 1.1-1.25, tek karakterde 1.3-1.6.
- Akış sırası: ses ve hizalama, cizgi.py, `motor.py --cues`, muzik.yml, `cd yumurta && python3 engine/audio/mix.py stories/<ad>`, render.
- Üç ayakta karakter dar kadraja sığmaz (9:16'da zoom 1.05 yaklaşık 1030 px genişlik): en fazla iki karakter; anne dur yaklaşık 690 px geniş. Kart başa denk gelirse o kartı y .2'ye al.
- Müzik araması (muzik.yml) sorguya uymayan parça getirebilir ("gentle warm piano" ile rap akapella, "calm tender piano" ile cyberpunk geldi): muzik.json başlığına bak, uymuyorsa başka sorgu dene. "lullaby music box" sakin konularda iyi sonuç verdi.
- ses.py tts tek istekte satırları sessizliklerden böler; "Bir, ... İki, ..." gibi kısa sayı satırlarında bölme kayabilir (check SORUNLU der). Yeniden TTS harcamadan, kayan iki satırın wav'larını birleştirip aradaki sessizlikten elle yeniden bölmek işe yarar (11 Aralık). check'in "2." gibi rakam yazımı da kısa satırda skoru düşürür; metin doğruysa sorun değil.
- Kapak yazısı ayakta duran annenin yüzüne biner (anne başı karede yüzde 25-40): kancada tek küçük çocuk (okuloncesi, zoom 1.4, cy 1250) ve kapak y .2 temiz çıktı. Uzun kart yazısını motor artık küçültür ve satıra böler (24 Aralık).
- Ayakta anne + kart y .2 planında kart annenin saçına biner: kamera cy yaklaşık 1000 (zoom 1.08-1.1) temiz çıktı. Müzikte "soft playful piano" EDM, "lullaby music box" korku müziği getirdi; "ukulele" ile sakin piyano geldi (14 Aralık).
- Buffer'da video `assets[{video:{url}}]` alanı artık "deprecated" ama çalışıyor; uploads.buffer.com bu bulutta proxy 403. TikTok bazen ilk denemede "Video could not be read from its URL" der, aynı istekle bir kez daha denemek yetti (14 Aralık). Bu dosyada kod çizimiyle basit nesne (kitap) `ef_` efekti olarak eklenebilir: örnek `yumurta/stories/2026-12-13-kitap-oku/cizgi.py` `ef_kitap`.
- Müzik (15 Aralık): "gentle acoustic guitar", "ukulele", "happy piano melody", "calm piano children" uygunsuz ses/efekt getirdi; "piano loop" sakin piyano döngüsü verdi. Ayakta anne + küçük çocuk planında altyazı çocuğun yüzüne biner: kamera cy 1150, zoom 1.06-1.1, anne CX-200, çocuk CX+200, kartlar y .42 temiz çıktı.
- Buffer (16 Aralık): `VideoAssetInput.url` introspection'da yalnız `inputFields(includeDeprecated:true)` ile görünür, 14 Nisan 2027'de kaldırılacak. O tarihten önce yükleme yolu (uploads.buffer.com, bu bulutta proxy 403) çözülmeli. Kütüphanede olmayan yürüteç `ef_yurutec` ile kodla çizildi: `yumurta/stories/2026-12-16-yurutec/cizgi.py`.
- Müzik (18 Aralık): "piano loop" ve "piano tender" bu kez freesound'dan Dark/Horror etiketli piyano, "gentle piano melody" kurbağa sesi, "ukulele" oda gürültüsü getirdi; "lullaby music box" tatlı müzik kutusu verdi. Gelen parçanın freesound sayfasındaki etiketlere bak (Dark, Horror, Scary varsa alma). Kütüphanede tablet yok: `ef_tablet` ile kodla çizildi, örnek `yumurta/stories/2026-12-18-ekran-suresi/cizgi.py`.
- Müzik (19 Aralık): "soft warm piano" ilk denemede sakin, etiketleri temiz (music, soft) bir parça getirdi. TTS bölmesi 6 satır kaydı; her kayan parçanın ilk büyük sessizliğinden elle yeniden bölmek yine yeni TTS harcamadan çözdü.
- Müzik (20 Aralık): "lullaby music box" bu kez caz (Big Band Jazz), "calm piano" gong/meditasyon, "soft piano" amatör koto getirdi; "piano loop" melodi döngüsü verdi. Az sonuçlu sorguda iş genel yedek sorgulara düşüp aynı parçayı seçebiliyor: istenmeyen parçanın id'sini muzik-kullanilan.json'a ekleyip push etmek onu dışlıyor. Dal güncellenince `git fetch origin +refs/heads/muzik/<ad>:refs/remotes/origin/muzik/<ad>` ile al.
- Masa/yemek sahneleri (21 Aralık): yemek-odasi masasının ön kenarı dünya y yaklaşık 1238 (x 1100-2350), mutfaktaki küçük masanın üstü y yaklaşık 1060 (x 2490-3380). Kütüphanede tabak yok: `ef_tabak` (kâse, buhar, kaşık, itilme) örneği `yumurta/stories/2026-12-21-bir-kasik-daha/cizgi.py`. Mutfakta ayakta anne + kart y .2 annenin saçına biner; o planda kartı y .42'ye almak temiz çıktı. Müzik "soft warm piano" yine ilk denemede temiz parça getirdi.
- Müzik (22 Aralık): "soft warm piano" bu kez başka bir şarkının uyarlamasını (açıklamasında yazıyordu; CC0 etiketi asıl besteyi kapsamaz, alma) ve orkestra ısınmasını getirdi; "lullaby music box" ile sakin müzik kutusu geldi. Yalnız müzik değişirse yeniden render gerekmez: mix.py sonrası `ffmpeg -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k` yeter. Ayakta yetişkin + çocuk planında kamera cy 910, zoom 1.06-1.1, kart y .2 en temiz kadraj. `ef_bilet` (ay yıldızlı bilet) örneği `yumurta/stories/2026-12-22-yatma-savasi/cizgi.py`.
- Gözyaşı (23 Aralık): okul/uzgun pozuna kodla gözyaşı `ef_gozyasi` ile eklendi, örnek `yumurta/stories/2026-12-23-erkek-aglamaz/cizgi.py`. Kapak y .19 ve tek okul çocuğunda kamera cy 1000, zoom 1.36 yazıyı saçtan ayırıyor. Render müzik beklemeden başlatılabilir, müzik gelince ses `-c:v copy` ile değiştirilir. "soft warm piano" bu kez "music store.WAV" (mağaza kaydı, alma), "lullaby music box" Brahms ninnisi müzik kutusu getirdi. Kapanış satırında check "tanıdığınla" duyarsa yalnız o satırı yeniden üretmek yetti.
- Mont, konuşma balonu ve kâse (24 Aralık): `ef_mont` (renk ver), `ef_balon` ("hayır!"), `ef_kase` örneği `yumurta/stories/2026-12-24-hayir/cizgi.py`. Oradaki `_bindir` solarken kararmaz, eski hikâyelerdeki yerine onu kopyala. Ayakta yetişkin + yürümeye planında cy 905, zoom 1.07-1.1, kart y .2 temiz (ayakta baba için kart y .17). Müzik "playful music box" ilk denemede neşeli, "kids, original" etiketli marimba parçası getirdi.
- Render'ı mix.wav'dan ÖNCE başlatma (24 Aralık): mix.wav yoksa motor voice.ogg kullanır, video ondan 0,45 sn uzun olduğu için "Broken pipe" ile son kareler kesilir. Önce mix.py, sonra render.
- Tablet krizi (25 Aralık): `ef_tablet` artık kapanan ekran (`kapan`), hareket (`yol`) ve duraklatma simgesi, `ef_saat` duvar saati çizer: `yumurta/stories/2026-12-25-tablet-krizi/cizgi.py`. Müzik: "playful music box" ezgisi belirtilmemiş gerçek müzik kutusu kaydı (alma, bestesi telifli olabilir), "kids marimba" sözlü çocuk şarkısı, "soft warm piano" haber müziği getirdi; "piano loop" özgün piyano verdi. ses.py check TAMAM dese de dökümü oku: "kolaylaşır" sözü "kolaylaşmaz" duyulmuştu, o satır yeniden üretildi.
- Baba oyunu (26 Aralık): `zipla` ve `kos` (hop + yol ile yerinde zıplama, koşma), `ef_nota` ve bebeği babanın dizine oturtma (bebek h 350, y YER-265, z 1) örneği `yumurta/stories/2026-12-26-baba-oyunu/cizgi.py`. Diz çökmüş baba + bebekli kancada kapak y .155, kamera cy 1050, zoom 1.16 temiz. Kamera cy sınırı 1920-960/zoom, daha büyüğü etkisiz. Kapak `until` c[1]-.4 olursa solarken sonraki planın yüzüne binmez. Klonlanan yerel origin/main eski olabilir: commit'ten önce `git fetch origin main`, `git checkout -B main origin/main`. Müzik "playful music box" ilk denemede çocuksu vibrafon ezgisi getirdi.
- Araba (27 Aralık): önden araba kodla çizildi, `araba()` arka (kabin) ve ön (çerçeve, kemer, direksiyon) parçayı motorun karakteri gibi iki kişinin arkasına ve önüne koyar: `yumurta/stories/2026-12-27-ergen-araba/cizgi.py` (okul-onu, x 2300, w 900, zoom 1.0-1.18 temiz). Müzik: iki arama arka arkaya Openverse 429 verirse 1 dakika bekle, iş "success" dese de dal eski parçada kalır, muzik.json'daki `sorgu` alanına bak. "soft warm piano" hüzünlü pad, "piano loop" Dark döngü, "cute happy background music" sevimli özgün parça getirdi.
- Paylaşma (28 Aralık): oyuncak araba, yıldız çıkartma, zil çalan zamanlayıcı ve nesnenin içine düştüğü kutu (`ef_araba`, `ef_cikartma`, `ef_zamanlayici`, `ef_kutu`) örneği `yumurta/stories/2026-12-28-paylas/cizgi.py`. Okul öncesi kızın tavşanlı "uzgun" pozu, vermek istemediği oyuncak olarak iyi çalışıyor. Müzik: "playful music box" neredeyse sessiz alarm kaydı, "cute happy background music" amatör koto, "lullaby music box" haber müziği, "soft warm piano" şarkıcı provası getirdi; "piano loops 120 bpm" (josefpres serisi, onlarca CC0 piyano döngüsü) temiz geldi, önce bunu dene. Müzik beklenirken önce kendi bestesiyle mix.py çalıştırıp render almak, sonra sesi `-c:v copy` ile değiştirmek zaman kazandırır.
- İlk yalan (29 Aralık): devrilen bardak ve süt birikintisi (`dus`, `sil`), taburede kaldırılan ters bardak ve şekerler, düşünce balonu, üstü çizilen konuşma balonu (`ef_sut`, `ef_deney`, `ef_dusunce`, `ef_balon`) örneği `yumurta/stories/2026-12-29-ilk-yalan/cizgi.py`. Yerdeki nesne altyazının altında kalmasın: ekranda y .75'in üstünde tut (diz çökme planında dünya y yaklaşık 1465). Müzik "piano loops 120 bpm" yine ilk denemede temiz geldi.
- Bez (30 Aralık): lazımlık (`ef_lazimlik`, `otur` ile çocuk oturunca sırtlık kalkar), su birikintisi ve iki çubuklu pano (`ef_cizelge`) örneği `yumurta/stories/2026-12-30-bez/cizgi.py`. Bebek ve yerdeki nesne altyazıya binmesin: ayak y yaklaşık 1600, kamera cy 1230, zoom 1.5. Render `cizgi/parcali.py` ile 4 parça paralel yaklaşık 1 dakika sürer (sesi beklemeden başlatılabilir, mix sonra eklenir). check, "on sekiz" gibi sayıları rakam yazınca SORUNLU der; metin aynıysa sorun değil. Müzik "piano loops 120 bpm" yine ilk denemede temiz geldi.
- Sıkıldım (31 Aralık): taburede fikir kavanozu (`ef_kavanoz`, `cek` ile kâğıt çıkar), uzay gemisine dönüşen karton kutu (`ef_roket`), soru işaretli düşünce balonu örneği `yumurta/stories/2026-12-31-sikildim/cizgi.py`. Müzik: "piano loops 120 bpm" dünkü parçanın başka sürümünü (aynı ezgi, "073") getirdi; başlıktaki numara son videolarda geçtiyse muzik-kullanilan.json'u push edip "josefpres piano loops" ile yeniden iste.
- Okul ve zorbalık (1 Ocak): yırtık defter ve kırık kalem (`ef_defter`), tarihli not sayfası (`ef_not`), çalıp üstü çizilen telefon (`ef_telefon`), ağrı işareti (`ef_sanci`) örneği `yumurta/stories/2027-01-01-okula-gitmek/cizgi.py`. okul-onu mekânında bayrak x yaklaşık 1475'te: yazı bayrağın üstüne binmesin diye kamera x 2130, çocuk y 1600. Müzik "josefpres piano loops" ilk denemede yeni bir ezgi getirdi.
- Telefona bakınca (2 Ocak): elde tutulan ya da çalan mesaj ekranlı telefon (`ef_tel`; annenin "konus" pozundaki açık avucun üstü x+180, YER-870), telefonun düştüğü hasır sepet (`ef_sepet`), dönen oklu döngü halkası (`ef_dongu`), çocuğun gösterdiği resim (`ef_resim`) örneği `yumurta/stories/2027-01-02-telefona-bakinca/cizgi.py`. Ayakta anne + yürümeye kancasında kapak y .17, alt yazı tek satır, kamera CX-25, cy 915, zoom 1.06-1.12 temiz. Ses: "o ise" sözü "oysa" duyuldu, senaryoda kullanma. Müzik "josefpres piano loops" yine ilk denemede yeni ezgi getirdi.
