# Proje Çalışma Notları (BGP 215 - Konu 22)

## Çalışma Süreci
- **1. Gün (18 Aralık 2026):** GitHub deposu oluşturuldu, `.gitignore`, `requirements.txt`, `README.md`, 15 etiketli şikayetten oluşan `data/sikayetler.csv` ve 3 farklı prompt şablonu (`prompts/`) eklendi. Gemini API bağlantı testi yapıldı ve ücretsiz plan hız limitleri nedeniyle `main.py` içine bekleme (`time.sleep`) ve 503 hatası için yeniden deneme (retry) mantığı eklendi. 45 (3x15) tahmin çalıştırılarak `outputs/sonuclar.csv` üretildi ve depoya yüklendi.
- **2. Gün (19 Aralık 2026):** `outputs/sonuclar.csv` sonuçları analiz edilerek `README.md` güncellendi ve proje raporu `docs/proje_raporu.pdf` olarak depoya eklendi.
- **3. Gün (25 Aralık 2026):** Teslim kontrolü sırasında eksik görülen `NOTLAR.md` ve `akis_semasi.md` dosyaları eklendi.

## Karşılaşılan Sorunlar ve Çözümler
- **503 UNAVAILABLE (Sunucu Yoğunluğu):** `gemini-3.6-flash` API isteklerinde anlık yoğunluk yaşandı. Kod içine kademeli bekleme süreli tekrar deneme (retry) mekanizması eklenerek deneyin yarıda kesilmeden tamamlanması sağlandı.
- **API Anahtarı Güvenliği:** Anahtar `.env` dosyasında tutuldu ve `.gitignore` ile depo dışında bırakıldı. Eski anahtar Google AI Studio'dan silinerek yenilendi.

## Kısa Çıkarımlar
- Üç prompt tekniği de (`kisa_talimat`, `rol_kurallar`, `ornekli`) 15 şikayetin tamamında doğru tahmin üretti (%100).
- Çıktı formatını tek tip tutmak (yalnızca etiket yazdırmak) için **rol + kurallar** ve **örnekli (few-shot)** şablonlar daha güvenilir bir yapı sundu.
