# Prompt Tasarımı Deneyi (BGP 215 - Konu 22)

Bu projede 15 müşteri şikayeti metninin 3 farklı prompt tekniği (kısa talimat, rol + kurallar, örnekli prompt) ile Gemini API kullanılarak `kargo`, `ödeme` ve `ürün kalitesi` kategorilerine ayrılması ve doğruluk oranlarının karşılaştırılması amaçlanmaktadır.

## Kurulum ve Çalıştırma
1. Gerekli paketleri kurun:
   `pip install -r requirements.txt`
2. Ana klasörde `.env` dosyası oluşturup `GEMINI_API_KEY=...` şeklinde anahtarınızı ekleyin.
3. Kodu çalıştırın:
   `python main.py`