# Ebeveynin Pusulası video kiti

Instagram (@ebeveyninpusulasi) ve TikTok için günde 1 dikey, yaklaşık 1 dakikalık çocuk gelişimi videosu.
Üretim yöntemi `yumurta/README.md` dosyasındadır (kodla çizilen 2B karakterler, 3B dünya, Gemini ses, WhisperX hizalama,
CC0 müzik, GitHub Actions render). Bu dosya kanala özel kuralları yazar; çelişirse bu dosya geçerlidir.
Cem'e yazılan her şey Türkçe, kısa ve sade; uzun tire (em dash) asla kullanılmaz.

## Ücretsiz kuralı (Cem, 7 Aralık 2026: "paralı birşey yapma")
- Görseller YALNIZCA kodla çizilir (yumurta motoru). OpenAI, gpt-image, ChatGPT, Supabase gorsel-uret, vidIQ görsel/video
  üretimi ve para ya da kredi harcatan hiçbir araç kullanılmaz.
- Ses: Gemini API ücretsiz katmanı (bu kanala ayrılmış anahtar). Render ve WhisperX: herkese açık depoda GitHub Actions.
  Müzik: yalnızca CC0. Yayın: Buffer ücretsiz plan.

## Konu
- Hedef kitle: Türkiye'deki anne babalar. Ton sıcak, suçlamayan, "sen de yalnız değilsin" hissi veren; korkutmayan.
- Yaşa göre haftalık sıra (Europe/Istanbul günü):
  - Pazartesi: 0-1 yaş (uyku, emzirme/beslenme, ağlama, ilk sesler, motor gelişim)
  - Salı: 1-3 yaş (konuşma gecikmesi, öfke nöbeti, tuvalet eğitimi, "hayır" dönemi)
  - Çarşamba: 3-6 yaş (oyun, ekran süresi, kardeş kıskançlığı, korkular, okul öncesi)
  - Perşembe: 6-12 yaş (okul, ödev, arkadaşlık, sorumluluk, özgüven)
  - Cuma: ergenlik (telefon, iletişim, duygu dalgaları, mahremiyet)
  - Cumartesi: ebeveynin kendisi (sakin kalmak, sınır koymak, ebeveyn tükenmişliği)
  - Pazar: "doğru bilinen yanlış" (yaygın bir ebeveynlik inancını kaynakla düzelt)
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
  (her biri tek satır, somut, evde hemen yapılabilir) → gerekirse "ne zaman doktora" satırı → sıcak tek satırlık kapanış.
- Anlatılan kişi ebeveyndir ("sen"). Karakterler: anne, baba, çocuk (yaşa uygun: bebek, yürümeye başlayan, okul çocuğu, ergen).
  Komiklik varsa yumuşak ve sevecen; çocukla alay yok.
- Ekranda: kapak yazısı (yumurta/lib/kapak.js, küçük harf), ipucu kartları ("1", "2", "3" numaralı), kaynak kartı, gerekiyorsa
  doktor kartı. Altyazı yüzde 70'te.
- Görsel kimlik: teal-yeşil ve sıcak krem tonları, pusula motifi (kart köşesinde ya da kapanışta küçük pusula), ev içi sıcak
  mekânlar (salon, çocuk odası, mutfak, park). Aynı mekân art arda iki videoda ana set olmaz.

## İlk 2 saniye ve kapak
- 0:00 karesi dolu, ses en geç 0,5 sn'de başlar, kanca 2,0 sn'den önce biter. Logo, selam, boş kare yok.
- Kapak yazısı ve yüzler ekran yüksekliğinin yüzde 15-85 aralığında (IG/TikTok ızgarası 3:4 keser).
- Kare kontrolü: 0,0 / 0,5 / 1,0 / 1,5 / 1,9 sn ve her plandan bir kare Read ile açılır; ilk kare 3:4'e kırpılıp ayrıca açılır.

## Paylaşım
- Dosya: `videos/<YYYY-MM-DD>-<slug>-dikey.mp4` (1080x1920, 30 fps, yaklaşık -14 LUFS). Herkese açık adres:
  `https://raw.githubusercontent.com/caltun90/ebeveyninpusulasi-social/main/videos/<dosya>` (olmazsa jsDelivr).
- Yayın saati 20:30 (Europe/Istanbul), Buffer API ile customScheduled. Buffer'ın kendi saat dilimleri (queue) kullanılmaz.
- Instagram: Reel, akışta da görünsün, isAiGenerated true. TikTok: video.
- Açıklama: kanca cümlesi + 2-3 cümlelik özet + "Senin çocuğunda nasıldı? Yorumlara yaz." tarzı tek soru + "Kaynak: <kurum>"
  + en fazla 6 etiket (#ebeveyninpusulasi #çocukgelişimi dahil).
- log.json kaydı: {date, slug, yas_grubu, konu, baslik, kaynaklar, sure_sn, instagram_post, tiktok_post}.

## Öğrenilenler
- Ses: Gemini sesi **Sulafat**. Build: `ses.py build --tempo 1.1 --kanca 1.45` (kanca 2 sn altında bitsin diye).
- Hikâye klasörü örneği: `yumurta/stories/2026-12-07-agu` (salon seti, anne + bebek, kartlar). Yeni videoda buradan başla.
- Güneş arkadan (duvarın arkasından) gelirse arka duvar kararır, zemin turuncu olur: güneş yönü kameranın tarafında olsun (`sunDir` z negatif), renk `#fff0d6`, güç 2.4 civarı.
- Anne için `smile` (yarı kapalı göz) kendini beğenmiş gibi duruyor. Konuşurken `grin`, dinlerken `laugh` kullan.
- `W('kelime', n)`: aynı kelime metinde birden çok geçiyorsa doğru sırayı ver (ör. ipucu 1 için `bir` 4. geçiş).
- Kart alt yazıları kart genişliğini aşmasın: uzun kurum adlarında font `h*.1`.
- İlk still render'ı yavaş olabilir: `timeout 500` kullan.
- mix.wav .gitignore'da: render için `git add -f audio/mix.wav` gerekir.
